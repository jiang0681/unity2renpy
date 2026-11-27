"""SoftPal Sv20 execution core and portable presentation state.

The operand resolver, ENTER/LEAVE and reverse POINT table match this game's
native dispatcher (kamichu.exe: 0x4494a0, 0x449630 and 0x449ae0).
Only data is interpreted; no original DLL is loaded by the Ren'Py project.
"""
import json, struct, copy, re, random, collections, csv, io, configparser, hashlib
import softpal_effects
import softpal_audio
import softpal_filters
import port_text
from port_memory import SnapshotMap, SnapshotList, SnapshotSet, ReadOnlyTable, read_only_table, copy_native

SCENARIO = None
SPECS = None
ASSETS = None
MOVIES = {}
TIPS = []
HOST = None
PRESENTATION_VERSION = 14

def load_data(read):
    global SCENARIO, SPECS, ASSETS, MOVIES, TIPS
    SCENARIO=json.loads(read('scenario.json'))
    SCENARIO['instructions']={int(k):v for k,v in SCENARIO['instructions'].items()}
    SCENARIO['strings']={int(k):v for k,v in SCENARIO['strings'].items()}
    SPECS={int(k):v for k,v in json.loads(read('syscalls.json')).items()}
    ASSETS=json.loads(read('assets.json'))
    MOVIES=json.loads(read('movie-metadata.json'))
    TIPS=[row for row in csv.reader(io.StringIO(SCENARIO['tables']['tips.csv']))
          if len(row)>=4 and not row[0].lstrip().startswith('//')]
    ASSETS.update({'em/'+name:dict(meta,kind='movie',x=0,y=0) for name,meta in MOVIES.items()})
    softpal_audio.METADATA=json.loads(read('audio-metadata.json'))
    softpal_filters.DATA=json.loads(read('filter-metadata.json'))
    softpal_effects.DATA=json.loads(read('effects.json'))
    softpal_effects.compile_animation.cache_clear()

def signed(n):
    if not isinstance(n,int): return n
    n &= 0xffffffff
    return n-0x100000000 if n&0x80000000 else n


def dialogue_is_async(event):
    """text_w continues the script; a later wait_click owns dismissal.

    Inspect the opcode as well so existing saves and scene fixtures work.
    """
    instruction=SCENARIO['instructions'].get(event.get('pc'))
    return bool(event.get('async') or (instruction and instruction[0]==23
        and instruction[1][0] in (0x2000f,0x20011)))

def save_position_key(vm):
    """Identify legacy route/control state without its broken sprite state."""
    return hashlib.sha256(repr((vm.pc,vm.calls,vm.mem)).encode('ascii')).hexdigest()

def restore_presentation(vm, index, force=False):
    if getattr(vm,'presentation_version',0)>=PRESENTATION_VERSION and not force:return vm
    if getattr(vm,'presentation_version',0)>=5:
        # 0.1.5 has the corrected choice ABI and records arbitrary choice
        # histories, including routes beyond the legacy 32-pattern index.
        restored=SoftPalVM();history=iter(vm.choice_history)
        for _ in range(30000):
            event=restored.next_event()
            interactive=event['type'] in ('say','choice','imagechoice','buttons')
            if (restored.pc==vm.pc and restored.calls==vm.calls
                    and (restored.events==vm.events or
                         interactive and restored.choice_history==vm.choice_history)):
                restored.replay=vm.replay
                restored.replay_stop_depth=vm.replay_stop_depth
                return restored
            if event['type'] in ('choice','imagechoice','buttons'):
                saved=next(history,None)
                if saved is None or saved[0]!=restored.pc:
                    raise ValueError('Saved choice history does not match the script')
                restored.respond(saved[1],saved[2]);restored.choices=[]
            if event['type']=='end':break
        raise ValueError('Saved choice history did not reach the original position')
    entry=index.get(save_position_key(vm))
    if entry is None:raise ValueError('Legacy save position is absent from the verified route index')
    pattern,target_events=entry[:2]
    target_dialogues=entry[2] if len(entry)>2 else None
    restored=SoftPalVM();choice_index=0;dialogues=0
    for _ in range(30000):
        event=restored.next_event()
        if event['type']=='say' and event.get('presentation')!='phone':dialogues+=1
        reached=dialogues==target_dialogues if target_dialogues is not None else restored.events==target_events
        if reached and restored.pc==vm.pc and restored.calls==vm.calls:
            restored.replay=vm.replay
            restored.replay_stop_depth=vm.replay_stop_depth
            return restored
        if event['type'] in ('choice','imagechoice','buttons'):
            choice=((pattern>>choice_index)&1) if event['type']=='imagechoice' else 0
            if event['type']=='imagechoice':choice_index+=1
            # Reproduce the old port's actual branch history while migrating.
            # Subsequent choices in the resumed game use the corrected 1/2 ABI.
            if len(entry)>3 and entry[3]=='legacy-choice':restored.choice_return_base=0
            restored.respond(min(choice,len(event['items'])-1),event.get('dest',0));restored.choices=[]
        if event['type']=='end':break
    raise ValueError('Legacy save could not be matched to its original script position')

