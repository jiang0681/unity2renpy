"""Serializable SoftPal audio commands; Ren'Py owns the actual playback device."""
METADATA = {}


def state(vm):
    if not hasattr(vm, 'audio_state'):
        vm.audio_state = dict(channels={}, loads={}, info={}, volumes={}, mutes={},
                              auto_volume=100, auto_enabled=True, pan_enabled=True,
                              active_music=0, serial=0)
    return vm.audio_state


def channel(vm, name):
    return state(vm)['channels'].setdefault(name, dict(file='', fileid=-1,
        volume=1.0, pan=0.0, loop=False, paused=False, playing=False,
        position=0.0, started_ms=vm.clock_ms, rate=44100))


def stop(vm, names, milliseconds=0):
    for name in names:
        channel(vm, name)['playing'] = False
    return dict(type='audio_stop', channels=names, fadeout=max(0,milliseconds)/1000.0)


def play(vm, name, file, flags=0, fade=0, group=0, volume=100, rate=0, loop_data=None):
    s=state(vm);record=channel(vm,name)
    info=s['info'].get((name.split('_')[0],vm.filename(file)), {})
    record.update(file=vm.filename(file),fileid=file,loop=bool(flags&1),
        volume=max(0,min(100,volume))/100.0*info.get('volume',100)/100.0,
        enabled=info.get('enabled',True), group=group, playing=True,paused=False,
        position=0.0,started_ms=vm.clock(),rate=rate or 44100)
    record['serial']=s['serial']=s['serial']+1
    record['loop_data']=list(loop_data or [])
    return dict(type='audio_play',channel=name,file=record['file'],loop=record['loop'],
        fadein=max(0,fade)/1000.0 if flags&4 else 0,volume=record['volume'],
        rate=record['rate'],loop_data=record['loop_data'])


