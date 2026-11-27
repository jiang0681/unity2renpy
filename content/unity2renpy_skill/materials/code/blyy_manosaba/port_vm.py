"""Naninovel program compatibility layer. No executable source is evaluated.

The program counter, call stack, variables, actor state and choice continuations
are rollback-aware and are serialized by Ren'Py together with its scene lists.
"""
import ast
import copy
import json
import math
import operator
import re
import hashlib

try:
    from renpy.revertable import RevertableObject as Object, RevertableDict as Dict, RevertableList as List
except ImportError:
    Object, Dict, List = object, dict, list

DB = {}

def camera_offset(value):
    """ModifyCamera converts its decimal list to Vector3 with zero defaults."""
    result=[0.,0.,0.]
    for i,v in enumerate((value or [])[:3]):
        if v is not None:result[i]=float(v)
    return result

class PortError(Exception):
    pass

def install(db):
    DB.update(db)

def normalize_audio(name):
    name = str(name or '').lower().replace('ambient_', 'ambi_')
    name = re.sub(r'^sfx_scenario_', 'sfx_', name)
    name = re.sub(r'(?<=_)0+(?=\d)', '', name)
    name = re.sub(r'_(loop|intro)$', '', name)
    # Scenario shorthand Song_1..4 names the first (only) segment of each song.
    name = re.sub(r'^(song_\d+)$', r'\1_1', name)
    return name.split(' ')[0]

def audio_path(name):
    if not name:
        return None
    name=str(name).rsplit('/',1)[-1]
    if name in DB['audio']:
        return DB['audio'][name]
    return DB.get('audio_aliases', {}).get(normalize_audio(name))

def localized_text(script, text_id, fallback):
    return DB.get('localizations',{}).get(DB.get('_language','zh-Hans'),{}).get(script.split('/')[-1],{}).get(text_id,fallback)

def literal_ruby(text):
    # The engine tokenizer can drop opening punctuation immediately before
    # a rich-text tag, including trial links and colors as well as ruby.
    # Keep it in the text token without adding visible spacing or link area.
    return re.sub(r'([【「『（《〈])(?=\{(?!\{))', lambda m:m[1]+'\u2060', text)

def plain(text, base_size=48):
    text = str(text or '').replace('<br>', '\n').replace('<br/>', '\n').replace('<br />', '\n')
    text = text.replace('{','{{')
    text = re.sub(r'<ruby=["\']?([^>"\']+)["\']?>(.*?)</ruby>', r'{rb}\2{/rb}{rt}\1{/rt}', text)
    for tag in ('b', 'i', 'u', 's'):
        text = text.replace('<'+tag+'>', '{'+tag+'}').replace('</'+tag+'>', '{/'+tag+'}')
    text = re.sub(r'<space=([+-]?[\d.]+)(?:px)?>', lambda m:'{space='+str(round(float(m[1])))+'}', text)
    text = re.sub(r'<voffset=([+-]?[\d.]+)(?:px|em)?>', lambda m:'{port_voffset='+m[1]+'}', text).replace('</voffset>', '{/port_voffset}')
    text = re.sub(r'<(?:color=([^>]+))>', r'{color=\1}', text)
    text = text.replace('</color>', '{/color}')
    text = re.sub(r'<link=["\']?([^>"\']+)["\']?>', r'{a=trial:\1}', text).replace('</link>', '{/a}')
    def size_tag(m):
        value=m[1].strip('"\'')
        try:
            size=float(value[:-2])*base_size if value.endswith('em') else float(value[:-1])*.01*base_size if value.endswith('%') else float(value)
            return '{size='+str(max(1,round(size)))+'}'
        except ValueError:return '{size='+str(base_size)+'}'
    text = re.sub(r'<size=([^>]+)>', size_tag, text).replace('</size>', '{/size}')
    text = re.sub(r'<[^>]+>', '', text)
    # Original brackets are literal text, not Ren'Py interpolation.
    return literal_ruby(text)

def history_voice_key(who, text):
    # Debate adds these controls after the source line; they are not part of
    # the identity of a history entry (including entries from old saves).
    text=re.sub(r'\{w=86400\}\{nw\}$','',text)
    return hashlib.sha256(((who or '')+'\0'+text).encode('utf8')).hexdigest()

