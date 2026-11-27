init -5 python:
    import sys, json, re, csv, io, os, pickle
    sys.path.insert(0, config.gamedir)
    import softpal_vm
    import softpal_audio
    import softpal_filters
    import port_memory
    import port_text
    import port_migration
    softpal_vm.load_data(lambda name: renpy.file(name).read().decode("utf-8"))
    port_assets = softpal_vm.ASSETS
    port_ui_images = {}
    port_face_crops = {}
    _port_image_cache = port_memory.image_cache
    renpy.music.register_channel("bgv",mixer="bgv",loop=True)
    renpy.music.register_channel('bgm_1',mixer='music',loop=True)
    for _se_slot in range(32):renpy.music.register_channel('se_%d'%_se_slot,mixer='sfx',loop=False)

    class PortMasterVolume(BarValue):
        def get_adjustment(self):
            def changed(value):
                store.master_volume=value
                for channel in ("music","sound","voice","bgv"):
                    renpy.music.set_volume(value,channel=channel)
            return ui.adjustment(range=1.0,value=master_volume,changed=changed)

    def port_key(name, preferred=None):
        name = name.lower().replace(".pgd", "")
        if "|" in name:
            return name if all(port_key(part,preferred) for part in name.split("|")) else None
        if name in port_assets:
            return name
        groups = [preferred] if preferred else []
        if name.startswith("st"):
            groups += ["st1", "st"] if clothing_mode else ["st", "st1"]
        elif name.startswith("fa"):
            groups += ["face1", "face"] if clothing_mode else ["face", "face1"]
        groups += ["system", "bk", "ev", "etc", "sd", "st", "st1", "face", "face1", "em", "mask", "battle", "tips"]
        return next((g+"/"+name for g in groups if g and g+"/"+name in port_assets), None)

    def port_image(name, preferred=None):
        if "|" in name:
            parts=name.lower().split("|")
            base_key=port_key(parts[0],preferred)
            if base_key:
                meta=port_assets[base_key]
                layers=[]
                for part in parts:
                    k=port_key(part,preferred)
                    if k:
                        m=port_assets[k]
                        layers += [(m.get('x',0),m.get('y',0)),port_image(k)]
                return Composite((meta['w'],meta['h']),*layers)
            return Null(1,1)
        key = port_key(name, preferred)
        if key is None:
            if name.startswith("#"):
                colour = name[1:]
                if len(colour) == 8:
                    return Solid("#"+colour[2:]+colour[:2], xsize=1280, ysize=720)
            return Null(1, 1)
        if key in _port_image_cache:
            return _port_image_cache[key]
        meta = port_assets[key]
        if meta.get('kind')=='movie':
            
            
            poster=meta.get('first_frame')
            result=Image(poster) if poster else Null(meta['w'],meta['h'])
        elif key in port_ui_images:
            result = Image(port_ui_images[key])
        elif "baseline" not in meta:
            result = Image(meta["path"])
        else:
            base = port_image(meta["baseline"])
            x, y, w, h = meta["rect"]
            width, height = meta["w"], meta["h"]
            parts = []
            if y:
                parts += [(0, 0), Crop((0, 0, width, y), base)]
            if y+h < height:
                parts += [(0, y+h), Crop((0, y+h, width, height-y-h), base)]
            if x:
                parts += [(0, y), Crop((0, y, x, h), base)]
            if x+w < width:
                parts += [(x+w, y), Crop((x+w, y, width-x-w, h), base)]
            parts += [(x, y), Image(meta["path"])]
            result = Composite((width, height), *parts)
        _port_image_cache[key] = result
        return result

    def port_state(name, state=0, frames=None):
        key=port_key(name,'system')
        if not key:return Null(1,1)
        meta=port_assets[key]
        fw,fh=softpal_effects.DATA['frames'].get(key,(meta['w'],meta['h']))
        if frames is not None:
            fh=meta['h']//frames
        if key.startswith('system/') and not name.startswith('main_icon_'):fw=meta['w']
        columns=max(1,meta['w']//max(1,fw));rows=max(1,meta['h']//max(1,fh))
        state=min(state,columns*rows-1)
        return Crop(((state%columns)*fw,(state//columns)*fh,fw,fh),port_image(key))

    def port_meta(name):
        return port_assets.get(port_key(name, "system"), {"x":0,"y":0,"w":0,"h":0})

    def port_face_image(name):
        key=port_key(name)
        if not key:return Null(1,1)
        xpos,ypos=port_face_position(name)
        state=vm.portrait() if vm else None
        return Transform(port_image(key),xpos=xpos,ypos=ypos,
        alpha=state.get('alpha',255)/255.0 if state else 1.0)

    def port_face_position(name):
        """Use the same native origin as active and fading portrait sprites."""
        state=vm.portrait() if vm else None
        if state and state.get('file')==name:return (state['x'],state['y'])
        key=port_key(name)
        if not key:return (0,0)
        meta=port_assets[key];binding=vm.face_bindings.get(0,{}) if vm else {}
        offset=vm.faces.get(0,{}) if vm else {}
        base_x=binding.get('x',110);base_y=binding.get('y',730)
        x,y=((base_x-meta['w']//2,base_y-meta['h'])
        if base_x!=-1 and base_y!=-1 else (meta.get('x',0),meta.get('y',0)))
        return (x+offset.get('x',0),y+offset.get('y',0))

    def port_markup(s):
        return port_text.markup(s)

    def port_portrait_visible():
        if not vm or not vm.window or vm.text_frame=='main_base05':
            return False
        if port_event and port_event.get('presentation')=='phone':
            return False
        return any('portrait_channel' in s and s.get('visible',True)
        and port_key(s.get('file','')) for s in vm.sprites.values())

    def port_audio(name, preferred="voice"):
        name=name.lower().replace(".ogg", "")
        for group in [preferred,"voice","se","bgm","bgv","system"]:
            for extension in (".ogg",".wav"):
                path="audio/"+group+"/"+name+extension
                if renpy.loadable(path):
                    return path
        return None

    def port_replay_voice(filename):
        path=port_audio(filename)
        if path:
            port_voice_pan(path)
            renpy.sound.play(path, channel="voice")

    def port_voice_allowed(filename):
        """Apply the title's optional protagonist voice rule."""
        return bool(filename) and (persistent.protagonist_voice or
                               not filename.lower().startswith('vo05_'))

    def port_play_voice(path):
        if not path:
            return
        
        
        voice(path)
        port_voice_pan(path)

    def port_current_dialogue():
        return port_event if port_event and port_event.get('type')=='say' else (port_async_dialogue or {})

    def port_show_async_say(who,what,**kwargs):
        
        kwargs['retain']='say'
        return renpy.character.show_display_say(who,what,**kwargs)

    _port_empty_window=config.empty_window
    def port_empty_window():
        
        
        if port_async_dialogue and vm and vm.window and renpy.get_screen('say'):
            renpy.shown_window()
            return
        _port_empty_window()
    config.empty_window=port_empty_window

    def port_async_voice_sustain():
        if port_async_dialogue and port_event and port_event.get('type')!='say' and not renpy.context()._menu:
            voice_sustain()

    config.start_interact_callbacks.insert(0,port_async_voice_sustain)

    def port_wait_dialogue(duration=None):
        if not renpy.is_skipping():
            renpy.mode('say')
            text=renpy.get_widget('say','what')
            behavior=ui.saybehavior()
            if text is not None:behavior.set_text(text)
            if duration is not None:ui.pausebehavior(duration,True,voice=True)
            ui.interact(mouse='say',type='say',roll_forward=renpy.roll_forward_info())
        renpy.checkpoint(True)
        port_complete_dialogue(port_async_dialogue)

    def port_update_skipping():
        dialogue=port_current_dialogue()
        if (vm and port_event and port_event.get('type')=='say'
            and not renpy.context()._menu and vm.unresolved_sprite_images()):
            failed=getattr(renpy.game.interface,'port_failed_scene_repair',None)
            position=(vm.pc,tuple(vm.calls),tuple(vm.choice_history))
            if failed!=position:
                port_clear_effects()
                if not port_upgrade_loaded_vm():
                    renpy.game.interface.port_failed_scene_repair=position
        
        
        if (getattr(renpy.game.interface,'port_history_jump_pending',False)
            and vm and dialogue
            and not renpy.context()._menu):
            renpy.game.interface.port_history_jump_pending=False
            port_clear_effects(preserve=True)
            port_upgrade_loaded_vm()
            port_reset_media()
            port_restore_audio()
            port_sync_rebase()
            preferences.afm_enable=False
            store.port_forced_presentation=False
            port_play_voice(port_audio(dialogue.get('voice','')))
        if port_forced_presentation:
            store._skipping=False
            config.skipping=None
            return
        
        
        if vm is None or not dialogue:
            store._skipping = True
            return
        store._skipping = bool(preferences.skip_unseen or
                           dialogue.get('pc') in persistent.port_read_dialogue)
        if not store._skipping:
            config.skipping = None

    def port_fast_skip_pulse():
        
        
        if config.skipping!='fast':return
        now=time.monotonic()
        if now<getattr(renpy.game.interface,'port_skip_pulse_at',0):return
        renpy.game.interface.port_skip_pulse_at=now+.1
        previous=config.skipping
        config.skipping='slow'
        renpy.pause(.001,hard=True,checkpoint=False)
        if config.skipping=='slow':config.skipping='fast'


    config.interact_callbacks.append(port_update_skipping)

    def port_sprite_items(current_vm=None,sprites=None,cache=None,portraits=False):
        current_vm = current_vm if current_vm is not None else vm
        if current_vm is None:
            return []
        items=[]
        if cache:cache.check_clothing()
        sprites=current_vm.sprites if sprites is None else sprites
        for n,s in sprites.items():
            if ('portrait_channel' in s)!=portraits:
                continue
            if not s.get('visible') or not s.get('file'):
                continue
            raw_alpha=max(0,min(255,int(s.get('alpha',255))))
            if raw_alpha <= 0 or n & 0x0f000000:
                continue
            if cache:
                draw_key=cache.draw_key(n,s,sprites)
                previous=cache.layers.get(n)
                if previous and previous[0]==draw_key:
                    items.append(previous[1])
                    continue
            key=port_key(s['file'])
            if not key and not s['file'].startswith('#'):
                continue
            m=current_vm.image_meta(s['file'])
            if s.get('canvas'):m=dict(m,**s['canvas'])
            x=s.get('x',0); y=s.get('y',0); scale=max(0.001,s.get('scale',100)/100.0)
            scale_x=max(.001,scale+s.get('scale_x',0)/100.0)
            scale_y=max(.001,scale+s.get('scale_y',0)/100.0)
            pattern=softpal_effects.DATA['frames'].get(key) if s.get('animation') or s.get('frame') else None
            if pattern:m=dict(m,w=pattern[0],h=pattern[1])
            parent=sprites.get(s.get('parent'))
            if parent:
                if not parent.get('visible'):continue
                px,py=s.get('parent_origin',(0,0))
                
                
                x+=parent['x']-px;y+=parent['y']-py
                base_scale=s.get('parent_scale',100)/100.0
                scale=parent.get('scale',100)/100.0+(scale-1)*base_scale
                scale_x=scale_x+(scale-s.get('scale',100)/100.0)+parent.get('scale_x',0)/100.0
                scale_y=scale_y+(scale-s.get('scale',100)/100.0)+parent.get('scale_y',0)/100.0
                raw_alpha=max(0,min(255,raw_alpha+parent.get('alpha',255)-255))
            if x==65535: x=m.get('x',0)
            if y==65535: y=m.get('y',0)
            
            
            
            center=s.get('center')
            ox,oy=center if isinstance(center,(tuple,list)) else (0,0)
            if parent:
                pc=parent.get('center') or (0,0);bc=s.get('parent_center') or (0,0)
                ox+=pc[0]-bc[0];oy+=pc[1]-bc[1]
            x+=m['w']/2.0*(1.0-scale_x)-ox*scale_x/2.0
            y+=m['h']/2.0*(1.0-scale_y)-oy*scale_y/2.0
            anchor=(0.0,0.0)
            image=(cache.image(n,s,sprites,m) if cache else port_sprite_base_image(s,sprites,n,m))
            if pattern:
                fx,fy=s.get('frame',(0,0))
                image=Crop((fx*pattern[0],fy*pattern[1],pattern[0],pattern[1]),image)
            if s.get('mask'):
                image=PortMask(image,*s['mask'])
            if s.get('image_blend'):
                image=PortImageBlend(image,*s['image_blend'],size=(m['w'],m['h']))
            rect=s.get('rect')
            if rect and len(rect)>=4:
                rx,ry,rw,rh=rect[:4]
                if rw>0 and rh>0:
                    image=Crop((rx,ry,rw,rh),image)
            rotation=s.get('rotation',0)
            if parent:rotation+=parent.get('rotation',0)-s.get('parent_rotation',0)
            
            
            rotation=rotation*360.0/512.0
            rotation_x=s.get('rotation_x',0)*360.0/512.0
            rotation_y=s.get('rotation_y',0)*360.0/512.0
            draw_alpha=raw_alpha/255.0
            
            
            
            additive = 1.0 if (s.get('blend') == 1 or
            key and key.startswith(('em/etla', 'system/etla'))) else 0.0
            
            
            
            blend_mode = 'multiply' if s.get('blend') == 2 and not additive else None
            d=Transform(image,xzoom=scale_x,yzoom=scale_y,alpha=draw_alpha,blend=blend_mode,
            matrixtransform=RotateMatrix(rotation_x,rotation_y,0) if rotation_x or rotation_y else None,
            matrixanchor=(.5,.5),rotate=(rotation if rotation else None),rotate_pad=False,
            subpixel=True,additive=additive)
            item=(s.get('priority',n),d,int(round(x)),int(round(y)),anchor)
            items.append(item)
            if cache:cache.remember(n,draw_key,item)
        return sorted(items,key=lambda i:i[0])

    def port_upgrade_loaded_vm():
        if vm is None:return True
        if (getattr(vm,'presentation_version',0)>=softpal_vm.PRESENTATION_VERSION
            and not vm.unresolved_sprite_images()):return True
        try:
            seed=pickle.loads(renpy.file('new-game.pickle').read())
            host=softpal_vm.HOST
            softpal_vm.HOST=None
            try:restored,event=port_migration.rebuild(vm,port_event,seed=seed)
            finally:softpal_vm.HOST=host
        except (ValueError,RuntimeError) as error:
            renpy.log('Presentation migration failed: %s'%error)
            renpy.notify('无法恢复存档的画面状态，详情请查看 log.txt。')
            return False
        store.vm=restored;store.port_event=event
        port_clear_effects()
        port_reset_media()
        port_memory.scene_cache.clear()
        return True

    class PortHistoryJump(RollbackToIdentifier):
        def __call__(self):
            checkpoints=renpy.get_identifier_checkpoints(self.identifier)
            if checkpoints is not None:
                renpy.game.interface.port_history_jump_pending=True
                renpy.rollback(checkpoints=checkpoints,force='menu')

    def port_favorite():
        event=port_current_dialogue()
        if event.get('voice'):
            row=(event.get('who',''),event['text'],event['voice'])
            if row not in persistent.voice_favorites:
                persistent.voice_favorites.append(row)
                renpy.notify("已收藏语音")

    def port_scene_canvas(current_vm,clothes=None):
        if current_vm is None:return port_static_canvas(current_vm)
        effects=port_setting('effects')
        key=(id(current_vm.sprites),clothing_mode,effects,
         port_render_key(current_vm.sprites),port_render_key(port_animations) if effects else ())
        cached=port_memory.scene_cache.get(key)
        if cached is not None:return cached[1]
        if effects and (port_animations or any(s.get('animation') for s in current_vm.sprites.values())):
            canvas=PortAnimatedScene(current_vm,port_animations)
        else:
            canvas=port_static_canvas(current_vm)
        port_memory.scene_cache[key]=(current_vm.sprites,canvas)
        return canvas

    def port_static_canvas(current_vm,sprites=None,cache=None,transparent=False,size=(1280,720),portraits=False):
        items=port_sprite_items(current_vm,sprites,cache,portraits=portraits)
        if cache:return cache.canvas(items)
        children=[Null(*size) if transparent else Solid("#000",xsize=size[0],ysize=size[1])]
        for priority,d,x,y,anchor in items:
            children.append(Transform(d,xpos=x,ypos=y,xanchor=anchor[0],yanchor=anchor[1]))
        return Fixed(*children,xysize=size)

    def port_table(name):
        text=softpal_vm.SCENARIO['tables'][name]
        return list(csv.reader(io.StringIO('\n'.join(x for x in text.splitlines() if x.strip() and not x.lstrip().startswith('//')))))

    port_stand_table={}
    for row in port_table('list_stand.txt'):
        if len(row)>=3:
            try: port_stand_table[row[0].strip().lower()]=(int(row[1]),int(row[2]))
            except (TypeError,ValueError): pass

    port_cg_groups=[]
    port_cg_modes=[]
    port_cg_pages=[[]]
    for row in port_table('cgmode.csv'):
        if row==['0']:
            if port_cg_pages[-1]:port_cg_pages.append([])
            continue
        names=[]; modes={}
        for i,s in enumerate(row):
            name=s.strip().lower()
            if not port_key(name):
                continue
            names.append(name)
            try:modes[name]=int(row[i+1])
            except (IndexError,TypeError,ValueError):modes[name]=0
        if names:
            port_cg_groups.append(names)
            port_cg_modes.append(modes)
            port_cg_pages[-1].append(names)
    port_cg_pages=[page for page in port_cg_pages if page]
    port_cg_pages=[port_cg_groups[index:index+15] for index in range(0,len(port_cg_groups),15)]

    def port_cg_variants(group):
        return [name for name in group if name in persistent.cg_seen or
        all(part in persistent.cg_seen for part in name.split('|'))]

    def port_cg_mode(group, name):
        for modes in port_cg_modes:
            if name in modes:return modes[name]
        return 0

    def port_cg_dimensions(name):
        base=name.split('|',1)[0]
        key=port_key(base)
        meta=port_assets.get(key,{}) if key else {}
        return int(meta.get('w',1280)),int(meta.get('h',720))

    def port_cg_fit(name, width=1280, height=720):
        image_width,image_height=port_cg_dimensions(name)
        scale=min(float(width)/max(1,image_width),float(height)/max(1,image_height))
        return Fixed(Transform(port_image(name),zoom=scale,
                           xpos=(width-image_width*scale)/2.0,
                           ypos=(height-image_height*scale)/2.0),
                 xysize=(width,height))

    def port_cg_thumbnail(name):
        return port_cg_fit(name,232,132)

    def port_gallery_cell(kind,page,index,unlocked):
        
        
        if unlocked:
            name='cg_thumbnail%02d'%(page+1) if kind=='cg' else 'rep_thumbnail'
            return Crop((16+224*(index%5),16+168*(index//5),192,108),port_image(name))
        return Fixed(port_image(kind+'_secret'),xysize=(192,108))

    def port_cg_open(group):
        return bool(port_cg_variants(group))

    def port_replay_open(index):
        return 0<=index<len(port_cg_groups) and port_cg_open(port_cg_groups[index])

    def port_scene_replay_open(index):
        if not 0<=index<len(port_replays):return False
        entry=port_replays[index]
        
        
        
        return (entry['label'].lower() in persistent.cg_seen or
            entry.get('last_dialogue') in persistent.port_read_dialogue)

    def port_record_progress():
        if vm and not vm.replay and not _in_replay:
            persistent.port_end_flags=(persistent.port_end_flags or 0)|vm.memory.get(PORT_END_FLAGS,0)
            if persistent.port_end_flags&15==15:persistent.port_end_flags|=0x40
            persistent.cg_seen.update(vm.seen)
            persistent.replay_seen.update(i for i in range(len(port_cg_groups)) if port_replay_open(i))
            persistent.tips_seen.update(index for (index,column),value in vm.tips_flags.items() if column==5 and value)

    def port_complete_dialogue(event):
        
        
        if event['type']!='say':
            renpy.jump('port_dispatch_event')
        persistent.port_read_dialogue.add(event['pc'])
        persistent.tips_seen.update(int(value) for value in re.findall(r'<d(\d+)>',event.get('text','')))

    def port_play_movie(filename):
        name=filename.lower()
        if not name.endswith('.mpg'):name+='.mpg'
        path='movies/'+name
        if not renpy.loadable(path):return
        previous_skip=config.skipping
        store.port_forced_presentation=True
        config.skipping=None
        store._skipping=False
        try:
            renpy.movie_cutscene(path)
            if not _in_replay:persistent.port_movies_seen.add(name)
        finally:
            store.port_forced_presentation=False
            config.skipping=previous_skip

    def port_is_day_transition(event):
        return (vm and event['type']=='transition' and
        any(t.get('mask') for t in event.get('tracks',[])) and
        any(re.fullmatch(r'day_\d{2}|shiten_\d{2}_a',s.get('file','')) for s in vm.sprites.values()))

    def port_play_day(event):
        previous_skip=config.skipping
        store.port_forced_presentation=True
        config.skipping=None
        store._skipping=False
        entering=any(t.get('mask') and t['op']==0x23 for t in event['tracks'])
        try:
            if port_setting('effects'):
                port_add_tracks(event)
                renpy.pause(event['duration'],hard=True)
            
            
            if entering and (previous_skip or not port_setting('effects')):
                renpy.pause(.6,hard=True)
        finally:
            store.port_forced_presentation=False
            config.skipping=previous_skip

    def port_handle_event(event):
        kind=event['type'];filename=event.get('file','')
        port_sync_media()
        if vm and not vm.window:renpy.hide_screen('say')
        if kind=='audio_play':
            port_play_native_audio(event)
        elif kind=='audio_stop':
            for channel in event['channels']:
                renpy.music.stop(channel=channel,fadeout=event.get('fadeout',0))
        elif kind=='audio_control':
            port_apply_settings()
            for channel,record in softpal_audio.state(vm)['channels'].items():
                renpy.music.set_pause(record.get('paused',False),channel=channel)
                renpy.music.set_pan(record.get('pan',0),0,channel=channel)
        elif kind=='audio_wait':
            port_wait_audio(event['channels'])
        elif kind=='sound':
            audio=port_audio(filename,'se')
            if audio:renpy.music.play(audio,channel='se_%d'%(event.get('slot',0)%32),
            loop=event.get('loop',False),fadein=event.get('fadein',0),relative_volume=event.get('volume',1.0))
        elif kind in ('music','voice','bgv'):
            channel={'music':'music','sound':'sound','voice':'voice','bgv':'bgv'}[kind]
            audio=port_audio(filename,{'music':'bgm','sound':'se','voice':'voice','bgv':'bgv'}[kind])
            if audio:renpy.music.play(audio,channel=channel,loop=event.get('loop',kind in ('music','bgv')),fadein=event.get('fadein',0))
            elif kind=='music':renpy.music.stop(channel='music',fadeout=event.get('fadeout',0))
        elif kind=='stop_sound':
            args=event.get('args',[-1,0]);slot=args[0]
            for value in (range(32) if slot<0 else [slot%32]):
                renpy.music.stop(channel='se_%d'%value,fadeout=max(0,args[1])/1000.0 if len(args)>1 else 0)
        elif kind in ('stop_voice','stop_bgv'):
            renpy.music.stop(channel='voice' if kind=='stop_voice' else 'bgv',fadeout=event.get('fadeout',0))
        elif kind=='sync_begin':
            store.port_sync_elapsed=0.0
            port_sync_rebase()
        elif kind=='sync_end':
            store.port_sync_elapsed=None
            port_sync_rebase()
        elif kind=='frame':
            if not renpy.is_skipping():renpy.pause(1.0/60,hard=True)
        elif kind=='movie_wait':
            port_sync_media()
            if not renpy.is_skipping() and event.get('duration'):renpy.pause(event['duration'])
        elif kind=='transition':
            duration=event.get('duration',0)
            if port_is_day_transition(event):
                port_play_day(event)
            elif renpy.is_skipping() or not port_setting('effects'):
                port_clear_effects()
            elif 'tracks' in event:
                port_add_tracks(event)
                if duration and not event.get('async'):
                    renpy.pause(duration)
            elif 'mode' in event:
                port_run_transition(event)
            elif duration:
                renpy.with_statement(Dissolve(duration))
        elif kind=='wait':
            duration=port_wait_duration(event)
            if duration and not renpy.is_skipping():renpy.pause(duration)
        elif kind=='wait_click':
            if port_async_dialogue:port_wait_dialogue(event.get('duration'))
            elif not renpy.is_skipping():renpy.pause(event.get('duration'))
        elif kind=='shake':
            if not renpy.is_skipping() and port_setting('effects'):
                mode,amplitude,ms,flags=event['args']
                duration=max(0,ms)/1000.0
                renpy.show_screen('port_shake',kind=mode,amplitude=amplitude,duration=duration)
                renpy.pause(duration)
                renpy.hide_screen('port_shake',layer='master')
        elif kind=='flash':
            if not renpy.is_skipping() and port_setting('effects'):
                port_play_flash(event)
        elif kind=='movie':
            port_play_movie(filename)
        elif kind=='movie_sprite':
            
            
            
            
            port_sync_media()
        elif kind=='particle_init':
            if not renpy.is_skipping():renpy.pause(0,hard=True)
        elif kind=='particle_update':
            if not renpy.is_skipping() and port_setting('effects'):renpy.pause(.016,hard=True)
        if kind in ('transition','frame','wait','wait_click','shake','flash','particle_update'):
            softpal_vm.HOST.finish_frame()

label start:
    stop music fadeout 0.5
    $ vm=pickle.loads(renpy.file('new-game.pickle').read())
    $ vm.presentation_version=softpal_vm.PRESENTATION_VERSION
    $ vm.memory[PORT_END_FLAGS]=port_end_flags()
    $ port_reset_media()
    if not persistent.protagonist_voice_chosen:
        call screen protagonist_voice
        $ persistent.protagonist_voice=bool(_return)
        $ persistent.protagonist_voice_chosen=True
    $ vm.memory[0x44634+249*4]=1
    $ vm.memory[0x44634+103*4]=int(persistent.protagonist_voice)
    $ vm.tips_flags.update({(index,5):1 for index in persistent.tips_seen})
    $ port_sync_elapsed=None
    $ port_clear_effects()
    $ port_async_dialogue=None
    show screen port_scene
    $ port_preload_images(vm)
    jump port_loop

label port_loop:
    $ port_fast_skip_pulse()
    $ port_sync_update()
    $ vm = vm.clone()
    $ port_capture_media()
    $ port_event = vm.next_event()
    $ port_sync_media()
    $ port_collect_sprite_tracks(port_event)
    $ port_record_progress()

label port_dispatch_event:
    if port_event['type'] == 'end':
        jump port_story_finished
    elif port_event['type'] == 'title':
        jump port_story_finished
    elif port_event['type'] == 'say':
        $ port_preload_images(vm,port_event)
        $ port_async_dialogue=port_event if softpal_vm.dialogue_is_async(port_event) else None
        $ port_prepare_tips(port_event)
        $ port_update_skipping()

        $ port_voice = port_audio(port_event.get('voice','')) if port_voice_allowed(port_event.get('voice','')) else None
        $ port_play_voice(port_voice)
        $ port_speaker = Character(port_event['who'] or None,show_function=port_show_async_say) if port_async_dialogue else Character(port_event['who'] or None)
        $ renpy.say(port_speaker, port_markup(port_event['text']),interact=not bool(port_async_dialogue))
        if not port_async_dialogue:
            $ port_complete_dialogue(port_event)
    elif port_event['type'] in ('choice','imagechoice','buttons'):
        $ port_preload_images(vm,port_event)
        $ config.skipping=None if port_seek_choice else config.skipping
        $ port_cancel_seek()
        $ renpy.checkpoint()
        $ port_choice_checkpoints.append(renpy.game.log.current.identifier)
        $ port_resume_auto = preferences.afm_enable and not port_setting('auto_cancel')
        $ preferences.afm_enable = False
        call screen port_choices(port_event)
        $ preferences.afm_enable = port_resume_auto
        $ vm.respond(_return, port_event.get('dest',0), port_event.get('choice_targets'))
        $ vm.choices = []
    else:
        $ port_handle_event(port_event)
    jump port_loop

label port_story_finished:
    $ port_preload_images()
    hide screen port_scene
    hide screen say
    $ port_async_dialogue=None
    $ port_clear_effects()
    $ port_reset_media()
    $ port_cancel_seek()
    $ config.skipping = None
    $ preferences.afm_enable = False
    $ port_forced_presentation = False
    $ renpy.game.interface.port_history_jump_pending = False
    stop voice
    stop sound
    stop bgv
    stop bgm_1
    $ [renpy.music.stop(channel='se_%d'%value) for value in range(32)]
    if _in_replay:
        $ renpy.end_replay()
    $ port_record_progress()
    $ renpy.save_persistent()
    $ renpy.full_restart()

label port_after_load:
    $ port_android_gallery_defaults()
    $ port_clear_effects(preserve=True)
    $ _port_audio_levels.clear()
    $ port_sync_rebase()
    $ port_tip_hover=None
    $ port_restore_tips()
    $ port_upgrade_loaded_vm()
    $ port_reset_media()
    $ port_restore_audio()
    $ port_preload_images(vm,port_event)
    hide screen port_scene onlayer screens
    show screen port_scene
    return

label after_load:
    $ port_android_gallery_defaults()
    $ port_clear_effects(preserve=True)
    $ _port_audio_levels.clear()
    $ port_sync_rebase()
    $ port_tip_hover=None
    $ port_restore_tips()
    if vm and vm.finished:
        jump port_story_finished

    $ port_upgrade_loaded_vm()
    $ port_reset_media()
    $ port_restore_audio()
    $ port_preload_images(vm,port_event)
    hide screen port_scene onlayer screens
    show screen port_scene
    return
return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