def native(vm,group,op,a,host=None):
    s=state(vm);ret=0;event=None
    def control(key,value,mute=False):
        field='mutes' if mute else 'volumes'
        s[field][key]=bool(value) if mute else max(0,min(100,value))
        return dict(type='audio_control')
    def query(key,mute=False):
        return s['mutes' if mute else 'volumes'].get(key,False if mute else 100)
    if group==4:
        if op==0:
            slot=a[0]
            if slot<0:slot=1-s['active_music'] if channel(vm,'music')['playing'] else 0
            slot=max(0,min(1,slot));s['active_music']=slot
            vm.music=vm.filename(a[1]);vm.music_fileid=a[1]
            name='music' if slot==0 else 'bgm_1'
            event=play(vm,name,a[1],a[2],a[3],loop_data=a[4:7]);ret=slot
        elif op==1:
            names=['music','bgm_1'] if a[0]<0 else ['music' if a[0]==0 else 'bgm_1']
            event=stop(vm,names,a[1] if len(a)>1 else 0)
            if a[0]<0 or a[0]==s['active_music']:vm.music=None
        elif op in (2,0xb):event=control('music' if op==2 else 'master',a[0])
        elif op in (3,0xc):ret=query('music' if op==3 else 'master')
        elif op==4:ret=s['auto_volume']
        elif op==6:
            s['auto_enabled']=bool(a[0]);s['auto_volume']=a[1];event=dict(type='audio_control')
        elif op in (0xd,0xe):event=control('master' if op==0xd else 'music',a[0],True)
        elif op==0xf:s['auto_enabled']=not bool(a[0]);event=dict(type='audio_control')
        elif op==7:
            names=['music','bgm_1'] if a[0]<0 else ['music' if a[0]==0 else 'bgm_1']
            for name in names:channel(vm,name)['paused']=bool(a[1])
            event=dict(type='audio_control')
        elif op==8:
            record=channel(vm,'music' if not a or a[0]<=0 else 'bgm_1')
            ret=record['fileid'] if record['playing'] else -1
        elif op==9:
            slot=max(0,min(1,a[0]));s['loads'][slot]=list(a[1:]);ret=slot
        elif op==0xa:
            slot=a[0];loaded=s['loads'].get(slot)
            if loaded:
                event=play(vm,'music' if slot==0 else 'bgm_1',loaded[0],a[1],a[2] if len(a)>2 else 0,
                           loop_data=loaded[1:]);ret=slot
        elif op==0x10:
            record=channel(vm,'music' if a[0]<=0 else 'bgm_1')
            ret=(2 if record['paused'] else 1) if record['playing'] else 0
        elif op==0x11:
            name='music' if a[0]<=0 else 'bgm_1';record=channel(vm,name)
            position=host.audio_position(name) if host is not None else record['position']
            meta=METADATA.get('bgm/'+record['file'],dict(rate=44100,channels=2))
            ret=int(position*(1000 if len(a)>1 and a[1] else meta['rate']*meta['channels']*2))
        elif op==0x12:ret=s['active_music']
        else:vm.unknown[(group<<16)|op]+=1
    elif group==5:
        if op==0:
            vm.sound_loads[a[1]]=a[0];ret=a[1]
        elif op==1:
            file=vm.sound_loads.get(a[0])
            if file is not None:event=play(vm,'se_%d'%(a[0]%32),file,a[1],a[2]);ret=a[0]
        elif op in (2,0x11):
            if a[0]<0:
                slot=s.get('next_se_slot',0)%32;s['next_se_slot']=(slot+1)%32
            else:slot=a[0]
            vm.sound_loads[slot]=a[1];ret=slot
            event=play(vm,'se_%d'%(slot%32),a[1],a[2],a[3],a[4] if len(a)>4 else 0,
                a[5] if op==0x11 else 100,a[6] if op==0x11 else 0)
        elif op in (3,6):
            names=['se_%d'%n for n in range(32)] if a[0]<0 else ['se_%d'%(a[0]%32)]
            if op==6:
                if a[0]<0:vm.sound_loads.clear()
                else:vm.sound_loads.pop(a[0],None)
            event=stop(vm,names,a[1] if op==3 and len(a)>1 else 0)
        elif op==4:event=control('se_group_%d'%a[1],a[0])
        elif op==5:ret=query('se_group_%d'%a[0])
        elif op==0xe:event=control('se_group_%d'%a[1],a[0],True)
        elif op==8:
            prefix,file,volume,enabled=a
            if file>=0:s['info']['se',vm.filename(file)]=dict(volume=volume,enabled=bool(enabled))
            elif prefix<0:s['info']={k:v for k,v in s['info'].items() if k[0]!='se'}
        elif op in (9,0xc):
            info=s['info'].get(('se',vm.filename(a[0])),{})
            ret=info.get('volume',100) if op==9 else int(info.get('enabled',True))
        elif op in (0xa,0xb):
            info=s['info'].setdefault(('se',vm.filename(a[0])),{})
            info['volume' if op==0xa else 'enabled']=a[1]
        elif op==7:event=dict(type='audio_wait',channels=(['se_%d'%n for n in range(32)] if a[0]<0 else ['se_%d'%(a[0]%32)]))
        elif op==0xd:
            for name,record in s['channels'].items():
                if name.startswith('se_'):record['pan']=max(-1,min(1,a[0]/100.0))
            event=dict(type='audio_control')
        elif op==0xf:
            channel(vm,'se_%d'%(a[0]%32))['rate']=a[1];event=dict(type='audio_control')
        elif op==0x10:ret=channel(vm,'se_%d'%(a[0]%32))['rate']
        elif op==0x12:
            channel(vm,'se_%d'%(a[0]%32))['volume']=max(0,min(100,a[1]))/100.0
            event=dict(type='audio_control',delay=max(0,a[2])/1000.0 if len(a)>2 else 0)
        else:vm.unknown[(group<<16)|op]+=1
    elif group==13:
        if op in (0,8):
            event=play(vm,'voice' if op==0 else 'bgv',a[1],a[2] if len(a)>2 else int(op==8),a[3] if len(a)>3 else 0)
        elif op in (1,9):event=stop(vm,['voice' if op==1 else 'bgv'],a[1] if len(a)>1 else 0)
        elif op in (2,0x15):event=control('voice' if op==2 else 'bgv',a[0])
        elif op in (3,0x16):ret=query('voice' if op==3 else 'bgv')
        elif op in (0x18,0x14):event=control('voice' if op==0x18 else 'bgv',a[0],True)
        elif op in (4,0xb,0xc,5,6):
            if op==4:
                key=vm.filename(a[1]);s['info']['voice',key]=dict(volume=a[2],enabled=bool(a[3]))
            elif op in (0xb,6):ret=100 if op==0xb else 1
            elif op==0xc:s['info'].setdefault(('voice',vm.filename(a[0])),{})['volume']=a[1]
        elif op==0x12:event=dict(type='audio_wait',channels=['voice'])
        elif op==0x13:channel(vm,'bgv')['paused']=bool(a[1]);event=dict(type='audio_control')
        elif op in (0xe,0xf):s['pan_enabled']=bool(a[0]) if op==0xf else s['pan_enabled']
        elif op==0x11:ret=int(s['pan_enabled'])
        elif op in (0xd,0x1d):ret=1
        elif op in (7,0xa,0x10,0x17,0x19,0x1a,0x1b,0x1c,0x1e):
            if op==0x10:s.setdefault('voice_positions',{})[a[0]]=list(a[1:])
        else:vm.unknown[(group<<16)|op]+=1
    return ret,event