class VM(Object):
    def __init__(self, script='Act01_Chapter01/Act01_Chapter01_Adv01', persistent_vars=None, read=None, unlocked=None):
        self.script, self.pc = script, 0
        self.stack = List()
        self.blocks = List()
        self.variables = Dict(DB.get('defaults', {}))
        self.variables.update(persistent_vars or {})
        self.variables.update(enableDebugSkip=False, isDebugDirectJump=False, debateWaitTime=1.4, courtStandCount=13)
        self.choices = List()
        self.actors = Dict()
        self.book = Dict()
        # These are monotonic progress, including across rollback/retries.
        # RevertableDict._clean copies every entry on the first write in EACH
        # line, retaining hundreds of full playthrough tables in rollback.
        self.unlocked = dict(unlocked or {})
        self.read = dict(read or {})
        self.spawned = Dict()
        self.ui = Dict(ControlPanel=True, AutoToggle=True)
        self.trial = False
        self.debate = False
        self.timer = 0.0
        self.timer_paused = True
        self.health = 5
        self.printer = 'Default'
        self.printer_visible = True
        self.camera = Dict(offset=[0, 0, 0], zoom=0.0, roll=0.0)
        self.focus = ''
        self.second_focus = ''
        self.last_voice = None
        self.last_text_id = ''
        self.pending_event = None
        self.stopped = False
        self.diagnostics = List()
        self.upgrade()

    def upgrade(self):
        """Fill new state fields when restoring a Port 0.2 save."""
        for name in ('read','unlocked'):
            if type(getattr(self,name)) is not dict:setattr(self,name,dict(getattr(self,name)))
        self.camera['offset']=camera_offset(self.camera.get('offset'))
        defaults = dict(input_enabled=True, inputs=Dict(), script_skip=False,
                        ui_toggle=Dict(), printer_id='Normal', printer_states=Dict(),
                        stage=None, stage_screens=Dict(), court_fire=False,
                        trial_paused=True, reset_serial=0, audio_state=Dict(),
                        animation_state=Dict(), mattes=Dict(), execution_charge=0.,voice_author='')
        defaults.update(credits=Dict(),ui_motion=Dict(),choice_origin=None,book_read=Dict(),retry_state=None,retry_time=0.,
                        debate_layout=Dict(position=[50.,50.],roll=0.),autosave_pending=False,debate_origin=None,
                        trial_retry_state=None,trial_checkpoint_pending=False,trial_failure_active=False,
                        unlimited_mistakes=False)
        for name, value in defaults.items():
            if not hasattr(self, name):setattr(self, name, value)
        if self.debate and not self.trial_paused and not self.choices and not self.ui.get('DebateUI'):
            self.ui['DebateUI']=True
            self.ui_motion.pop('DebateUI',None)
            self.ui['ControlPanel']=False
            self.ui_motion.pop('ControlPanel',None)
        if self.retry_state and (self.retry_state.get('script','').startswith('Common/CommonBad') or
                self.retry_state.get('health',1)<=0 and self.retry_state.get('trial')):
            self.retry_state=self.recover_trial_retry()
        for spawned in self.spawned.values():
            path=spawned.get('Path','')
            if not path.startswith('Map_') or spawned.get('_phase_history'):continue
            history=[]
            for command in DB.get('scripts',{}).get(self.script,{}).get('commands',[])[:self.pc]:
                a=command['a']
                if a.get('Path')!=path:continue
                if command['op']=='DestroySpawnedExtended':history=[]
                elif command['op']=='SpawnExtended':
                    try:history.append(int((a.get('Params') or ['0'])[0]))
                    except (ValueError,TypeError):pass
            if history:spawned['_phase_history']=history
        # Older composition parsing treated a subtract operation as a layer
        # name. Repair just those invalid keys, preserving the saved pose.
        for actor in self.actors.values():
            if 'world' in actor:
                actor['world']=[float(v) if v is not None else 0. for v in (list(actor['world'])+[0.,0.,0.])[:3]]
            layers=actor.get('layers',{})
            for path in list(layers):
                if '-' in path:
                    group,child=path.split('-',1)
                    layers[group+'/'+child if child else group]=False
                    del layers[path]
                elif path.endswith('/'):
                    del layers[path]
        for index,actor in enumerate(self.actors.values(),1):
            actor.setdefault('_creation_order',index)
        if not hasattr(self,'renderer_flags_version'):
            for actor in self.actors.values():
                recipe=DB.get('characters',{}).get(actor['id'].split('-')[0],{})
                groups={}
                for node in recipe.get('nodes',[]):
                    parent=node['path'].rsplit('/',1)[0]
                    if node.get('enabled') is False and parent.rsplit('/',1)[-1].startswith('Pale'):
                        groups.setdefault(parent,[]).append(node['path'])
                # An untouched dormant face in old saves has BOTH exclusive
                # pale overlays enabled. A scripted pale expression selects
                # one; preserve that intentional single-layer shadow.
                for paths in groups.values():
                    if len(paths)>1 and all(actor.get('layers',{}).get(p) for p in paths):
                        for p in paths:actor['layers'][p]=False
            self.renderer_flags_version=1
        if not hasattr(self,'stage_shake_cancel_version'):
            operations={}
            for command in DB.get('scripts',{}).get(self.script,{}).get('commands',[])[:self.pc]:
                if command['op'] in ('ModifyPerspectiveStageCamera','GosubToModifyPerspectiveStageCamera','ShakePerspectiveStageCamera'):
                    operations[str(command['a'].get('Index',0))]=command['op']
            for index,op in operations.items():
                if op!='ShakePerspectiveStageCamera':self.stage_screens.get(index,{}).pop('_shake',None)
            self.stage_shake_cancel_version=1
        if not hasattr(self,'background_order_version'):
            backgrounds={k:v for k,v in self.actors.items() if v['kind']=='background'}
            for index,actor in enumerate(backgrounds.values(),1):actor.setdefault('_background_order',index)
            sequence=len(backgrounds)
            # Recover the last displayed background in older saves. Only
            # match appearances actually retained by the saved actor.
            for script,pc in list(self.stack)+[(self.script,self.pc)]:
                for command in DB.get('scripts',{}).get(script,{}).get('commands',[])[:pc]:
                    a=command['a']
                    if command['op']!='ModifyBackgroundExtended':continue
                    aid=(a.get('Id') or 'MainBackground')+('-'+a['SubId'] if a.get('SubId') else '')
                    pair=a.get('AppearanceAndTransition')
                    if aid in backgrounds and isinstance(pair,list) and pair and pair[0]==backgrounds[aid].get('appearance'):
                        sequence+=1;backgrounds[aid]['_background_order']=sequence
            self.background_order_version=1
        if not hasattr(self,'court_fire_version'):
            # FireVfx is inactive in both original court prefabs. Old ports
            # enabled it everywhere; recover only an explicit story activation.
            self.court_fire=False
            for script,pc in [(self.script,self.pc)]+list(reversed(self.stack)):
                commands=DB.get('scripts',{}).get(script,{}).get('commands',[])
                fire=[c['a'].get('Enable',False) for c in commands[:pc] if c['op']=='ChangeCourtFireFxActivity']
                if fire:
                    self.court_fire=bool(fire[-1]);break
            self.court_fire_version=1
        if not hasattr(self,'camera_default_version'):
            self.camera_default_version=1
            self.recover_default_camera()
        return self

    def recover_default_camera(self):
        """Repair an old saved say immediately following an omitted zoom.

        Match the actual old subroutine output before replacing it. Never
        infer a camera through branches or rewrite an explicit zoom level.
        """
        commands=DB.get('scripts',{}).get(self.script,{}).get('commands',[])
        if not 2<=self.pc<=len(commands):return False
        say,command=commands[self.pc-1],commands[self.pc-2]
        if say.get('text_id')!=self.last_text_id or say['op'] not in ('PrintTextModified','PrintDebateText'):return False
        a=command['a']
        if command['op']!='GosubToModifyPerspectiveStageCamera' or 'ZoomLevel' in a:return False
        if any(isinstance(value,(dict,list)) for value in a.values()):return False
        index=str(a.get('Index',0));screen=self.stage_screens.get(index)
        if not screen or screen.get('_motion'):return False
        composition=a.get('Composition','Center');roll=a.get('RollDirection','NoRoll')
        program=DB['scripts'].get('System/System_Subroutine',{})
        def expected(level):
            label='ModifyCamera-{}-{}-Lvl{}'.format(composition,roll,level)
            if label not in program.get('labels',{}):return None
            probe=VM();probe.variables=Dict(self.variables)
            who=str(a.get('LookCharacterId',self.focus)).split('-')[0]
            probe.variables['cameraIdx']=int(index)
            probe.variables['targetCharIdx']=self.variables.get(who.lower()+'Idx',self.variables.get(who[:1].lower()+who[1:]+'Idx',0))
            probe.jump(['System/System_Subroutine',label])
            for _ in range(20):
                event=probe.next_event(now=0.)
                if event.get('op')=='ModifyPerspectiveStageCamera':return event['a']
                if event['type'] in ('title','stopped'):break
        old,new=expected(3),expected(1)
        if not old or not new:return False
        def close(left,right):
            if isinstance(right,list):return isinstance(left,(list,tuple)) and len(left)==len(right) and all(close(x,y) for x,y in zip(left,right))
            return isinstance(left,(int,float)) and abs(left-right)<.0001
        keys=('Height','Distance','Rotation')
        if not all(key in old and key in new and close(screen.get(key),old[key]) for key in keys):return False
        for key in keys:screen[key]=copy.deepcopy(new[key])
        self.variables['cameraYaw']=new['Rotation'][1]
        self.variables['cameraRoll']=new['Rotation'][2]
        return True

    def allows(self, name):
        return bool(self.input_enabled and self.inputs.get(name, name != 'Execution'))

    def resume_execution(self):
        if self.ui.get('ExecutionUI') and self.allows('Execution'):
            self.stopped=False
            self.execution_charge=1.
            return True
        return False

    def reset_services(self, services=None, soft=False):
        # ResetState lists are exclusions, matching Naninovel @goto semantics.
        # '-' requests a jump without resetting any service.
        exclusions=set(services or [])
        if '-' in exclusions:return False
        if 'ICharacterManager' not in exclusions:
            self.actors=Dict((k,v) for k,v in self.actors.items() if v['kind']!='character')
        if 'IBackgroundManager' not in exclusions:
            self.actors=Dict((k,v) for k,v in self.actors.items() if v['kind']!='background')
        if 'ISpawnManager' not in exclusions:self.spawned.clear();self.mattes.clear()
        if 'ICameraManager' not in exclusions:
            self.camera=Dict(offset=[0,0,0],zoom=0.,roll=0.);self.stage_screens.clear()
            self.stage=None;self.focus='';self.second_focus=''
        if 'IAudioManager' not in exclusions:self.audio_state.clear()
        if 'ICustomVariableManager' not in exclusions and not soft:
            globals_={k:v for k,v in self.variables.items() if k.startswith('g_')}
            self.variables=Dict(DB.get('defaults',{}));self.variables.update(globals_)
        if 'ITextPrinterManager' not in exclusions:
            self.printer='Default';self.printer_visible=True;self.printer_states.clear()
            self.debate_layout=Dict(position=[50.,50.],roll=0.)
        self.animation_state.clear();self.choices[:]=[]
        self.stack[:]=[];self.blocks[:]=[]
        self.choice_origin=None;self.debate_origin=None
        self.reset_serial+=1
        return True

    def fail(self, message):
        raise PortError('{}:{}: {}'.format(self.script, self.pc, message))

    def expression(self, source):
        if not isinstance(source, str):
            return source
        source = source.strip()
        if not source:
            return ''
        # Native guards use '=' as equality, including compound &&/|| guards.
        # Normalize operators outside string literals; quoted IDs/text must
        # retain words such as "true" and punctuation such as '!' or '='.
        parts = re.split(r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')''', source)
        for i in range(0, len(parts), 2):
            part = parts[i].replace('&&', ' and ').replace('||', ' or ')
            part = re.sub(r'!(?!=)', ' not ', part)
            part = re.sub(r'(?<![=!<>])=(?!=)', '==', part)
            part = re.sub(r'\btrue\b', 'True', part, flags=re.I)
            parts[i] = re.sub(r'\bfalse\b', 'False', part, flags=re.I)
        source = ''.join(parts)
        # Naninovel ternaries used in stage initialization do not nest.
        m = re.fullmatch(r'(.+?)\?(.+?):(.+)', source)
        if m:
            return self.expression(m[2] if self.expression(m[1]) else m[3])
        functions = {'max': max, 'min': min, 'abs': abs, 'round': round, 'floor': math.floor,
                     'ceil': math.ceil, 'sin': math.sin, 'cos': math.cos, 'sqrt': math.sqrt,
                     'pow': pow, 'int': int, 'str': str, 'float': float,
                     'getCharPositionX': lambda n: math.sin(float(n)/float(self.variables.get('courtStandCount', 13))*math.tau)*16,
                     'getCharPositionZ': lambda n: math.cos(float(n)/float(self.variables.get('courtStandCount', 13))*math.tau)*16,
                     'getCharRotationY': lambda n: float(n)/float(self.variables.get('courtStandCount', 13))*360,
                     'hasPlayed': lambda n: bool(self.read.get(str(n))),
                     'isUnlocked': lambda n: bool(self.unlocked.get(str(n)))}
        functions.update((k.capitalize(),v) for k,v in list(functions.items()))
        binary = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
                  ast.Div: operator.truediv, ast.Mod: operator.mod, ast.Pow: operator.pow,
                  ast.BitOr: operator.or_, ast.BitAnd: operator.and_, ast.LShift: operator.lshift, ast.RShift: operator.rshift}
        compare = {ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Lt: operator.lt,
                   ast.LtE: operator.le, ast.Gt: operator.gt, ast.GtE: operator.ge}
        def visit(n):
            if isinstance(n, ast.Constant): return n.value
            if isinstance(n, ast.Name): return self.variables.get(n.id, 0)
            if isinstance(n, ast.BinOp) and type(n.op) in binary: return binary[type(n.op)](visit(n.left), visit(n.right))
            if isinstance(n, ast.UnaryOp):
                v = visit(n.operand)
                if isinstance(n.op, ast.Not): return not v
                if isinstance(n.op, ast.USub): return -v
                if isinstance(n.op, ast.UAdd): return +v
                if isinstance(n.op, ast.Invert): return ~int(v)
            if isinstance(n, ast.BoolOp):
                if isinstance(n.op, ast.And): return all(visit(v) for v in n.values)
                return any(visit(v) for v in n.values)
            if isinstance(n, ast.Compare):
                values = [visit(n.left)] + [visit(v) for v in n.comparators]
                return all(compare[type(op)](values[i], values[i+1]) for i, op in enumerate(n.ops))
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in functions:
                return functions[n.func.id](*[visit(x) for x in n.args])
            if isinstance(n, (ast.List, ast.Tuple)): return [visit(x) for x in n.elts]
            self.fail('Unsupported expression: '+source)
        try:
            return visit(ast.parse(source.strip(), mode='eval').body)
        except PortError:
            raise
        except Exception as exc:
            self.fail('Expression {!r}: {}'.format(source, exc))

    def expand(self, value):
        if isinstance(value, dict) and '$raw' in value:
            parts = value['$raw']
            if len(parts) == 1 and parts[0].get('expression'):
                return self.expression(parts[0]['expression'])
            text = ''.join(str(self.expression(p['expression'])) if p.get('expression') else p.get('text', '') for p in parts)
            if value.get('shape')=='pair':
                first,sep,last=text.partition('.')
                return [first or None,last or None]
            if isinstance(value.get('fallback'), list):
                return [x.split('.',1) if re.match(r'^[A-Za-z_]\w*\.',x) else self.expression(x) if x.strip() else None for x in text.split(',')]
            return text
        if isinstance(value, list): return [self.expand(x) for x in value]
        if isinstance(value, dict): return {k:self.expand(v) for k,v in value.items()}
        return value

    def assignment(self, source):
        # Several assignments may be separated by semicolons in a native command.
        for statement in str(source).split(';'):
            statement = statement.strip()
            if not statement: continue
            m = re.fullmatch(r'(\w+)\s*([+\-*/|&]?=)\s*(.*)', statement, re.S)
            if not m: self.fail('Unsupported assignment: '+statement)
            name, op, rhs = m.groups(); value = self.expression(rhs)
            old = self.variables.get(name, 0)
            if op != '=': value = {'+=':operator.add,'-=':operator.sub,'*=':operator.mul,'/=':operator.truediv,'|=':operator.or_,'&=':operator.and_}[op](old,value)
            self.variables[name] = value

    def target(self, path):
        if isinstance(path, (tuple, list)):
            script, label = path[0] or self.script, path[1] or ''
        else:
            text = str(path or '')
            script, label = text.split('.',1) if '.' in text else (text or self.script, '')
            if text.startswith('.'):
                script, label = self.script, text[1:]
        if script not in DB['scripts']: self.fail('Missing script '+str(script))
        labels = DB['scripts'][script]['labels']
        if label and label not in labels: self.fail('Missing label '+str(label)+' in '+script)
        return script, labels.get(label, 0)

    def jump(self, path, call=False):
        destination = self.target(path)
        if call: self.stack.append((self.script, self.pc))
        else: self.blocks[:] = []
        self.script, self.pc = destination
        self.stopped = False

    def interrupt(self, label):
        self.jump([self.script, label], call=True)

    def interrupt_debate(self,label):
        if self.debate_origin:
            origin=self.debate_origin
            self.script,self.pc=origin['script'],origin['pc']
            self.stack=List(origin['stack']);self.blocks=List(origin['blocks'])
        else:
            self.debate_origin=Dict(script=self.script,pc=self.pc,stack=List(self.stack),blocks=List(self.blocks),
                ui=copy.deepcopy(self.ui),ui_motion=copy.deepcopy(self.ui_motion))
        self.interrupt(label)

    def resume_debate(self):
        """Leave a cancelled word's trailing wait at its original continuation."""
        if not self.debate_origin or self.trial_paused or self.choices:return False
        origin=self.debate_origin
        self.script,self.pc=origin['script'],origin['pc']
        self.stack=List(origin['stack']);self.blocks=List(origin['blocks'])
        self.debate_origin=None;self.choice_origin=None
        self.pending_event=None;self.stopped=False
        return True

    def snapshot(self):
        # Checkpoints must never recursively contain older checkpoints.
        state=copy.deepcopy({k:v for k,v in self.__dict__.items()
            if k not in ('retry_state','trial_retry_state','choice_origin','pending_event','read','unlocked')})
        # These monotonic tables survive retries. Copying the whole play
        # history at every debate/choice made later chapters progressively
        # slower and stored the same table in three places in each save.
        state.update(read={},unlocked={})
        return state

    def recover_trial_retry(self):
        """Migrate old saves whose checkpoint was replaced by an execution choice."""
        if self.trial_retry_state:return copy.deepcopy(self.trial_retry_state)
        recent={tid:i for i,tid in enumerate(self.read)}
        candidates=[(recent[c['text_id']],script) for script,p in DB.get('scripts',{}).items()
            if '_Trial' in script for c in p['commands']
            if c['op']=='PrintDebateText' and c.get('text_id') in recent]
        if not candidates:return None
        script=max(candidates)[1]
        fresh=VM(script,{k:v for k,v in self.variables.items() if k.startswith('g_')})
        fresh.variables['isDebugDirectJump']=True
        fresh.variables['commonBadEndId']=self.variables.get('commonBadEndId','01')
        timers=[c['a']['Time'] for s,p in DB['scripts'].items() if s.rsplit('_Trial',1)[0]==script.rsplit('_Trial',1)[0]
                and s<=script for c in p['commands'] if c['op']=='SetTrialTimer']
        if timers:fresh.timer=float(timers[-1])
        fresh.book=copy.deepcopy(self.book);fresh.book_read=copy.deepcopy(self.book_read)
        return fresh.snapshot()

    def prepare_trial_retry(self,timeout=False):
        invalid=(not self.retry_state or self.retry_state.get('script','').startswith(('Common/CommonBad','System/')) or
                 self.trial and not self.retry_state.get('trial'))
        if timeout or invalid:
            state=copy.deepcopy(self.trial_retry_state) or self.recover_trial_retry()
            if state:self.retry_state=Dict(state)
        self.trial_failure_active=True

    def choose(self, index, now=0.):
        if not isinstance(index, int) or not 0 <= index < len(self.choices):
            self.fail('Invalid choice index {!r}'.format(index))
        choice = self.choices[index]
        if choice['locked']:
            self.fail('Choice is locked')
        if self.script=='System/System_BadEnd' and index==0 and self.retry_state:
            self.retry_choice()
            return
        if self.script!='System/System_BadEnd' and not self.script.startswith('Common/CommonBad') and not self.trial_failure_active:
            # Keep the entire pre-branch state, including nested calls and
            # sprites. A script address alone cannot undo branch side effects.
            state=self.snapshot()
            state['pc']=self.pc-1
            if self.debate_origin:
                # Resume the utterance that owns the word. The failure movie
                # and its own choices must never become a trial checkpoint.
                origin=self.debate_origin
                state.update(script=origin['script'],pc=origin['pc']-1,
                             stack=List(origin['stack']),blocks=List(origin['blocks']),
                             choices=List(),debate_origin=None,trial_paused=False,timer_paused=False)
                state['health']=max(1,state['health'])
                # The choice handler hides the HUD with a fade. Its logical
                # flag alone is insufficient: a saved fade-to-zero still
                # hides the retry's skip icon and clock after rebasing.
                state['ui']=copy.deepcopy(origin.get('ui',state['ui']))
                state['ui_motion']=copy.deepcopy(origin.get('ui_motion',{}))
            state['retry_time']=now
            self.retry_state=Dict(state)
            self.retry_time=now
        self.choice_origin=Dict(script=self.script,pc=self.pc-1,choices=List(self.choices),
                                stack=List(self.stack),blocks=List(self.blocks))
        self.choices[:] = []
        self.blocks.append((choice['script'], choice['end'], self.script, self.pc))
        self.script, self.pc = choice['script'], choice['start']
        self.stopped = False

    def retry_choice(self):
        if not self.retry_state:return False
        state=copy.deepcopy(self.retry_state)
        if state.get('debate') and state.get('ui',{}).get('DebateUI'):
            motion=state.get('ui_motion',{}).get('DebateUI',{})
            if motion.get('target')==0:
                state['ui_motion'].pop('DebateUI',None)
        self.trial_retry_state=Dict(copy.deepcopy(state)) if state.get('debate') else None
        self.trial_failure_active=False;self.debate_origin=None
        # Read history and ending/gallery unlocks survive a retry, as on PC.
        read,unlocked=self.read,self.unlocked
        globals_={k:v for k,v in self.variables.items() if k.startswith('g_')}
        for key,value in state.items():
            if key not in ('read','unlocked'):setattr(self,key,value)
        self.read.update(read);self.unlocked.update(unlocked)
        self.variables.update(globals_)
        self.choice_origin=None
        self.stopped=False
        self.pending_event=Dict(type='retry')
        return True

    def cancel_load(self):
        origin=self.choice_origin
        if not origin or self.script!=origin['script']:
            return False
        self.script,self.pc=origin['script'],origin['pc']
        self.choices=List(origin['choices'])
        self.stack=List(origin['stack']);self.blocks=List(origin['blocks'])
        self.stopped=False
        return True

    def map_areas(self, arguments):
        return arguments.get('MapAreaNames', arguments.get('CategoryNames', []))

    def map_visited(self, arguments, index):
        name = arguments.get('FlagVariableName')
        return bool(name and int(self.variables.get(name, 0)) & (1 << index))

    def choose_map(self, arguments, index):
        areas = self.map_areas(arguments)
        if not isinstance(index, int) or not 0 <= index < len(areas):
            self.fail('Invalid map selection {!r}'.format(index))
        self.variables['chosenAreaId'] = areas[index]
        # The native script sets its own flags after branching. Setting them
        # here would mark a cancelled/failed selection as completed.
        return areas[index]

    def actor(self, actorid, kind='character'):
        if actorid not in self.actors:
            order=1+max((a.get('_creation_order',0) for a in self.actors.values()),default=0)
            self.actors[actorid] = Dict(id=actorid, kind=kind, appearance='', x=50., y=50., z=0., scale=[1.,1.], rotation=[0.,0.,0.], tint='#ffffff', visible=False, layers=Dict(),_creation_order=order)
        return self.actors[actorid]

    def appearance(self, actor, appearance):
        key=actor['id'].split('-')[0]
        recipe=DB['characters'].get('JailerA' if key=='Jailer' else key)
        if not recipe or 'map' not in recipe:
            if appearance:actor['appearance']=str(appearance)
            return
        if not actor['layers']:
            actor['layers']=Dict((n['path'],n['active'] and n.get('enabled',True)) for n in recipe['nodes'])
            initial=recipe['default']
        else:initial=''
        def apply(spec,depth=0):
            if depth>25:self.fail('Cyclic composition alias '+str(spec))
            for token in str(spec or '').split(','):
                token=token.strip()
                if token in recipe['map']:apply(recipe['map'][token],depth+1);continue
                if '>' in token:
                    group,child=token.split('>',1)
                    for p in actor['layers']:
                        if p.startswith(group+'/') and '/' not in p[len(group)+1:]:actor['layers'][p]=False
                    actor['layers'][group]=True;actor['layers'][group+'/'+child]=True
                elif '+' in token:
                    group,child=token.split('+',1);actor['layers'][group]=True
                    if child:actor['layers'][group+'/'+child]=True
                elif '-' in token:
                    group,child=token.split('-',1)
                    actor['layers'][group+'/'+child if child else group]=False
                elif token:actor['layers'][token]=True
        apply(initial);apply(appearance)
        if appearance:actor['appearance']=str(appearance)

    def modify_actor(self, op, a):
        background=op=='ModifyBackgroundExtended'
        pair=a.get('AppearanceAndTransition' if background else 'IdAndAppearance',[None,None])
        if not isinstance(pair,list):pair=[str(pair),None]
        if background:
            base=a.get('Id') or 'MainBackground';appearance=pair[0]
        else:base=pair[0] or 'Ema';appearance=pair[1]
        actorid=base+('-'+a['SubId'] if a.get('SubId') else '')
        actor=self.actor(actorid,'background' if background else 'character')
        old=dict(actor,layers=dict(actor['layers']))
        actor['visible']=a.get('Visible',True)
        if background:
            if appearance:actor['appearance']=appearance
            if appearance:
                actor['_background_order']=1+max((v.get('_background_order',0) for v in self.actors.values()),default=0)
            if appearance and base.lower()=='stills':self.unlocked['stills/'+str(appearance)]=True
        else:self.appearance(actor,appearance)
        pos=a.get('ScenePosition',[])
        if pos:
            if len(pos)>0 and pos[0] is not None:actor['x']=float(pos[0])
            if len(pos)>1 and pos[1] is not None:actor['y']=float(pos[1])
            if len(pos)>2 and pos[2] is not None:actor['z']=float(pos[2])
        scale=a.get('Scale')
        if scale is not None:
            if not isinstance(scale,list):scale=[scale]
            if scale:
                x=actor['scale'][0] if scale[0] is None else float(scale[0])
                actor['scale']=[x,float(scale[1]) if len(scale)>1 and scale[1] is not None else x]
        if 'TintColor' in a:actor['tint']=a['TintColor']
        if a.get('Rotation'):
            previous=actor['rotation'];actor['rotation']=[float(v) if v is not None else previous[i] for i,v in enumerate(a['Rotation'])]+previous[len(a['Rotation']):]
        if a.get('Position'):
            position=list(actor.get('world',[0.,0.,0.]))
            for i,value in enumerate(a['Position'][:3]):
                if value is not None:position[i]=float(value)
            actor['world']=position
        duration=float(a.get('Duration',.3) or 0)
        if self.script=='System/System_BadEnd':duration=min(.4,duration)
        # Lazy controls interruption of an existing tween, not script waiting.
        # Native WaitOrForget uses WaitByDefault (false) when Wait is omitted.
        return {'type':'actor','id':actorid,'old':old,'a':a,'duration':duration,'wait':bool(a.get('Wait',False))}

    def printer_layout(self):
        # Simple scales the decorative Screen rectangle, not MessageLabel.
        # Match the reference glyph origin after SourceHan's top bearing;
        # keep the same right edge and room below three spoken lines.
        return (576,1164,1504,276,1.0)

    def next_event(self, now=0.):
        if self.pending_event:
            event=self.pending_event;self.pending_event=None
            return event
        for _ in range(12000):
            if self.stopped:return {'type':'stopped'}
            prog=DB['scripts'][self.script];commands=prog['commands']
            if self.blocks and self.script==self.blocks[-1][0] and self.pc>=self.blocks[-1][1]:
                _,_,self.script,self.pc=self.blocks.pop();continue
            if self.pc>=len(commands):
                if self.stack:self.script,self.pc=self.stack.pop();continue
                return {'type':'title'}
            ci=self.pc;c=commands[ci];self.pc+=1;op=c['op'];a=self.expand(c['a'])
            if a.get('ConditionalExpression') and not self.expression(a['ConditionalExpression']):continue
            if op in ['BeginIf','BeginIfCurrentLanguage']:
                ok=self.expression(a.get('Expression','false')) if op=='BeginIf' else str(a.get('LanguageName','')).lower()==DB.get('_language','zh-Hans').lower()
                if a.get('Unless'):ok=not ok
                if not ok:
                    self.pc=c['end']
                    if self.pc<len(commands) and commands[self.pc]['op']=='Else':self.pc+=1
            elif op=='Else':self.pc=c['end']
            elif op=='SetCustomVariable':self.assignment(a.get('Expression',''))
            elif op=='SetCustomVariableAsFlag':
                name=a['VariableName'];self.variables[name]=int(self.variables.get(name,0))|(1<<int(a['Number']))
            elif op in ['GotoModified','Gosub','GosubResetWitchBook']:
                if op=='GosubResetWitchBook':
                    if 'IsDebugDirectJump' in a and not a['IsDebugDirectJump']:continue
                    match=re.search(r'Act(\d+)_Chapter(\d+)',self.script)
                    if match:
                        act,chapter=map(int,match.groups());part='Trial' if '_Trial' in self.script else 'Adv'
                        version=int(a.get('Version',0) or 0)
                        label='Reset{}-{}-{}{}'.format(act,chapter,part,version if version else '')
                        labels=DB['scripts']['System/System_ResetWitchBook']['labels']
                        if label not in labels:label+='1'
                        if label in labels:self.jump(['System/System_ResetWitchBook',label],call=True)
                    continue
                reset=op=='GotoModified' and ('ResetState' in a or a.get('SoftReset'))
                services=a.get('ResetState')
                if reset:self.reset_services(services,soft=bool(a.get('SoftReset')))
                self.jump(a.get('Path'),call=op!='GotoModified')
                if reset and services!=['-']:return {'type':'reset','exclusions':services or [],'soft':bool(a.get('SoftReset'))}
            elif op=='Return':
                if self.stack:self.script,self.pc=self.stack.pop()
                else:return {'type':'title'}
            elif op=='CancelGosub':
                if self.stack:self.stack.pop()
            elif op=='AddChoice':
                self.choices.append(Dict(text=plain(localized_text(self.script,c.get('text_id',''),a.get('ChoiceSummary',''))),script=self.script,start=ci+1,end=c['end'],locked=bool(a.get('Lock')),button=a.get('ButtonPath',''),handler=a.get('HandlerId','')))
                self.pc=c['end']
            elif op in ['StopForChoice','Stop']:
                # PC StopForChoice.Execute (RVA 0x318730): Clear=true
                # clears the debug choice history and returns immediately;
                # it never calls Stop.Execute. Trial10-20 uses this with no
                # choices between debate passes and otherwise soft-locks.
                if op=='StopForChoice' and a.get('Clear'):
                    continue
                if self.choices:return {'type':'choice'}
                self.stopped=True;return {'type':'stopped'}
            elif op in ['ClearChoiceHandler']:self.choices[:]=[]
            elif op in ['PrintTextModified','PrintDebateText']:
                self.debate_origin=None
                text=localized_text(self.script,c.get('text_id',''),a.get('Text',''));author=a.get('AuthorId','')
                if not author and op=='PrintDebateText':author=self.focus
                tid=c.get('text_id','');self.last_text_id=tid;was_read=bool(self.read.get(tid))
                if not was_read:self.read[tid]=True
                self.last_voice=audio_path(a.get('VoicePath') or tid)
                self.voice_author=author
                self.printer_visible=True
                if op=='PrintDebateText':
                    if 'ScenePosition' in a:
                        position=list(self.debate_layout['position'])
                        for i,value in enumerate(a['ScenePosition'][:2]):
                            if value is not None:position[i]=value
                        self.debate_layout['position']=position
                    if 'Roll' in a:self.debate_layout['roll']=a['Roll']
                    if self.trial_checkpoint_pending:
                        self.trial_checkpoint_pending=False
                        state=self.snapshot();state['pc']=self.pc-1;state['retry_time']=now
                        self.trial_retry_state=Dict(state)
                hold=bool(op=='PrintDebateText' and self.pc<len(commands) and commands[self.pc]['op']=='Stop')
                return {'type':'say','text':plain(text),'author':author,'voice':self.last_voice,'text_id':tid,'seen':was_read,'debate':op=='PrintDebateText','hold':hold,'position':list(self.debate_layout['position']) if op=='PrintDebateText' else None,'roll':self.debate_layout['roll'] if op=='PrintDebateText' else 0,'wait':a.get('WaitForInput',op!='PrintDebateText'),'reveal_speed':float(a.get('RevealSpeed',1.) or 1.)}
            elif op in ['ModifyCharacterExtended','ModifyBackgroundExtended']:return self.modify_actor(op,a)
            elif op in ['HideAllCharacters','HideAllActors','HideActors','ShowActors']:
                ids=a.get('ActorIds',[])
                previous={}
                for actorid,actor in self.actors.items():
                    if op=='HideAllCharacters' and actor['kind']!='character':continue
                    if ids and actorid not in ids and '*' not in ids:continue
                    previous[actorid]=dict(actor,layers=dict(actor['layers']))
                    actor['visible']=op=='ShowActors'
                return {'type':'scene','duration':float(a.get('Duration',.3) or 0),
                        'old':previous,'a':a,'wait':bool(a.get('Wait',False))}
            elif op in ['PlayBgm','StopBgm','PlaySfxModified','StopSfx','PlayVoice','StopVoice']:
                key=a.get('BgmPath',a.get('SfxPath',a.get('VoicePath','')))
                return {'type':'audio','op':op,'name':key,'path':audio_path(key),'a':a}
            elif op=='Wait':
                mode=str(a.get('WaitMode','0')).strip()
                if mode in ['i','input']:return {'type':'pause','duration':None}
                try:duration=float(mode.lstrip('i'))
                except ValueError:duration=float(self.expression(mode)) if mode else 0
                if self.script=='System/System_BadEnd':duration=min(duration,.6 if c['line']==13 else .2)
                return {'type':'pause','duration':max(0,duration),'hard':True}
            elif op=='WaitForInput':return {'type':'pause','duration':None}
            elif op in ['WaitForNextFrame','BlockInteraction']:return {'type':'pause','duration':float(a.get('Duration',1/60.)),'hard':True}
            elif op=='PlayMovie':
                name=a['MovieName'];suffix={'zh-Hant':'@ZhHant','zh-Hans':'@ZhHans'}.get(DB.get('_language'),'')
                path=DB['movies'].get(name+suffix,DB['movies'].get(name+'@ZhHans',DB['movies'].get(name)))
                self.unlocked['movies/'+name]=True
                return {'type':'movie','name':name,'path':path}
            elif op in ['ShowUI','HideUI']:
                for name in a.get('UINames',[]):
                    self.ui[name]=op=='ShowUI'
                    self.ui_toggle[name]=bool(a.get('AllowToggle',True))
                    if name=='ExecutionUI' and op=='ShowUI':self.execution_charge=0.
                return {'type':'ui','op':op,'a':a}
            elif op=='ShowToastUI':
                return {'type':'toast','text':localized_text(self.script,c.get('text_id',''),a.get('Text',''))}
            elif op=='UpdateWitchBook':self.book[a['Category']+'/'+a['Id']]=int(a.get('Version',1))
            elif op=='ClearWitchBook':self.book.clear();self.book_read.clear()
            elif op=='ChoiceMapArea':return {'type':'map','a':a}
            elif op=='ChoiceEvidence':return {'type':'evidence','a':a}
            elif op=='ProcessBadEnd':
                self.unlocked['bad/'+str(a.get('Number',0))]=True
                self.jump(['System/System_BadEnd',None])
            elif op=='SetBadId':self.variables['commonBadEndId']=str(a.get('CommonBadEndId',1)).zfill(2)
            elif op=='RecordCorrectChoice':self.unlocked[self.script+'/choice/'+str(a.get('Number'))]=True
            elif op=='AutoSave':return {'type':'autosave'}
            elif op=='ClearBacklog':return {'type':'clear_history'}
            elif op in ['ReturnToTitle','Quit']:return {'type':'title' if op=='ReturnToTitle' else 'quit','a':a}
            elif op=='ShowLoadUi':return {'type':'load'}
            elif op=='ShowWitchBookUi':return {'type':'book'}
            elif op in ['HidePrinter','ShowPrinter','ModifyTextPrinter','ResetText']:
                if op=='HidePrinter':self.printer_visible=False
                if op=='ShowPrinter':self.printer_visible=True
                if op=='ModifyTextPrinter':
                    pair=a.get('IdAndAppearance') or ['Normal','Default']
                    self.printer_states[pair[0]]=Dict(appearance=pair[1] or 'Default',visible=True)
                    if a.get('MakeDefault',True):self.printer_id=pair[0];self.printer=pair[1] or 'Default'
                    if a.get('HideOther'):
                        for key,state in self.printer_states.items():state['visible']=key==pair[0]
                return {'type':'printer','op':op,'a':a}
            elif op=='ChangeTrialMode':self.trial=bool(a.get('Enable'))
            elif op=='ChangeDebateMode':
                enabled=bool(a.get('Enable'))
                if enabled and not self.debate:
                    self.trial_checkpoint_pending=True
                    # A wrong evidence answer can Goto the debate opening
                    # without loading a retry snapshot. EndDebate hid this
                    # HUD; restore it for the new pass, including its fade.
                    self.ui['DebateUI']=True
                    self.ui_motion.pop('DebateUI',None)
                    self.ui['ControlPanel']=False
                    self.ui_motion.pop('ControlPanel',None)
                self.debate=enabled
            elif op=='ChangeActorPivot':
                for aid in a.get('ActorIds',[]):
                    if aid in self.actors:self.actors[aid]['pivot']=a['PivotPoint']
                return {'type':'scene','duration':0}
            elif op=='SetTrialTimer':self.timer=float(a['Time'])
            elif op=='ChangeTrialPauseMode':
                self.trial_paused=bool(a.get('Enable'))
                if a.get('ProcessTimer',True):self.timer_paused=self.trial_paused
            elif op=='Damage':
                protected=self.unlimited_mistakes and self.trial
                if not protected:self.health-=int(a.get('Amount',1))
                if self.health<=0 and not protected:
                    self.prepare_trial_retry()
                    self.timer_paused=True
                    self.stack[:]=[];self.blocks[:]=[]
                    self.jump(['Common/CommonBad'+str(self.variables.get('commonBadEndId','01')).zfill(2),None])
                return {'type':'damage'}
            elif op=='GosubToObjectionCutIn':return {'type':'objection','a':a}
            elif op in ['GosubToModifyPerspectiveStageCamera','GosubToSplitPerspectiveStageScreens']:
                key='second_focus' if a.get('Index',0)==1 else 'focus';setattr(self,key,a.get('LookCharacterId',self.focus))
                self.variables['cameraIdx']=int(a.get('Index',0))
                who=str(a.get('LookCharacterId',self.focus)).split('-')[0]
                self.variables['targetCharIdx']=self.variables.get(who.lower()+'Idx',self.variables.get(who[:1].lower()+who[1:]+'Idx',0))
                composition=a.get('Composition','Center');roll=a.get('RollDirection','NoRoll')
                # Native Execute defaults omitted zoomLvl to 1 (PC RVA
                # 0x31EAA8), not 3. The wrong default moves the camera two
                # units closer and enlarges both actors and the court.
                label=('SplitScreen-'+composition+'-'+roll) if op=='GosubToSplitPerspectiveStageScreens' else 'ModifyCamera-{}-{}-Lvl{}'.format(composition,roll,a.get('ZoomLevel',1))
                labels=DB['scripts']['System/System_Subroutine']['labels']
                if label in labels:self.jump(['System/System_Subroutine',label],call=True)
                return {'type':'perspective','a':a}
            elif op=='HidePerspectiveStageScreen':
                if a.get('Index')==1:self.second_focus=''
                index=str(a.get('Index',0));self.stage_screens.setdefault(index,Dict())['visible']=False
                if a.get('Reset'):
                    self.stage_screens[index]=Dict(visible=False)
                return {'type':'stage','op':op,'a':a}
            elif op in ['ModifyCamera','ModifyPerspectiveStageCamera','SplitPerspectiveStageScreen']:
                if op=='ModifyCamera':
                    old=Dict(self.camera)
                    for key,param in [('offset','Offset'),('zoom','Zoom'),('roll','Roll')]:
                        if param in a:self.camera[key]=camera_offset(a[param]) if key=='offset' else a[param]
                    return {'type':'camera','a':a,'op':op,'old':old}
                else:
                    screen=self.stage_screens.setdefault(str(a.get('Index',0)),Dict(visible=True))
                    old=Dict(screen)
                    screen.pop('_motion',None)
                    # Native camera modification cancels its shared camera
                    # operation token, including an outstanding long shake.
                    if op=='ModifyPerspectiveStageCamera':screen.pop('_shake',None)
                    for param,value in a.items():
                        if param=='Rotation':
                            rotation=list(screen.get('Rotation',[0.,0.,0.]))
                            for i,v in enumerate(value):
                                if v is not None:rotation[i]=v
                            screen[param]=rotation
                        else:screen[param]=value
                    return {'type':'camera','a':a,'op':op,'old':old}
                return {'type':'camera','a':a,'op':op}
            elif op in ['EmoteJump','EmoteJumpDouble','EmoteNod','EmoteShake','EmoteFall','SpawnShake','ShakePerspectiveStageCamera']:
                return {'type':'emote','op':op,'a':a}
            elif op=='AnimateActorExtended':return {'type':'animate','a':a}
            elif op=='SpawnBlur':return {'type':'blur','a':a}
            elif op=='SpawnExtended':
                key=a.get('Path','')+('#'+a['SubId'] if a.get('SubId') else '')
                previous=self.spawned.get(key)
                if previous:
                    history=list(previous.get('_phase_history',[]))
                    if not history:
                        try:history=[int((previous.get('Params') or ['0'])[0])]
                        except (ValueError,TypeError):history=[]
                    try:a['_phase_history']=history+[int((a.get('Params') or ['0'])[0])]
                    except (ValueError,TypeError):pass
                self.spawned[key]=a
                return {'type':'spawn','a':a}
            elif op=='DestroySpawnedExtended':
                previous=self.spawned.pop(a.get('Path','')+('#'+a['SubId'] if a.get('SubId') else ''),None)
                if previous:a['_previous_spawn']=previous
                return {'type':'despawn','a':a}
            elif op in ['ShowCreditsUi','HideCreditsUi']:
                if op=='HideCreditsUi':self.credits.clear()
                return {'type':'credits','a':a,'show':op=='ShowCreditsUi'}
            elif op in ['ShowMattes','HideMattes']:return {'type':'mattes','a':a,'show':op=='ShowMattes'}
            elif op=='ProcessInput':
                self.input_enabled=bool(a.get('InputEnabled',True))
                for name,enabled in a.get('SetEnabled',[]):
                    self.inputs[name]=str(enabled).lower() in ('true','1') if isinstance(enabled,str) else bool(enabled)
                return {'type':'input','op':op,'a':a}
            elif op=='Skip':
                self.script_skip=bool(a.get('Enable'))
                return {'type':'input','op':op,'a':a}
            elif op=='ChangeActorMaskability':
                for aid in a.get('ActorIds',[]):self.actor(aid)['maskable']=bool(a.get('Enable',True))
                return {'type':'maskability','a':a}
            elif op=='ChangeCourtFireFxActivity':
                self.court_fire=bool(a.get('Enable'))
                return {'type':'stage','op':op,'a':a}
            elif op in ['LoadPerspectiveStage','UnloadPerspectiveStage','ShowPerspectiveStageScreen']:
                if op=='LoadPerspectiveStage':self.stage=a.get('Id');self.court_fire=False
                if op=='UnloadPerspectiveStage':self.stage=None;self.stage_screens.clear()
                if op=='ShowPerspectiveStageScreen':self.stage_screens.setdefault(str(a.get('Index',0)),Dict())['visible']=True
                return {'type':'stage','op':op,'a':a}
            elif op in ['UpdateAudioPlayerUi','ShowLoadingUiForDebug']:
                return {'type':'utility','op':op,'a':a}
            else:self.fail('Unhandled command '+op)
        self.fail('Program did not reach an interaction in 12000 commands')