class SoftPalVM:
    def __init__(self, entry=None):
        self.presentation_version=PRESENTATION_VERSION
        self.choice_history=[]
        self.pc=SCENARIO['entry'] if entry is None else entry;self.reg=[0]*256;self.stack=[];self.args=[]
        self.memory=SnapshotMap();self.mem=SnapshotList(SCENARIO['memory']);self.localbase=0
        self.calls=[];self.sprites={};self.pending=None;self.choices=[]
        self.frames=[];self.signature_mismatches=collections.Counter()
        self.handles={};self.handleid=10000
        self.filepos={}
        self.strings=SnapshotMap();self.stringid=0;self.actions={};self.active_action=0
        self.action_clear_after=set()
        self.music=None;self.voice=None;self.face=None;self.window=True
        self.unknown=collections.Counter();self.trace=[];self.events=0
        self.buttons={};self.button_context=0;self.last_dest=0;self.finished=False
        self.seen=SnapshotSet();self.waits=0;self.selected=0;self.replay=False
        self.choice_targets=[]
        self.replay_stop_depth=None;self.first_dialogue=None
        self.font_state=dict(size=26,type=4,effect=0,colour=0xffffff,background=0)
        self.faces={};self.face_bindings={0:dict(layer=30,x=110,y=730,variant=-1)}
        self.text_frame='main_base00';self.phone_message=None
        self.sound_loads={};self.tips_flags={}
        self.clock_ms=0;self.sync_origin_ms=None;self.threads_enabled=1
        # Native initialization has stable defaults independent of the original save.
        self.reg[0]=0

    def clone(self): return copy.deepcopy(self)

    def clock(self,advance=False):
        if HOST is not None:return HOST.now(self)
        if advance:self.clock_ms+=16
        return self.clock_ms

    def movie_status(self,layer):
        sprite=self.sprites.get(layer)
        if not sprite or not sprite.get('movie'):return -1
        if HOST is not None:
            status=HOST.movie_status(self,layer)
            if status is not None:return status
        if not sprite.get('movie_play',True):return 2
        duration=MOVIES.get(sprite['file'],{}).get('duration',0)
        elapsed=max(0,self.clock()-sprite.get('movie_started_ms',self.clock_ms))/1000
        # Pal.dll 100ae96f marks a completed stream with bits 1 AND 2.
        # The script tests both (msp_get_state & 2) and (state & 4).
        return 1 if sprite.get('movie_loop') or elapsed<duration else 6

    def unresolved_sprite_images(self):
        invalid=[]
        for layer,sprite in self.sprites.items():
            fileid=sprite.get('fileid',-1)
            if (0<=layer<128 and sprite.get('visible',True) and sprite.get('alpha',255)>0
                    and not sprite.get('file') and fileid>=0 and fileid&0x10000000
                    and not any(k in sprite for k in ('canvas','capture','text_draws','blits','baked_blits'))):
                invalid.append((layer,fileid))
        return invalid

    def prepare_replay(self):
        scopes=[]
        for depth,return_pc in enumerate(self.calls,1):
            call=SCENARIO['instructions'].get(return_pc-8)
            if call and call[0]==11 and call[1][0]<0x10000000:
                entry=self.target(call[1][0])
                # This script's story procedures lie between the prologue
                # (POINT 70) and the closing viewpoint helpers. CG loading
                # procedures are shared helpers below the story region.
                if 0xb411c<=entry<0x16ab00:scopes.append(depth)
        if not scopes:raise ValueError('Replay is outside a story procedure')
        self.replay=True
        self.replay_stop_depth=max(scopes)
        self.first_dialogue=None
        return self

    def __deepcopy__(self,memo):
        result=object.__new__(type(self));memo[id(self)]=result
        # These containers hold immutable native values. Nested sprite/action
        # data still needs an independent copy for rollback and alternate paths.
        shallow={'reg','stack','args','calls','frames','choice_history','trace',
                 'filepos','signature_mismatches','unknown','action_clear_after','handles'}
        for name,value in self.__dict__.items():
            result.__dict__[name]=value.copy() if name in shallow else copy_native(value,memo)
        return result

    def __setstate__(self,state):
        self.__dict__.update(state)
        self.font_state=getattr(self,'font_state',dict(size=26,type=4,effect=0,colour=0xffffff,background=0))
        self.faces=getattr(self,'faces',{0:dict(file=self.face,x=0,y=0)} if self.face else {})
        self.face_bindings=getattr(self,'face_bindings',{0:dict(layer=30,x=110,y=730,variant=-1)})
        self.text_frame=getattr(self,'text_frame','main_base00')
        self.phone_message=getattr(self,'phone_message',None)
        self.choice_targets=getattr(self,'choice_targets',[])
        self.sound_loads=getattr(self,'sound_loads',{})
        self.tips_flags=getattr(self,'tips_flags',{})
        self.clock_ms=getattr(self,'clock_ms',0)
        self.sync_origin_ms=getattr(self,'sync_origin_ms',None)
        self.threads_enabled=getattr(self,'threads_enabled',1)
        if not isinstance(self.strings,SnapshotMap):self.strings=SnapshotMap(self.strings)
        if not isinstance(self.memory,SnapshotMap):self.memory=SnapshotMap(self.memory)
        if not isinstance(self.mem,SnapshotList):self.mem=SnapshotList(self.mem)
        if not isinstance(self.seen,SnapshotSet):self.seen=SnapshotSet(self.seen)
        self.handles={n:t if isinstance(t,ReadOnlyTable) else read_only_table(*t) for n,t in self.handles.items()}
        self.trace=[(pc,sc,tuple(args)) for pc,sc,args in self.trace]

    def location(self,raw):
        typ=raw>>28;i=raw&0xffff;off=(raw>>16)&0xfff
        if typ==4:return ('reg',i)
        if typ==3:return ('stack',i)
        if typ==1:return ('memory',0x3f634+self.reg[i]*4)
        if typ==2:return ('memory',0x44634+self.reg[i]*4)
        if typ==5:return ('memory',0x40634+(self.reg[i]+off+(self.localbase if off else 0))*4)
        if typ in (6,7):
            if typ==7:off=(self.mem[off]>>16)&0xfff
            return ('mem',self.reg[i]+off)
        if typ==8:return ('args',len(self.args)-i)
        if typ==9:return ('base',0)
        return ('literal',signed(raw))

    def value(self,raw):
        kind,i=self.location(raw)
        if kind=='literal':return -1 if i==0x0fffffff else i
        if kind=='base':return self.localbase
        if kind=='memory':return self.memory.get(i,0)
        a=getattr(self,kind)
        if kind=='mem' and i>=len(a):return 0
        return a[i] if 0<=i<len(a) else 0

    def set(self,raw,v):
        kind,i=self.location(raw);v=signed(v)
        if kind=='literal':return
        if kind=='base':self.localbase=v;return
        if kind=='memory':self.memory[i]=v;return
        a=getattr(self,kind)
        while len(a)<=i:a.append(0)
        a[i]=v

    def filename(self,f):
        if isinstance(f,str):return f.lower()
        if f<0:return ''
        if f&0x10000000:return self.strings.get(f&0xfffffff,'').lower()
        return SCENARIO['files'][f].lower() if f<len(SCENARIO['files']) else ''

    def text(self,f):
        if isinstance(f,str):return f
        if f<0:return ''
        if f&0x10000000:return self.strings.get(f&0xfffffff,'')
        return SCENARIO['strings'].get(f,'')

    def new_string(self,s=''):
        self.stringid+=1;self.strings[self.stringid]=s;return 0x10000000|self.stringid

    def target(self,n):
        if n==0:return 12
        if not 1<=n<=len(SCENARIO['points']):raise RuntimeError('Invalid SoftPal label %s at %x'%(n,self.pc))
        return SCENARIO['points'][n-1]

    def native_args(self,sc):
        # Each Sv20 procedure retains ENTER's saved argument index and its
        # explicit saved local pointer; all values above these are native args.
        base=self.frames[-1]+2 if self.frames else 0
        count=max(0,len(self.stack)-base)
        if sc in SPECS and count!=SPECS[sc]['argc']:self.signature_mismatches[(sc,count)]+=1
        if count>len(self.stack):raise RuntimeError('Native stack underflow %06x at %08x (%d/%d)'%(sc,self.pc,count,len(self.stack)))
        return [self.stack.pop() for _ in range(count)]

    def sprite(self,n):
        # High bits address native UI/button sprites; they must not alias
        # scene layers (46b360), in particular the background on layer 0.
        return self.sprites.setdefault(n,{'file':'','x':0,'y':0,'z':0,'scale':100,'scale_x':0,'scale_y':0,'alpha':255,'visible':True,'center':None,'priority':n,'rotation':0})

    def image_meta(self,name):
        name=name.split('|')[0].lower().replace('.pgd','')
        return next((ASSETS[k] for k in (name,)+tuple(g+'/'+name for g in ('st','st1','bk','ev','etc','sd','em','system','face','face1')) if k in ASSETS),{'w':1280,'h':720,'x':0,'y':0})

    def mark_seen_image(self,name):
        if name.startswith(('ev','sd','etc_','etcev')):self.seen.add(name)

    def clear_face_layer(self,layer):
        for channel,binding in self.face_bindings.items():
            if binding['layer']==layer:
                self.faces.pop(channel,None)
                if channel==0:self.face=None

    def portrait(self,channel=0):
        binding=self.face_bindings.get(channel)
        if not binding or not self.window or self.text_frame=='main_base05':return None
        sprite=self.sprites.get(binding['layer'])
        if (not sprite or sprite.get('portrait_channel')!=channel
                or not sprite.get('visible',True) or sprite.get('alpha',255)<=0):return None
        return sprite

    def set_sprite(self,f,n,x,y,slots=False):
        self.clear_face_layer(n)
        name=self.filename(f)
        alias=softpal_effects.DATA['aliases'].get(name,{})
        name=alias.get('file') or name
        m=self.image_meta(name)
        if slots:
            # 43a6c0: the game's default 20-column positioning mode.
            x=-m['w'] if x<0 else 1280 if x>20 else 64*x-m['w']//2
            y={0:0,1:720-m['h']//2,2:720-m['h']}.get(y,0)
        else:
            if x==65535:x=m.get('x',0)
            if y==65535:y=m.get('y',0)
        user_data=self.sprites.get(n,{}).get('user_data',0)
        self.sprites.pop(n,None)
        self.sprite_serial=getattr(self,'sprite_serial',0)+1
        s=self.sprite(n);s.update(file=name,fileid=f,x=x,y=y,serial=self.sprite_serial,user_data=user_data)
        if alias.get('animation'):
            s['animation']=alias['animation'];s['animation_started_ms']=self.clock()
        flags=alias.get('flags',0)
        if flags&0x80000:s['alpha']=(alias['color']>>24)&255
        if flags&0x100000:s['scale']=alias['scale']
        if flags&0x60000:s['center']=alias['center']
        self.mark_seen_image(name)

    def native(self,sc,a):
        ret=0;event=None;group=sc>>16;op=sc&0xffff
        if group in (4,5,13):ret,event=softpal_audio.native(self,group,op,a,HOST)
        elif group==2:
            if op in (2,15,16,17,18,19,20):
                if len(a)>=4:
                    point=self.pc-12
                    if self.first_dialogue is None:self.first_dialogue=point
                    elif False:
                        # Recovery for pre-0.1.7 saves already beyond the
                        # native title boundary. New games stop at JMP 66.
                        self.finished=True
                        return 0,{'type':'end','reason':'legacy-title','pc':point}
                    voice,name,message,channel=a[:4];self.voice=self.filename(voice)
                    event={'type':'say','who':self.text(name),'text':self.text(message),'voice':self.voice,'pc':self.pc-12,
                           'async':op in (0x0f,0x11)}
            elif op==3:self.window=False
            elif op==4:self.window=True
            elif op==0x15:ret=int(self.window)
            elif op==0x16:self.text_frame=self.filename(a[0])
        elif group==3:
            if op in (2,3):
                # Native order: filename, layer, horizontal/vertical slots
                # for sp_set, pixel coordinates for sp_set_ex.
                self.set_sprite(*a[:4],slots=op==2)
            elif op==13:
                n,mode,milliseconds=a
                previous=self.sprites.pop(n,None)
                self.clear_face_layer(n)
                if previous and milliseconds>0 and mode==1:
                    # 44bde0 schedules sprite disposal through the selected
                    # effect. Retain its pixels on a temporary render layer.
                    ghost=128+n;previous=copy.deepcopy(previous)
                    # Portrait fades stay above the dialogue box. Dropping
                    # this marker sent their temporary layer into the scene
                    # renderer at a different position/order for one frame.
                    alpha=previous.get('alpha',255)
                    previous.update(alpha=0,transient=True)
                    self.sprites[ghost]=previous
                    if not hasattr(self,'pending_sprite_tracks'):self.pending_sprite_tracks=[]
                    self.pending_sprite_tracks.append(dict(layer=ghost,serial=previous.get('serial'),
                        start=0.0,duration=milliseconds/1000.0,op=8,delta={'alpha':-alpha}))
            elif op in (5,11):
                n=a[0]
                if n<0:
                    self.sprites.clear();self.faces.clear();self.face=None
                else:
                    for layer in range(n,n+(max(0,a[1]) if op==11 else 1)):
                        self.sprites.pop(layer,None)
                        self.clear_face_layer(layer)
            elif op==6:self.sprite(a[0])['alpha']=a[1]
            elif op==7:self.sprite(a[0])['priority']=max([s['priority'] for s in self.sprites.values()]+[0])+1
            elif op==8:
                s=self.sprites.get(a[0])
                if s:
                    self.strings[a[1]&0xfffffff]=s['file'];ret=s.get('fileid',-1)
                else:ret=-1
            elif op==9:self.sprite(a[0])['center']=tuple(a[1:3])
            elif op==14:
                n,x,y=a[:3];self.sprite(n).update(x=x,y=y)
            elif op==15:self.sprite(a[0])['rect_pos']=a[1:3]
            elif op==0x19:
                n,x,y=a[:3];s=self.sprite(n);s.update(x=s['x']+x,y=s['y']+y)
            elif op==0x11:self.sprite(a[0])['scale']=a[1]
            elif op==0x12:self.sprite(a[0]).update(rotation_x=a[1],rotation_y=a[2],rotation=a[3])
            elif op==0x13:
                channel,layer,x,y,variant=a
                self.face_bindings[channel]=dict(layer=layer,x=x,y=y,variant=variant)
            elif op==0x14:
                name,channel=self.filename(a[0]),a[1]
                binding=self.face_bindings.get(channel)
                if binding:
                    self.sprites.pop(binding['layer'],None);self.clear_face_layer(binding['layer'])
                    if name:
                        meta=self.image_meta(name)
                        x=(binding['x']-meta['w']//2 if binding['x']!=-1 else meta.get('x',0))+a[2]
                        y=(binding['y']-meta['h'] if binding['y']!=-1 else meta.get('y',0))+a[3]
                        self.set_sprite(a[0],binding['layer'],x,y)
                        self.sprites[binding['layer']]['portrait_channel']=channel
                        self.faces[channel]=dict(file=name,x=a[2],y=a[3])
                if channel==0:self.face=name or None
            elif op==0x17:
                binding=self.face_bindings.get(a[0])
                if binding:self.sprites.pop(binding['layer'],None)
                self.faces.pop(a[0],None)
                if a[0]==0:self.face=None
            elif op in (0x20,0x65):
                layer,file,x,y,w,h=a
                self.set_sprite(file,layer,x,y)
                self.sprites[layer]['canvas']=dict(w=w,h=h)
            elif op==0x26:
                layer,x,y,w,h,source,sx,sy,slot=a
                if layer in self.sprites and source in self.sprites:
                    # sp_bitblt (449300) copies the pixels immediately via
                    # PalCopySpriteToSpriteRGB; slots 0..7 additionally keep
                    # a live link. Reusing a slot replaces only the link, so
                    # earlier copies (the day card's date digits) remain.
                    target=self.sprites[layer]
                    blit=dict(source=source,x=x,y=y,w=w,h=h,sx=sx,sy=sy)
                    blits=target.setdefault('blits',{})
                    previous=blits.pop(slot,None) if slot>=0 else blit
                    if previous is not None:
                        baked=dict(previous,source_snapshot=copy.deepcopy(self.sprites.get(previous['source'],{})))
                        target.setdefault('baked_blits',[]).append(baked)
                    if slot>=0:blits[slot]=blit
            elif op==0x16:
                layer,text,x,y,flags=a
                if layer in self.sprites:
                    self.sprites[layer].setdefault('text_draws',[]).append(dict(
                        text=self.text(text),x=x,y=y,flags=flags,font=dict(self.font_state)))
            elif op==0x18:self.sprite(a[0])['rect']=a[1:5]
            elif op==0x1a:ret=self.sprite(a[0])['alpha']
            elif op==0x1f:
                # 43e4d0: compose an image rectangle into a parent sprite's
                # numbered slot. Used for the activity-count hearts.
                layer,x,y,w,h,file,sx,sy,slot=a
                if layer in self.sprites:
                    self.sprites[layer].setdefault('overlays',{})[slot]=dict(
                        file=self.filename(file),x=x,y=y,w=w,h=h,sx=sx,sy=sy)
            elif op==0x37:
                # 43dcb0 -> PalSpriteMaskAlpha: multiply destination alpha
                # by the TGA's blue channel inside the requested rectangle.
                layer,x,y,w,h,file,sx,sy,slot=a
                if layer in self.sprites:
                    self.sprites[layer].setdefault('alpha_masks',{})[slot]=dict(
                        file=self.filename(file),x=x,y=y,w=w,h=h,sx=sx,sy=sy)
            elif op==0x1c:
                s=self.sprites.get(a[0])
                if s:
                    for field,dst in zip(('x','y','z'),a[1:4]):
                        if dst>=0:self.memory[0x40634+dst*4]=s.get(field,0)
            elif op in (0x1d,0x1e):
                s=self.sprites.get(a[0]);ret=(s.get('canvas') or self.image_meta(s['file']))['w' if op==0x1d else 'h'] if s else -1
            elif op==0x24:ret=self.sprite(a[0])['scale']
            elif op==0x22:self.sprite(a[0])['user_data']=a[1]
            elif op==0x23:ret=self.sprite(a[0]).get('user_data',0)
            elif op==0x25:self.sprite(a[0])['tint']=a[1]&0xffffff
            elif op==0x0c:
                sprite=self.sprite(a[0]);option=a[1]
                if softpal_filters.needs_snapshot(sprite) and 'box_snapshot' not in sprite:
                    sprite['box_snapshot']=softpal_filters.snapshot(sprite,self.sprites if 5<=option<=12 else None)
                    sprite['box_source']=softpal_filters.snapshot_name(sprite['box_snapshot'])
                if option and 'option_backup' not in sprite:
                    sprite['option_backup']=dict(source=sprite.get('box_source',sprite['file']),
                        filters=copy.deepcopy(sprite.get('box_filters',[])))
                backup=sprite.get('option_backup')
                if backup:
                    sprite['box_source']=backup['source']
                    sprite['box_filters']=copy.deepcopy(backup['filters'])
                    if 1<=option<=12:sprite['box_filters'].append([-1,option,0])
                    if not option:sprite.pop('option_backup',None)
                sprite['filter']=option
            elif op in (0x2c,0x2d):
                if a[0] in self.sprites:self.sprites[a[0]]['locked']=op==0x2c
            elif op==0x35:self.sprite(a[0])['aspect_position']=a[1]
            elif op==0x10:self.sprite(a[0])['blend']=a[1]
            elif op==0x28:
                layer,colour,x,y,w,h=a
                s=self.sprite(layer);name=self.filename(colour)
                s['paint']=dict(colour=name if name.startswith('#') else '#%08x'%(colour&0xffffffff),x=x,y=y,w=w,h=h)
            elif op==0x3f:
                target,source,x,y,passes,slot=a
                original=self.sprites.get(source)
                destination=self.sprites.get(target)
                if original and destination:
                    if softpal_filters.needs_snapshot(original) and 'box_snapshot' not in original:
                        original['box_snapshot']=softpal_filters.snapshot(original)
                        original['box_source']=softpal_filters.snapshot_name(original['box_snapshot'])
                    destination['box_source']=original.get('box_source',original['file'])
                    if original.get('box_snapshot'):destination['box_snapshot']=copy.deepcopy(original['box_snapshot'])
                    initial=([[-1,original['filter'],0]] if original.get('filter') in (1,2,3,4) else [])
                    destination['box_filters']=list(original.get('box_filters',initial))+[[max(0,x),max(0,y),max(0,passes)]]
            elif op==0x43:
                layer,x,y,w,h,channel,source,sx,sy,source_channel,mode=a
                saved_source=copy.deepcopy(self.sprites.get(source,{}))
                self.sprite(layer)['channel_copy']=dict(x=x,y=y,w=w,h=h,channel=channel,source=source,
                    source_snapshot=saved_source,sx=sx,sy=sy,source_channel=source_channel,mode=mode)
            elif op==0x64:
                layer,x,y,w,h,colour,mode=a
                self.sprite(layer).setdefault('boxfills',[]).append(dict(x=x,y=y,w=w,h=h,colour=colour,mode=mode))
            elif op==0x52:
                self.sprite(a[0])['render_slots']={}
                self.target_render_list=[]
            elif op==0x53:
                layer,source,slot=a
                self.sprite(layer).setdefault('render_slots',{})[slot]=source
                if not hasattr(self,'target_render_list'):self.target_render_list=[]
                self.target_render_list.append(source)
            elif op==0x54:
                layer,slot=a
                target=self.sprites.get(layer)
                if target:
                    # Delay imports identify 4ebc40/50 as target-list clear/add
                    # and 4ebbf4 as PalSpriteRenderCopy. This is a pixel copy,
                    # so later source disposal must not erase the result.
                    sources={number:copy.deepcopy(self.sprites[number])
                        for number in getattr(self,'target_render_list',[])
                        if number!=layer and number in self.sprites}
                    for number,source in sources.items():
                        source['visible']=True;source.pop('portrait_channel',None)
                    target['capture']=sources
                    target['capture_transparent']=True
                    meta=target.get('canvas') or self.image_meta(target['file'])
                    target['canvas']=dict(w=meta['w'],h=meta['h'])
            elif op==0x21:self.sprite(a[0]).pop('animation',None)
            elif op==0x27:
                s=self.sprites.get(a[0])
                if s:s['shake_serial']=s.get('shake_serial',0)+1
                if s and a[3]:
                    if not hasattr(self,'pending_sprite_tracks'):self.pending_sprite_tracks=[]
                    self.pending_sprite_tracks.append(dict(layer=a[0],serial=s.get('serial'),start=0.0,
                        duration=max(0,a[3])/1000.0 if a[3]>0 else 1.0,period=1.0 if a[3]<0 else None,
                        op=7,delta={},shake=a[1:3],shake_serial=s['shake_serial']))
            elif op==0x2e:self.sprite(a[0])['visible']=True
            elif op==0x2f:self.sprite(a[0])['visible']=False
            elif op==0x30:ret=int(a[0] in self.sprites)
            elif op==0x31:
                parent,child,x,y,slot=a
                for attached in self.sprites.values():
                    if attached.get('parent')==parent and attached.get('parent_slot')==slot:
                        attached.pop('parent',None)
                s=self.sprites.get(child)
                if s:
                    p=self.sprites.get(parent,{})
                    s.update(parent=parent,parent_slot=slot,parent_origin=(p.get('x',0),p.get('y',0)),
                        parent_scale=p.get('scale',100),parent_center=p.get('center'),parent_rotation=p.get('rotation',0))
                    s.update(x=p.get('x',0)+x,y=p.get('y',0)+y)
            elif op==0x33:
                if not hasattr(self,'image_copies'):self.image_copies={}
                self.image_copies[a[0]]=copy.deepcopy(self.sprites.get(a[0],{}))
            elif op==0x36:
                target=self.sprites.get(a[0])
                if target:
                    # PalGetBackBuffer copies pixels, not live layer IDs.
                    # Keep an independent scene graph for its later reveal.
                    target['capture']=copy.deepcopy({n:s for n,s in self.sprites.items()
                        if n!=a[0] and not n&0x0f000000 and 'portrait_channel' not in s})
                    target['canvas']=dict(w=1280,h=720)
            elif op==0x34:
                old=getattr(self,'image_copies',{}).pop(a[0],{})
                if old:self.queue_image_transition(a[0],old,a[2])
            elif op==0x39:
                s=self.sprites.get(a[0])
                if s:
                    s['animation']=self.filename(a[1]);s['animation_token']=getattr(self,'events',0)
                    s['animation_started_ms']=self.clock()
            elif op==0x32:
                # 440d70 preserves transforms while replacing the image.
                f,n=a[:2];s=self.sprite(n);previous=copy.deepcopy(s);old=self.image_meta(s['file'])
                name=self.filename(f);new=self.image_meta(name)
                s.update(file=name,fileid=f,x=s['x']+(old['w']-new['w'])//2,y=s['y']+(old['h']-new['h'])//2)
                self.mark_seen_image(name)
                if len(a)>3:self.queue_image_transition(n,previous,a[3])
            elif op==0x6d:
                self.particle_args=list(a)
                self.particle_elapsed=0
                self.particle_finished=False
                self.particle_duration=max(1,a[5])
                self.particle_source=copy.deepcopy(self.sprites.get(a[0],{}))
                event={'type':'particle_init','args':list(a),'source':self.particle_source}
            elif op==0x6e:
                self.particle_elapsed=a[0]
                self.particle_finished=a[0]>=getattr(self,'particle_duration',6000)
                if hasattr(self,'particle_args'):
                    s=self.sprite(self.particle_args[0]);s['particle']=dict(args=self.particle_args,elapsed=a[0],source=self.particle_source)
                event={'type':'particle_update','elapsed':a[0]}
            elif op==0x6f:ret=int(getattr(self,'particle_finished',True))
            else:self.unknown[sc]+=1
        elif group==6:
            if op==0:
                self.choices=[]
                self.choice_targets=[]
            elif op in (1,2):
                t=next((self.text(x) for x in a if self.text(x)),'')
                if t:
                    self.choices.append(t)
                    # The native select command stores the current script
                    # point (reg 3) alongside each item.
                    self.choice_targets.append(a[1] if op==2 and len(a)>=2 else self.reg[3] if len(self.reg)>3 else 0)
            elif op==3 and self.choices:
                targets=list(self.choice_targets)
                event={'type':'choice','items':list(self.choices),'dest':self.last_dest}
                if len(targets)==len(self.choices) and any(targets):
                    event['choice_targets']=targets
                    self.choice_targets=targets
        elif group==7:
            if op in (0,3):
                self.waits+=1;event={'type':'wait','duration':max(a[0] if a else 0,0)/1000.0}
                if op==3:event['sync']=True
                if HOST is None:
                    self.clock_ms=(max(self.clock_ms,(self.sync_origin_ms or 0)+max(a[0],0))
                                   if op==3 else self.clock_ms+max(a[0],0))
            elif op in (1,7):event={'type':'wait_click','duration':max(a[0],0)/1000.0 if a and a[0]>=0 else None}
            elif op==2:
                self.sync_clock=0;self.sync_origin_ms=self.clock();event={'type':'sync_begin'}
            elif op==4:self.sync_origin_ms=None;event={'type':'sync_end'}
            elif op==5:
                self.clock(advance=True);event={'type':'frame'}
            elif op==8:
                if HOST is None:self.sync_clock=getattr(self,'sync_clock',0)+16;ret=self.sync_clock
                else:
                    ret=max(0,self.clock()-(self.sync_origin_ms or 0))
                    event={'type':'frame'}
        elif group==8:
            if op in (3,0x29):
                if len(a)>=7:
                    groupid,number,f,x,y,w,h=a[:7];self.buttons[(groupid,number)]={'file':self.filename(f),'x':x,'y':y,'w':w,'h':h,'visible':True}
            elif op==1:self.buttons={k:v for k,v in self.buttons.items() if k[0]!=a[0]}
            elif op in (4,5):
                if (a[0],a[1]) in self.buttons:self.buttons[(a[0],a[1])]['visible']=op==5
            elif op==0x11:
                options=[(n,v) for (g,n),v in self.buttons.items() if g==a[0] and v['visible']]
                if options:event={'type':'buttons','items':options,'dest':self.last_dest}
                else:ret=-1
            elif op in (0x17,0x19):ret=-1
        elif group==9:
            if op==0x0e:ret=0
            elif op==0x35:ret=len(self.calls)
            elif op in (0x11,0x1b,0x1e):
                field={0x11:'type',0x1b:'size',0x1e:'effect'}[op]
                ret=self.font_state[field];self.font_state[field]=a[0]
            elif op in (0x1c,0x1d,0x1f):ret=self.font_state[{0x1c:'size',0x1d:'type',0x1f:'effect'}[op]]
            elif op==0x13:self.font_state.update(colour=a[0],background=a[1])
            elif op==0x37:ret=self.font_state['colour' if a[0]==0 else 'background']
            elif op in (0x3f,):ret=1
            elif op in (0x21,0x3e):ret=0
            elif op==0x22:ret=0x800000
        elif group==10:
            if op==9:ret=0
            elif op in (0x22,):ret=0
        elif group==11:
            if op==0:
                f=next((self.filename(x) for x in a if self.filename(x).endswith(('.mpg','.avi')) or self.filename(x)=='opening'),'')
                if f:event={'type':'movie','file':f}
            elif op==1:
                file,layer,x,y=a[:4]
                self.set_sprite(file,layer,x,y)
                self.sprite(layer).update(movie=True,movie_loop=bool(a[5]) if len(a)>5 else False,movie_play=True,
                    movie_started_ms=self.clock(),movie_pos=0.0,movie_volume=1.0,
                    movie_start=max(0,a[6])/1000.0 if len(a)>6 else 0,
                    movie_end=max(0,a[7])/1000.0 if len(a)>7 else 0)
                ret=1;event={'type':'movie_sprite','layer':layer,'args':a}
            elif op==2:
                self.sprites.pop(a[0],None)
                if HOST is not None:HOST.stop_movie(a[0],defer=getattr(self,'_presentation_transaction',False))
            elif op==3:
                s=self.sprites.get(a[0],{});metadata=MOVIES.get(s.get('file',''),{})
                s['movie_loop']=False
                remaining=max(0,(s.get('movie_end') or metadata.get('duration',0))-s.get('movie_pos',0))
                if HOST is None:self.clock_ms+=int(remaining*1000)
                event={'type':'movie_wait','layer':a[0],'duration':remaining}
            elif op in (4,5):
                if a[0] in self.sprites:self.sprites[a[0]]['movie_locked']=op==4
            elif op in (6,7):
                if a[0] in self.sprites:
                    sprite=self.sprites[a[0]]
                    if op==7:
                        sprite['movie_pos']=max(sprite.get('movie_pos',0),
                            (self.clock()-sprite.get('movie_started_ms',self.clock_ms))/1000.0)
                    else:
                        if self.movie_status(a[0])&4:
                            sprite['movie_pos']=sprite.get('movie_start',0)
                            sprite['movie_generation']=sprite.get('movie_generation',0)+1
                        sprite['movie_started_ms']=self.clock()-int(sprite.get('movie_pos',0)*1000)
                    sprite['movie_play']=op==6
                    if op==6 and len(a)>1:sprite['movie_loop']=bool(a[1])
                    event={'type':'movie_sprite','layer':a[0],'args':a}
            elif op==0xc:
                ret=self.movie_status(a[0])
                if HOST is not None:event={'type':'frame'}
            elif op==0xd:
                if a[0] in self.sprites:
                    self.sprites[a[0]]['movie_volume']=max(0,a[1])/100.0
                    event={'type':'movie_sprite','layer':a[0],'args':a}
        elif group==15:pass
        elif group==21:
            if op==2:
                ret=self.threads_enabled;self.threads_enabled=a[0]
            else:self.unknown[sc]+=1
        elif group==16:
            if op==1:event={'type':'shake','args':a}
            elif op==2:event={'type':'flash','args':a}
        elif group==17:
            if op==0x17:self.active_action=a[0]
            elif op==0x18:ret=self.active_action
            elif op==3:
                bank=self.active_action if a[0]<0 else a[0]
                self.actions={k:v for k,v in self.actions.items() if k[0]!=bank}
            elif op in (0,1,2):
                bank=self.active_action if a[0]<0 else a[0]
                sections=sorted(k for k in self.actions if k[0]==bank)
                tracks=softpal_effects.action_tracks(self,sections)
                if op==2:
                    period=max((t['start']+t['duration'] for t in tracks),default=0)
                    for track in tracks:track['period']=period
                if bank in self.action_clear_after:
                    for key in sections:self.actions.pop(key,None)
                    self.action_clear_after.discard(bank)
                event={'type':'transition','duration':max(a[1] if len(a)>1 else 0,0)/1000.0,
                       'tracks':tracks,'async':op!=1,'loop':op==2,'bank':bank}
            elif op==0x24:ret=0
            elif op==0x1c:self.actions={};self.action_clear_after.clear()
            elif op==0x1e:
                # 414dc0 requests clearing the action bank after execution;
                # it must not discard commands that have yet to run.
                self.action_clear_after.add(self.active_action if a[0]<0 else a[0])
            elif op>=5:self.actions.setdefault((self.active_action,a[0]),[]).append((op,a[1:]))
        elif group==18:
            if op==0x53:
                index,column,destination=a[:3]
                if not 0<=index<len(TIPS):ret=-1
                elif column in (5,6):ret=self.tips_flags.get((index,column),0)
                elif destination&0x10000000 and 0<=column<4:
                    key=destination&0xfffffff
                    self.strings[key]=self.strings.get(key,'')+TIPS[index][column]
                    ret=index
                else:ret=0 if column==4 else index
            elif op==0x56:
                index,column,value=a[:3]
                if not 0<=index<len(TIPS):ret=-1
                elif column in (5,6):self.tips_flags[index,column]=value&255
            elif op==0x57:
                # The VM owns rollback state; the renderer persists unlocked
                # TIPS through port_record_progress, alongside CG progress.
                event={'type':'tips_save'}
            elif op==5:
                # 426ea0: numeric substring (or signed byte for length zero).
                # LIST_STAND initialization uses the character number in ST01...
                # as an index; returning zero overwrites its own file handle.
                source=self.filename(a[0]).encode('cp932',errors='replace')
                start,length=a[1:3];part=source[max(0,start):max(0,start)+max(0,length)]
                if length:ret=int(part) if part and all(48<=c<=57 for c in part) else 0
                elif 0<=start<len(source):ret=source[start] if source[start]<128 else source[start]-256
            elif op in (3,0x6d):
                strings=[self.filename(x) if op==3 else self.text(x) for x in a[:2]]
                # 427150 is stristr (contains); 42ab80 is text inequality.
                ret=int(strings[1].lower() in strings[0].lower()) if op==3 else int(strings[0].lower()!=strings[1].lower())
            elif op in (6,0x80):ret=self.new_string()
            elif op==7 and len(a)>=2:
                dst,f=a[:2];self.strings[dst&0xfffffff]=self.filename(f)
            elif op in (0x3a,) and len(a)>=2:self.strings[a[0]&0xfffffff]=self.text(a[1])
            elif op==4 and len(a)>=2:self.strings[a[0]&0xfffffff]=self.strings.get(a[0]&0xfffffff,'')+self.filename(a[1])
            elif op==9:
                dst,fmt=a[:2];s=self.text(fmt)
                vals=a[2:];vi=iter(vals)
                def sub(m):
                    v=next(vi,0);k=m.group()[-1]
                    if k in ('f','c','d','e','g','t','s'):
                        if k=='t':return self.text(v)
                        if k=='f':return self.filename(v)
                    try:return m.group()%v
                    except Exception:return str(v)
                self.strings[dst&0xfffffff]=re.sub(r'%[0-9.]*[a-zA-Z]',sub,s)
            elif op==8:ret=int(bool(self.filename(a[0]) if a else ''))
            elif op==0xf:ret=len(SCENARIO['files'])
            elif op in (0x25,0x24):
                parser=configparser.ConfigParser(interpolation=None,strict=False,inline_comment_prefixes=(';',))
                try:parser.read_string(SCENARIO['tables'][self.filename(a[-1])])
                except Exception:pass
                section,key=self.text(a[0]),self.text(a[1])
                value=parser.get(section,key,fallback=None)
                if value is not None:value=value.strip().strip('"')
                if op==0x25:
                    try:ret=int(value,0) if value is not None else a[2]
                    except ValueError:ret=a[2]
                else:self.strings[a[3]&0xfffffff]=value if value is not None else self.filename(a[2])
            elif op==0x15:ret=len(self.filename(a[0])) if a else 0
            elif op==0x6b:ret=len(port_text.native_bytes(self.text(a[0])))
            elif op==0x77:
                dst,source,start,length=a
                self.strings[dst&0xfffffff]=port_text.native_slice(self.text(source),start,length)
            elif op==0x78:
                data=port_text.native_bytes(self.text(a[0]));index=a[1]
                ret=(data[index] if data[index]<128 else data[index]-256) if 0<=index<len(data) else 0
            elif op==0x1e:
                name=self.filename(a[0]);source=SCENARIO.get('tables',{}).get(name.lower(),'')
                source='\n'.join(line for line in source.splitlines() if line.strip() and not line.lstrip().startswith(('//',';')))
                cells=[];pool={};offset=0
                for row in csv.reader(io.StringIO(source)):
                    for token in row:
                        token=token.strip()
                        if not token:continue
                        try:value=int(token,0) if token.lower().startswith(('0x','-0x')) else int(token)
                        except ValueError:
                            value=signed(0x80000000|offset);pool[offset]=token;offset+=2+len(port_text.native_bytes(token))
                        cells.append(value)
                self.handleid+=1;self.handles[self.handleid]=read_only_table(cells,pool);self.filepos[self.handleid]=0;ret=self.handleid if cells else 0
            elif op==0x1f:
                handle,dst,count=a[:3];cells=self.handles.get(handle,([],{}))[0];idx=self.filepos.get(handle,0)//4
                ret=int(0<=idx and idx+count<=len(cells))
                if ret:
                    # Native VM+45e40 points at VM+40634 (466a86), the
                    # type-5 data buffer, not the register bank.
                    for j in range(count):self.memory[0x40634+(dst+j)*4]=cells[idx+j]
                    self.filepos[handle]=(idx+count)*4
            elif op==0x22:
                handle,pos,dst=a[:3];pool=self.handles.get(handle,([] ,{}))[1];self.strings[dst&0xfffffff]=pool.get(pos&0x7fffffff,'')
            elif op==0x20:pass
            elif op==0x21:
                handle,pos,origin=a[:3]
                base=(0,self.filepos.get(handle,0),len(self.handles.get(handle,([],{}))[0])*4)[origin]
                self.filepos[handle]=max(0,base+pos*4)
            elif op==0x79:
                ret=self.clock(advance=True)
                # GetTickCount is a query, not a presentation boundary. The
                # date reveal sets alpha before reading its initial clock and
                # only then sets the first crop. Yielding here flashes the
                # entire card before the actual frame/refresh instruction.
            elif op==0x7f:ret=-100000
            elif op==0xd and a:self.seen.add(self.filename(a[0]))
            else:self.unknown[sc]+=1
        elif group==20:
            lo,hi=(a+[0,0])[:2];ret=random.Random(self.pc).randint(min(lo,hi),max(lo,hi))
        elif group==22:
            # Presentation transaction: native 'run' commits sprites/actions.
            event={'type':'transition','duration':max(a[1] if len(a)>1 else 0,0)/1000.0,
                'mode':a[0] if a else 0}
        elif group==23:ret=0
        else:self.unknown[sc]+=1
        if event and getattr(self,'pending_sprite_tracks',None):
            event['sprite_tracks']=self.pending_sprite_tracks
            self.pending_sprite_tracks=[]
        return ret,event

    def freeze_sprite_image(self,sprite,ancestors=()):
        result=copy.deepcopy(sprite)
        for blit in result.get('blits',{}).values():
            source=blit['source']
            if source in self.sprites and source not in ancestors:
                blit['source_snapshot']=self.freeze_sprite_image(self.sprites[source],ancestors+(source,))
        return result

    def queue_image_transition(self,layer,old,milliseconds):
        s=self.sprites.get(layer)
        if not s or old.get('file')==s.get('file') or milliseconds<=0:return
        if not hasattr(self,'pending_sprite_tracks'):self.pending_sprite_tracks=[]
        self.pending_sprite_tracks.append(dict(layer=layer,serial=s.get('serial'),
            start=0.0,duration=milliseconds/1000.0,op=0,delta={},
            image_from=old['file'],image_from_state=self.freeze_sprite_image(old,(layer,))))

    def apply_action(self,op,a):
        if not a or op==9:return  # section delay has no sprite argument
        if op in (0x23,0x25):
            source=self.sprites.get(a[0]);dest=self.sprites.get(a[2])
            if source and dest:
                source=self.freeze_sprite_image(source,(a[0],))
                softpal_effects.copy_sprite_pixels(dest,source)
                dest['alpha']=255 if op==0x23 else 0
            return
        s=self.sprites.get(a[0])
        if s is None:return
        # Native action finalizers at 411270/4116e0, 40f890 and 410820
        # accumulate deltas. 40fa90 alone sets a horizontal stand slot.
        if op in (5,0x1d,0x0e,0x0f,0x2b) and len(a)>=4:
            s.update(x=s['x']+a[1],y=s['y']+a[2],z=s.get('z',0)+a[3])
        elif op==6 and len(a)>=3:
            w=self.image_meta(s['file'])['w'];slot=a[1]
            s['x']=-w if slot<0 else 1280 if slot>20 else slot*64-w//2
        elif op==8 and len(a)>=2:s['alpha']+=a[1]
        elif op==0x2c and len(a)>=2:s['alpha']+=a[1]
        elif op==0x0a and len(a)>=4:
            s['rotation_x']=s.get('rotation_x',0)+a[1]
            s['rotation_y']=s.get('rotation_y',0)+a[2]
            s['rotation']+=a[3]
        elif op==0x0b and len(a)>=2:s['scale']+=a[1]
        elif op==0x14 and len(a)>=3:s['scale']+=a[2]
        elif op==0x2f and len(a)>=4:
            s['scale_x']=s.get('scale_x',0)+a[2]
            s['scale_y']=s.get('scale_y',0)+a[3]
        elif op==0x13 and len(a)>=5:s['rect']=a[1:5]

    def respond(self,value,dest=0,targets=None):
        if not hasattr(self,'choice_history'):self.choice_history=[]
        self.choice_history.append((self.pc,value,dest))
        self.selected=value
        self.reg[dest]=value+getattr(self,'choice_return_base',0)
        self.choice_return_base=0
        pending=getattr(self,'choice_targets',[]) if targets is None else targets
        if not pending and self.choices:
            # Older saves at end_select have no continuation metadata. Recover
            # the native item targets so refusing the contract cannot fall
            # through into the first (accept) block after loading such a save.
            pending=self.saved_choice_targets()
        self.choice_targets=[]
        if 0<=value<len(pending) and pending[value]:
            self.pc=self.target(pending[value])

    def saved_choice_targets(self):
        if SCENARIO['instructions'].get(self.pc-12)!=[23,[0x60003,0]]:return []
        targets=[];point=0
        for pc in sorted(p for p in SCENARIO['instructions'] if self.pc-4096<=p<self.pc):
            op,args=SCENARIO['instructions'][pc]
            if op==23 and args[0] in (0x60000,0x60001):targets=[];point=0
            elif op==1 and args[0]==0x40000003 and args[1]<0x10000000:point=args[1]
            elif op==23 and args[0]==0x60002:targets.append(point)
        return targets if len(targets)==len(self.choices) else []

    def skip_launcher_prelude(self):
        """Skip only CAUTION01-03, preserving the opening viewpoint card."""
        saw_caution = False
        for _ in range(128):
            before=self.clone()
            event = self.next_event()
            if any(s.get('file','').lower() == 'caution03' for s in self.sprites.values()):
                saw_caution = True
            if saw_caution and any(s.get('file') and not s['file'].startswith('caution')
                                   for s in self.sprites.values()):
                # Leave the first story event pending for the renderer. The
                # old background-based boundary swallowed SHITEN_02 entirely.
                self.__dict__.clear();self.__dict__.update(before.__dict__)
                return
            if event.get('type') == 'end':
                return
        raise RuntimeError('launcher prelude did not reach the first prologue background')

    def next_event(self,limit=250000):
        self._presentation_transaction=True
        try:return self._next_event(limit)
        finally:self._presentation_transaction=False

    def _next_event(self,limit=250000):
        for step in range(limit):
            if self.finished:return {'type':'end'}
            current=self.pc
            if current not in SCENARIO['instructions']:raise RuntimeError('Invalid instruction address %08x'%current)
            op,a=SCENARIO['instructions'][current];self.pc+=4+4*len(a)
            if op==1:self.set(a[0],self.value(a[1]))
            elif op in (2,3,4,5,6,7,8,12,13,14,15,16,17,18,19,26,27,28):
                x,y=self.value(a[0]),self.value(a[1])
                if op==2:v=x+y
                elif op==3:v=x-y
                elif op==4:v=x*y
                elif op==5:v=int(x/y) if y else 0
                elif op==6:v=x&y
                elif op==7:v=x|y
                elif op==8:v=x^y
                elif op==12:v=int(x==y)
                elif op==13:v=int(x!=y)
                elif op==14:v=int(x<=y)
                elif op==15:v=int(x>=y)
                elif op==16:v=int(x<y)
                elif op==17:v=int(x>y)
                elif op==18:v=int(bool(x) or bool(y))
                elif op==19:v=int(bool(x) and bool(y))
                elif op==26:v=x-int(x/y)*y if y else 0
                elif op==27:v=x<<(y&31)
                elif op==28:v=x>>(y&31)
                self.set(a[0],v)
            elif op==9:
                target=self.value(a[0])
                if self.replay and target==SCENARIO.get('replay_end_point',-1):
                    self.finished=True
                    return {'type':'end','reason':'replay','pc':current}
                # Native endings and the in-game title command jump to POINT
                # 66 (0x484): initialize, then enter the main menu (POINT 67).
                # The port supplies that menu itself. Continuing past this
                # boundary would start the prologue and its viewpoint card.
                if target==SCENARIO.get('title_point',-1):
                    self.finished=True
                    return {'type':'end','reason':'title','pc':current}
                self.pc=self.target(target)
            elif op==10:
                if not self.value(a[1]):self.pc=self.target(a[0])
            elif op==11:
                target=self.value(a[0])
                if target==91:
                    self.reg[0]=0
                    if getattr(self,'title_reached',False):
                        self.finished=True
                        return {'type':'end','reason':'title','pc':current}
                    self.title_reached=True
                    return {'type':'title','pc':current}
                else:self.calls.append(self.pc);self.pc=self.target(target)
            elif op==20:self.set(a[0],int(not self.value(a[0])))
            elif op==21:self.finished=True;return {'type':'end'}
            elif op==23:
                sc,dest=a;self.last_dest=dest;args=self.native_args(sc);ret,event=self.native(sc,args)
                if dest:self.reg[dest]=ret
                self.trace.append((current,sc,tuple(args)));self.trace=self.trace[-48:]
                if event:self.events+=1;return event
            elif op==24:
                if not self.calls:self.finished=True;return {'type':'end'}
                self.pc=self.calls.pop()
                if self.replay_stop_depth is not None and len(self.calls)<self.replay_stop_depth:
                    self.finished=True;return {'type':'end'}
            elif op==29:self.set(a[0],-self.value(a[0]))
            elif op==30:
                if not self.stack:raise RuntimeError('POP underflow at %08x'%current)
                self.set(a[0],self.stack.pop())
            elif op==31:self.stack.append(self.value(a[0]))
            elif op==32:
                n=self.value(a[0])
                if n>len(self.stack):raise RuntimeError('ENTER underflow at %08x'%current)
                for i in range(n):self.args.append(self.stack.pop())
                self.frames.append(len(self.stack))
                self.stack.append(len(self.args))
            elif op==33:
                n=self.value(a[0])
                if n:del self.args[-n:]
                if not self.stack:raise RuntimeError('LEAVE underflow at %08x'%current)
                self.stack.pop()
                self.frames.pop()
            elif op in (22,25):pass
            else:raise RuntimeError('Unknown opcode %x at %x'%(op,current))
        raise RuntimeError('SoftPal loop limit at %08x'%self.pc)


class SceneState:
    """Only presentation data belongs in a displayable's retained state."""
    def __init__(self,sprites):self.sprites=sprites
    image_meta=SoftPalVM.image_meta
