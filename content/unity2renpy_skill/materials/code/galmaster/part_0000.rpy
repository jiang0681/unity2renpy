# 区块开始：story/part_0000.rpy
# 剧情第一段，原始对白编号 0 至 499。

label part_0000:
    $ galm_chapter = _("第1章")
    scene img_1_shang3da at bg_wide
    show img_1_shang3da at galm_bg_opening_start, bg_wide
    with galm_reveal_game
    $ quick_menu = True
    show img_2_rili1 at calendar_top_right onlayer overlay
    $ galm_play_story_music("17日常现代", audio.a_17rcxd, 1)
    $ galm_clear_avatar_layer()
    show img_1_shang3da at galm_bg_special_pan(10), bg_wide
    # 开场背景运动与文字、语音并行播放。
    window show None
    voice audio.vMM_1_1
    xiaoye "老哥，我大概还有半个小时就到你住的地方咯？" id galm_d0000
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_2
    xiaoye "已经回去了吗？" id galm_d0001
    li_ming "我还在商业街，干脆你顺路过来这边，等下一起回去吧？" id galm_d0002
    "正式开始独居的第二周，晓夜提议要来我住的地方看看。" id galm_d0003
    "为了不给她留下坏印象提前把房间整理干净了——虽然已经过了10年，印象早就定型就是了。" id galm_d0004
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_begin(5, 'bg_raw_5546_33', 1)
    scene bg_raw_5546_33
    $ galm_bg_fade_commit()
    voice audio.vMM_1_3
    xiaoye "嗯，到了的时候我发消息给你。" id galm_d0005
    "待她乖巧的声音从电话中传出后，我熄灭了手机屏幕。" id galm_d0006
    $ galm_bg_fade_begin(7, 'img_1_shang3da', 1)
    scene img_1_shang3da at bg_wide
    show img_3_heibian at frame
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "明明都已经大一了，未免也太黏人了。" id galm_d0007
    "我们和正常的兄妹相处方式完全不同——这点我和晓夜都有自知。" id galm_d0008
    "改变从八岁延续到现在的相处模式对我们而言没有那么简单。" id galm_d0009
    "最近她总是想要我回家看一眼，可说实话，要回那个对我而言丝毫没有归属感的地方，实在感觉脱力。" id galm_d0010
    "手中提着满载零食的塑料袋变得莫名沉重。" id galm_d0011
    li_ming "……" id galm_d0012
    "在晓夜来之前随便找个地方打发打发时间得了。" id galm_d0013
    $ galm_bg_fade_begin(14, 'img_4_shang4', 1)
    scene img_4_shang4 at galm_bg_native_img_4_shang4
    hide img_3_heibian
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "回过神之后，突然发觉乌云已经布满了天空，远方传来雷电的隆隆声。" id galm_d0014
    "还未等反应过来，一丝凉意就在鼻尖上出现。" id galm_d0015
    "紧接着，无数雨滴从天而降——" id galm_d0016
    li_ming "明明已经11月了啊！？" id galm_d0017
    scene img_4_shang4 at galm_bg_native_img_4_shang4
    play sound audio.run
    $ galm_clear_avatar_layer()
    show img_4_shang4 at galm_bg_native_img_4_shang4, galm_bg_run_shake
    "握紧手提袋在商业街上狂奔起来。" id galm_d0018
    "然而身边闪过的店铺要么是餐厅，要么是理发店，都是不好直接走进去躲雨的地方。" id galm_d0019
    "慌乱之际，看到不远处一个扎着双马尾的女孩奋力地搬着什么。" id galm_d0020
    $ galm_stage_fade_begin(21)
    scene img_4_shang4 at galm_bg_native_img_4_shang4
    show img_5_mcl1p1 as mcl1p1_full at char_center_far, galm_stage_shake
    stop sound
    $ galm_clear_avatar_layer()
    show portrait_img_5_mcl1p1 as dialogue_avatar at avatar_mcl1 onlayer avatar
    show img_4_shang4 at galm_bg_native_img_4_shang4, galm_bg_motion_reset(0.2)
    $ galm_stage_fade_commit(21)
    voice audio.vMCL_1_1
    mo_chuling "抱歉，能能能帮我…搬一下这个立牌吗！要淋坏了——" id galm_d0021
    li_ming "啊，好的！" id galm_d0022
    $ galm_stage_fade_begin(23)
    hide mcl1p1_full
    show img_6_lipaihei at scene_overlay_standee_black onlayer master
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(23)
    "毫不犹豫地回答了她后，我抱住一旁放着的立牌。" id galm_d0023
    $ galm_stage_fade_begin(24)
    show img_7_mcl2d2 as mcl2d2_full at char_center_mid  # 立绘
    hide img_6_lipaihei onlayer master
    $ galm_clear_avatar_layer()
    show portrait_img_7_mcl2d2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(24)
    voice audio.vMCL_1_2
    mo_chuling "谢谢！我的店在这边！" id galm_d0024
    $ galm_stage_fade_begin(25)
    hide mcl2d2_full
    $ galm_bg_fade_begin(25, 'bg_qia1', 1)
    scene bg_qia1
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(25)
    $ galm_bg_fade_commit()
    "跟着她走进一间店铺，然后放下被抢救回来的立牌。" id galm_d0025
    $ galm_stage_fade_begin(26)
    show img_6_lipaihei at scene_overlay_standee_black onlayer master
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(26)
    "在放下后，借着店内的灯光，我才看清立牌的样子。" id galm_d0026
    $ galm_stage_fade_begin(27)
    hide img_6_lipaihei onlayer master
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(27)
    "那一瞬间，天空传来一声巨响。" id galm_d0027
    $ galm_stage_fade_begin(28)
    show img_8_lipai at scene_overlay_standee onlayer master
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(28)
    "" id galm_d0028
    "我靠！！" id galm_d0029
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    "大雷！！" id galm_d0030
    $ galm_dialog_fx_clear()
    $ galm_stage_fade_begin(31)
    show img_9_mcl2j2 as mcl2j2_full at char_center_mid
    hide img_8_lipai onlayer master
    $ galm_clear_avatar_layer()
    show portrait_img_9_mcl2j2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(31)
    voice audio.vMCL_1_3
    mo_chuling "呜啊——帮大忙了，我一个人的话没办法同时搬好几个进来呢…嗯？怎么了吗？" id galm_d0031
    $ galm_stage_fade_begin(32)
    hide mcl2j2_full
    show mcl2a2_full as mcl2a2_full at char_center_mid

    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(32)
    li_ming "…很大的雷呢。" id galm_d0032
    $ galm_clear_avatar_layer()
    show img_10_mcl2a2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    voice audio.vMCL_1_4
    mo_chuling "诶？啊，是啊，明明都11月了居然还有这么大的雷阵雨…" id galm_d0033
    "不是那个雷。" id galm_d0034
    $ galm_stage_fade_begin(35)
    hide stage_img_10_mcl2a2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(35)
    li_ming "这个大…呃不是，这个立牌是怎么回事…" id galm_d0035
    "虽然是从未见过的角色，但却有种熟悉感，像是曾经见过同一个画师的作品。" id galm_d0036
    $ galm_stage_fade_begin(37)
    hide mcl2a2_full
    show img_7_mcl2d2 at char_center_mid
    $ galm_clear_avatar_layer()
    show portrait_img_7_mcl2d2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(37)
    voice audio.vMCL_1_5
    mo_chuling "嗯？画得可爱吧！是我专门找画师画的，超厉害~" id galm_d0037
    "双马尾少女露出了纯洁的笑容，两颗小虎牙若隐若现。" id galm_d0038
    $ galm_stage_fade_begin(39)
    hide img_7_mcl2d2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(39)
    "诶诶？面对暴露度这么高的立牌居然能在陌生人面前毫不介意吗…" id galm_d0039
    "要是我房间里有这玩意，可绝对不敢让陌生人看到的啊。" id galm_d0040
    "话说这种立牌一般是特定的店铺或者漫展才会用到吧…" id galm_d0041
    "等等！？那这里岂不是——" id galm_d0042
    scene img_11_qia1da at bg_wide
    $ galm_clear_avatar_layer()
    show img_11_qia1da at galm_bg_special_pan(4), bg_wide
    pause 4
    "" id galm_d0043
    $ galm_bg_fade_begin(44, 'bg_qia1', 1)
    scene bg_qia1
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "我抬起头环视四周。" id galm_d0044
    "全是二次元美少女！" id galm_d0045
    "徽章、挂画、游戏包装、亚克力…琳琅满目的商品摆放在货架上，透明包装纸在日光灯的照耀下闪闪发光。" id galm_d0046
    "而且清一色的都是旮旯给木的角色。" id galm_d0047
    "我来到了什么怪地方！？" id galm_d0048
    li_ming "这家店到底是…" id galm_d0049
    $ galm_stage_fade_begin(50)
    show img_12_mcl2c2 at char_center_mid
    $ galm_clear_avatar_layer()
    show portrait_img_12_mcl2c2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(50)
    voice audio.vMCL_1_6
    mo_chuling "叫掐搂之家哦。" id galm_d0050
    $ galm_stage_fade_begin(51)
    hide img_12_mcl2c2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(51)
    li_ming "好了我知道是什么店了。" id galm_d0051
    $ galm_stage_fade_begin(52)
    show stage_img_13_mcl1c2 at char_center_mid
    $ galm_clear_avatar_layer()
    show img_13_mcl1c2 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(52)
    voice audio.vMCL_1_7
    mo_chuling "只听名字就知道了吗！看来你也会是这家店的客人呢！" id galm_d0052
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    "什么怪名字，一般人听到掐搂之家只会觉得这里是自由搏击俱乐部吧！？" id galm_d0053
    $ galm_dialog_fx_clear()
    $ galm_fade_story_music(2)
    $ galm_stage_fade_begin(54)
    hide stage_img_13_mcl1c2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(54)
    "女孩欣喜地对合手掌，走到了收银台后。" id galm_d0054
    "她亮出了自己的工牌，上面写着“莫楚玲”。" id galm_d0055
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(56, 1, True, 'PPT')
    "" id galm_d0056 nointeract
    show img_14_cg1_2 at galm_cg_layout('img_14_cg1_2')
    $ galm_play_story_music("03橙毛", audio.a_03c, 1)
    $ galm_clear_avatar_layer()
    $ galm_ppt_finish(mo_chuling, 56)
    voice audio.vMCL_1_8
    mo_chuling "虽然顺序有点错了…欢迎光临~请随便看看哦。" id galm_d0057
    "我被她的热情弄得有些手足无措，但转念一想，这里刚好是躲雨的好地方。" id galm_d0058
    li_ming "谢谢，那我就…" id galm_d0059
    hide img_14_cg1_2
    show img_15_cg1_1 at galm_cg_layout('img_15_cg1_1')
    $ galm_clear_avatar_layer()
    voice audio.vMCL_1_9
    mo_chuling "对啦，还没感谢你帮了忙呢！" id galm_d0060
    hide img_15_cg1_1
    show img_16_cg1_3 at galm_cg_layout('img_16_cg1_3')
    $ galm_clear_avatar_layer()
    voice audio.vMCL_1_10
    mo_chuling "里面还有专门玩游戏的地方，现在下雨也不好出去，不如就去里面玩一下吧！" id galm_d0061
    li_ming "这就未免太夸张了。" id galm_d0062
    hide img_16_cg1_3
    show img_17_cg1_4 at galm_cg_layout('img_17_cg1_4')
    $ galm_clear_avatar_layer()
    voice audio.vMCL_1_11
    mo_chuling "没事没事，在这里可以随意些哦。" id galm_d0063
    li_ming "谢了…那就恭敬不如从命了。" id galm_d0064
    hide img_17_cg1_4
    $ galm_bg_fade_begin(65, 'bg_qia1', 1)
    scene bg_qia1
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "只是帮忙搬了立牌就能免费玩游戏…一般不会有哪个老板这么大方吧？真是热情的女孩。" id galm_d0065
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(66, 1, True, 'PPT')
    "" id galm_d0066 nointeract
    $ galm_bg_fade_begin(67, 'bg_qia1daq', 1)
    scene bg_qia1daq at bg_wide
    show img_3_heibian at frame
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 66)
    "我谢过后她走到货架前。" id galm_d0067
    "熟悉的美少女游戏的角色立刻充斥了视野。" id galm_d0068
    "某个男主是死宅妹妹是声优学妹是VTB同学是画师学姐是小说家的游戏。" id galm_d0069
    "兄妹二人回到乡下老家有巫女有大小姐有大姐姐的经典作品。" id galm_d0070
    "失落小说家偶遇神秘少女用万花筒体验不同的记忆最后上演你的名字的系列。" id galm_d0071
    "主角被抓到一座岛上的监狱然后在里面做游戏的黑马作品…" id galm_d0072
    "好多！" id galm_d0073
    "虽说不是GALGAME的狂热粉丝，但在线下店遇到喜欢的作品时还是能开心好一阵，这种东西在这边可是很难见到的啊。" id galm_d0074
    hide img_3_heibian
    $ galm_bg_fade_begin(75, 'bg_qia1', 1)
    scene bg_qia1
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "我漫无目的地在货架前逛着，仅仅是这样看着商品就十分满足了。" id galm_d0075
    "一个人安安静静地沉浸在自己的世界里，不用和任何人交流——单纯享受着这样的感觉。" id galm_d0076
    show img_18_shouji1_1 at phone
    "" id galm_d0077
    hide img_18_shouji1_1
    show img_19_shouji1_2 at phone
    "" id galm_d0078
    hide img_19_shouji1_2
    show img_20_shouji1_3 at phone
    "" id galm_d0079
    hide img_20_shouji1_3
    show img_21_shouji1_4 at phone
    "" id galm_d0080
    "不愧是我的妹妹，连吐槽都一模一样。" id galm_d0081
    hide img_21_shouji1_4
    "" id galm_d0082
    $ galm_clear_avatar_layer()
    voice audio.vBXY_1_1
    bai_xianyu "…好快…" id galm_d0083
    $ galm_bg_fade_begin(84, 'bg_qia1da', 1)
    scene bg_qia1da at bg_wide
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "从帘子的后方传来了细微的人声。" id galm_d0084
    "嗯？原来除了我之外还有其他人在吗？" id galm_d0085
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(86, 1, True, 'PPT')
    "" id galm_d0086 nointeract
    show img_16_cg1_3 at galm_cg_layout('img_16_cg1_3')
    show img_22_huiyi at frame
    $ galm_clear_avatar_layer()
    $ galm_ppt_finish(mo_chuling, 86)
    voice audio.audio_19
    mo_chuling "——里面还有专门玩游戏的地方，现在下雨也不好出去，不如就去里面玩一下吧！" id galm_d0087
    hide img_16_cg1_3
    hide img_22_huiyi
    "那个方向，就是那个叫莫楚玲的女孩说的玩游戏的地方吧。" id galm_d0088
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(89, 1, True, 'PPT')
    "" id galm_d0089 nointeract
    $ galm_clear_avatar_layer()
    $ galm_ppt_finish(None, 89)
    "不只是周边店，还结合了游戏小屋的经营模式啊。" id galm_d0090
    "进来的时候静悄悄的，还以为整个店几乎没有其他客人。" id galm_d0091
    "有陌生人在的话不是很想过去呢…但是又有些在意这边的游戏区是怎么样的。" id galm_d0092
    $ galm_clear_avatar_layer()
    voice audio.vBXY_1_2
    bai_xianyu "唔呃…" id galm_d0093
    "似乎是不满的声音从帘子后传来。" id galm_d0094
    $ galm_clear_avatar_layer()
    voice audio.vBXY_1_3
    bai_xianyu "这么快就表白了…接下来要怎么写…" id galm_d0095
    "是在边玩游戏边自言自语吗？" id galm_d0096
    $ galm_clear_avatar_layer()
    voice audio.vBXY_1_4
    bai_xianyu "接吻的CG…画得还不错…" id galm_d0097
    $ galm_bg_fade_begin(98, 'bg_qia1', 1)
    scene bg_qia1
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "哈？接吻的CG？" id galm_d0098
    "这是在玩什么东西？" id galm_d0099
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    "总不会是GALGAME吧。" id galm_d0100
    $ galm_dialog_fx_clear()
    "不不不，虽然这里是周边店，但再怎么说在外面打开GAL对大部分人来说还是会犹豫的吧？" id galm_d0101
    "毕竟如果不小心遇到杀必死CG糊脸的话可就社死了——" id galm_d0102
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_begin(103, 'img_11_qia1da', 1)
    scene img_11_qia1da at bg_wide
    $ galm_bg_fade_commit()
    voice audio.vBXY_1_5
    bai_xianyu "里面还是外面…呜…外面不是很喜欢…" id galm_d0103
    "说真的这是在玩什么东西！？" id galm_d0104
    "别真的是闪光弹环节吧！？" id galm_d0105
    "不由自主地离开货架，目光朝着声源望去。" id galm_d0106
    "看到了并没有完全拉上的帘布后方的样子。" id galm_d0107
    $ galm_bg_fade_begin(108, 'bg_qia2da', 1)
    scene bg_qia2da at bg_wide
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "那是一个大概能容纳6人的小空间，电视机和游戏机整齐地排列着。" id galm_d0108
    "只看这些的话像个普通的游戏小屋，但墙上却贴满了各种美少女的插画，还是各种GAL作品的同人图。" id galm_d0109
    "第一眼看过去就觉得画风非常眼熟。" id galm_d0110
    $ galm_stage_fade_begin(111)
    $ galm_bg_fade_begin(111, 'bg_qia2daq', 1)
    scene bg_qia2daq at bg_wide
    show img_3_heibian at frame
    show stage_img_23_bxy1a1 at char_center_mid, stage_bxy_mid_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(111)
    $ galm_bg_fade_commit()
    "在这些插画的下方，一个白发的少女端着手柄，坐在电视机前。" id galm_d0111
    $ galm_stage_fade_begin(112)
    hide stage_img_23_bxy1a1
    show img_24_bxy1a2 at char_center_mid, stage_bxy_mid_native_scale
    hide stage_img_23_bxy1a1
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(112)
    "她的头上戴着大大的耳机，哪怕只是看着能感觉拥有非常强大的隔音效果。" id galm_d0112
    $ galm_stage_fade_begin(113)
    hide img_24_bxy1a2
    show stage_img_25_bxy1b1 at char_center_mid, stage_bxy_mid_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(113)
    "如果她听不到外面的声音的话，本来是不会发现我站在她侧后方的——" id galm_d0113
    $ galm_stage_fade_begin(114)
    hide stage_img_25_bxy1b1
    show stage_img_26_bxy2a1 at char_center_mid, stage_bxy_mid_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(114)
    "白发少女突然回过头。" id galm_d0114
    $ galm_stage_fade_begin(115)
    $ galm_bg_fade_begin(115, 'bg_qia2da', 1)
    scene bg_qia2da at bg_wide
    hide stage_img_26_bxy2a1
    show img_27_bxy2k2 at char_center_mid, stage_bxy_mid_native_scale
    hide img_3_heibian
    hide stage_img_26_bxy2a1
    $ galm_clear_avatar_layer()
    show portrait_img_27_bxy2k2 as dialogue_avatar at avatar_bxy onlayer avatar
    show img_27_bxy2k2 at char_center_mid, stage_bxy_mid_native_scale, galm_stage_jump
    $ galm_stage_fade_commit(115)
    $ galm_bg_fade_commit()
    voice audio.vBXY_1_6
    bai_xianyu "啊…！" id galm_d0115
    "就像被发现做了什么亏心事一样，整个身子立马直了起来。" id galm_d0116
    $ galm_stage_fade_begin(117)
    hide img_27_bxy2k2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(117)
    li_ming "…呃。" id galm_d0117
    "我注意到自己的身影映在另一台关着的电视机屏幕里。" id galm_d0118
    li_ming "……" id galm_d0119
    $ galm_stage_fade_begin(120)
    show img_27_bxy2k2 at char_center_near
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(120)
    "我朝她点点头。" id galm_d0120
    $ galm_stage_fade_begin(121)
    hide img_27_bxy2k2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(121)
    "随即，目光不受控制地看向电视屏幕——" id galm_d0121
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_begin(122, 'bg_qia2daq', 1)
    scene bg_qia2daq at bg_wide
    $ galm_bg_fade_commit()
    "典型的GAL游玩界面，美少女角色正含情脉脉地看着屏幕前的玩家。" id galm_d0122
    "【在这之后去哪里约会？】" id galm_d0123
    "【进里面】" id galm_d0124
    "【到外面】" id galm_d0125
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    "刚才说的是这个啊……！！" id galm_d0126
    $ galm_dialog_fx_clear()
    $ galm_stage_fade_begin(127)
    $ galm_bg_fade_begin(127, 'bg_qia2daq', 1)
    scene bg_qia2daq at bg_wide
    show stage_img_28_bxy1h2 at char_center_near, galm_stage_shake
    $ galm_clear_avatar_layer()
    show img_28_bxy1h2 as dialogue_avatar at avatar_bxy onlayer avatar
    $ galm_stage_fade_commit(127)
    $ galm_bg_fade_commit()
    voice audio.vBXY_1_7
    bai_xianyu "啊…啊哇哇…" id galm_d0127
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_begin(128)
    show stage_img_28_bxy1h2 at char_center_near, galm_stage_shake
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(128)
    "白发少女发出的声音都颤抖了起来。" id galm_d0128
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_begin(129)
    show stage_img_28_bxy1h2 at char_center_near, galm_stage_shake
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(129)
    "在雪白的秀发衬托之下，脸上的红晕愈发显眼。" id galm_d0129
    "没、没关系，我理解你的！要是被晓夜看到我在玩GAL而且还刚好是奇怪的画面，我也会尴尬得想哭着推开她跑出房间然后一夜不归的！" id galm_d0130
    "少女的表情出现了明显的波动。" id galm_d0131
    $ galm_stage_fade_begin(132)
    hide stage_img_28_bxy1h2
    show stage_img_29_bxy1g3 at char_center_near
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(132)
    "她的嘴巴微微张开一瞬便立马强行合上。原本害羞的样子突然消失得无影无踪，朝着我抛来锐利的目光。" id galm_d0132
    $ galm_stage_fade_begin(133)
    hide stage_img_29_bxy1g3
    show img_30_bxy1g1 at char_center_near
    hide stage_img_29_bxy1g3
    $ galm_clear_avatar_layer()
    show portrait_img_30_bxy1g1 as dialogue_avatar at avatar_bxy onlayer avatar
    $ galm_stage_fade_commit(133)
    voice audio.vBXY_1_8
    bai_xianyu "……" id galm_d0133
    "呜哇…生气了吗？" id galm_d0134
    $ galm_stage_fade_begin(135)
    hide img_30_bxy1g1
    show img_31_bxy2g3 at char_center_near, galm_stage_nod
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(135)
    "她一言不发地放下耳机，连屏幕也没有关就直接从我身旁离开。" id galm_d0135
    $ galm_stage_fade_begin(136)
    hide img_31_bxy2g3
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(136)
    "我有些尴尬地侧身让过。" id galm_d0136
    $ galm_stage_fade_begin(137)
    $ galm_bg_fade_begin(137, 'bg_qia2', 1)
    scene bg_qia2
    show img_32_mcl1a2 at char_center_mid
    $ galm_clear_avatar_layer()
    show portrait_img_32_mcl1a2 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(137)
    $ galm_bg_fade_commit()
    voice audio.vMCL_1_12
    mo_chuling "嗯？这就要走了吗，再待久些也没问题哦。" id galm_d0137
    $ galm_stage_fade_begin(138)
    hide img_32_mcl1a2
    show stage_img_29_bxy1g3 at char_center_mid, stage_bxy_mid_native_scale
    $ galm_clear_avatar_layer()
    show img_29_bxy1g3 as dialogue_avatar at avatar_bxy onlayer avatar
    $ galm_stage_fade_commit(138)
    voice audio.vBXY_1_9
    bai_xianyu "…" id galm_d0138
    $ galm_stage_fade_begin(139)
    hide stage_img_29_bxy1g3
    show img_33_bxy1b2 at char_center_mid, stage_bxy_mid_native_scale
    hide stage_img_29_bxy1g3
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(139)
    "白发少女依旧维持着锐利的目光，散发着生人勿近的气场。" id galm_d0139
    $ galm_stage_fade_begin(140)
    show img_33_bxy1b2 at char_center_mid, stage_bxy_mid_native_scale, galm_stage_nod
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(140)
    "轻微地点了点头后，就像上了发条的玩具一样走到门口。" id galm_d0140
    "或许是太着急着离开，少女打了一个踉跄。" id galm_d0141
    $ galm_stage_fade_begin(142)
    hide img_33_bxy1b2
    show stage_img_28_bxy1h2 at char_center_mid, stage_bxy_mid_native_scale, galm_stage_jump
    $ galm_clear_avatar_layer()
    show img_28_bxy1h2 as dialogue_avatar at avatar_bxy onlayer avatar
    $ galm_stage_fade_commit(142)
    voice audio.vBXY_1_10
    bai_xianyu "啊啊…！" id galm_d0142
    $ galm_stage_fade_begin(143)
    hide stage_img_28_bxy1h2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(143)
    "少女发出了和锐利目光完全不匹配的可爱的叫声。" id galm_d0143
    li_ming "……" id galm_d0144
    $ galm_stage_fade_begin(145)
    show stage_img_34_mcl1j2 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_34_mcl1j2 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(145)
    mo_chuling "……" id galm_d0145
    $ galm_stage_fade_begin(146)
    show img_35_bxy2i2 at char_center_near
    hide stage_img_34_mcl1j2
    $ galm_clear_avatar_layer()
    show portrait_img_35_bxy2i2 as dialogue_avatar at avatar_bxy onlayer avatar
    $ galm_stage_fade_commit(146)
    voice audio.vBXY_1_11
    bai_xianyu "……" id galm_d0146
    $ galm_fade_story_music(2)
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_begin(147)
    show img_35_bxy2i2 at char_center_near, galm_stage_move_out_right(0.3)
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(147)
    "少女用力推开玻璃门，不顾仍在下着的暴雨，撑开伞迈着小碎步离去。" id galm_d0147
    li_ming "……" id galm_d0148
    $ galm_stage_fade_begin(149)
    hide img_35_bxy2i2
    show img_9_mcl2j2 at char_center_near, stage_mcl_near_native_scale
    $ galm_play_story_music("07日常乐", audio.a_07rc, 1)
    $ galm_clear_avatar_layer()
    show portrait_img_9_mcl2j2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(149)
    voice audio.vMCL_1_13
    mo_chuling "啊哈哈…早知道不推荐她玩那个游戏了…" id galm_d0149
    li_ming "罪魁祸首原来是你哦！？" id galm_d0150
    $ galm_stage_fade_begin(151)
    hide img_9_mcl2j2
    show stage_img_36_mcl2l2 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_36_mcl2l2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(151)
    voice audio.vMCL_1_14
    mo_chuling "那个…那个是全年龄的呀，完全SAFE！" id galm_d0151
    $ galm_stage_fade_begin(152)
    hide stage_img_36_mcl2l2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(152)
    li_ming "一般来说不推荐在公共场合打开GAL吧！" id galm_d0152
    $ galm_bg_fade_begin(153, 'bg_qia2daq', 1)
    scene bg_qia2daq at bg_wide
    show img_3_heibian at frame
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "不对，这个地方倒是最适合的，突然出现的我才是例外。" id galm_d0153
    "想象一下在外面被不认识的店员强行推荐打开美少女游戏，提心吊胆地担心非健全画面糊脸的时候，发现身后站着不认识的家伙看着自己玩——" id galm_d0154
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    "埋了我吧。" id galm_d0155
    $ galm_dialog_fx_clear()
    $ galm_stage_fade_begin(156)
    $ galm_bg_fade_begin(156, 'bg_qia2', 1)
    scene bg_qia2
    hide img_3_heibian
    show stage_img_37_mcl1h2 at char_center_mid
    $ galm_clear_avatar_layer()
    show img_37_mcl1h2 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(156)
    $ galm_bg_fade_commit()
    voice audio.vMCL_1_15
    mo_chuling "因为在现实里遇到了也玩GALGAME的人嘛，真的很难得诶！肯定会想当场安利自己喜欢的游戏啦…" id galm_d0156
    li_ming "她经常来这边？" id galm_d0157
    $ galm_stage_fade_begin(158)
    $ galm_bg_fade_begin(158, 'bg_qia2da', 1)
    scene bg_qia2da at bg_wide
    hide stage_img_37_mcl1h2
    show img_12_mcl2c2 at char_center_near, stage_mcl_near_native_scale
    hide stage_img_37_mcl1h2
    $ galm_clear_avatar_layer()
    show portrait_img_12_mcl2c2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(158)
    $ galm_bg_fade_commit()
    voice audio.vMCL_1_16
    mo_chuling "嗯！最近时不时就会来玩，有时候一来就是一天呢。" id galm_d0158
    li_ming "安利…意思是你也碰这些东西咯？" id galm_d0159
    $ galm_stage_fade_begin(160)
    hide img_12_mcl2c2
    show stage_img_38_mcl2j1 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_38_mcl2j1 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(160)
    voice audio.audio_36
    mo_chuling "哼哼，那当然啦，不然就不会开这家店啦。" id galm_d0160
    "她自豪地挺起胸口。" id galm_d0161
    "真的假的啊，试着抛个梗过去吧。" id galm_d0162
    li_ming "…遇神揍神，逢妖踹妖。" id galm_d0163
    $ galm_stage_fade_begin(164)
    hide stage_img_38_mcl2j1
    show stage_img_39_mcl1n1 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_39_mcl1n1 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(164)
    voice audio.vMCL_1_17
    mo_chuling "剑甲之理，正在于此！" id galm_d0164
    li_ming "你还真接上了啊！？" id galm_d0165
    $ galm_stage_fade_begin(166)
    hide stage_img_39_mcl1n1
    show img_40_mcl1m1 at char_center_near, stage_mcl_near_native_scale
    hide stage_img_39_mcl1n1
    $ galm_clear_avatar_layer()
    show portrait_img_40_mcl1m1 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(166)
    voice audio.vMCL_1_18
    mo_chuling "那个游戏我超喜欢的啊！" id galm_d0166
    "她用右手挡住自己的眼睛，岔开中指和食指。" id galm_d0167
    $ galm_stage_fade_begin(168)
    hide img_40_mcl1m1
    show img_41_mcl2n2 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show portrait_img_41_mcl2n2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(168)
    voice audio.vMCL_1_19
    mo_chuling "这不是鹰熊的故事。" id galm_d0168
    $ galm_stage_fade_begin(169)
    hide img_41_mcl2n2
    show img_42_mcl1d2 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(169)
    "我没有忍住，和她一起笑出声来。" id galm_d0169
    li_ming "居然在这里遇到GAL高手了呢。" id galm_d0170
    $ galm_stage_fade_begin(171)
    hide img_42_mcl1d2
    show stage_img_43_mcl1n2 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_43_mcl1n2 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(171)
    voice audio.vMCL_1_20
    mo_chuling "不是啦不是啦。" id galm_d0171
    $ galm_stage_fade_begin(172)
    hide stage_img_43_mcl1n2
    show stage_img_44_mcl1m2 at char_center_near, stage_mcl_near_native_scale, galm_stage_jump
    $ galm_clear_avatar_layer()
    show img_44_mcl1m2 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(172)
    voice audio.vMCL_1_21
    mo_chuling "请叫我，嘎啦给木仙人！——开玩笑的。" id galm_d0172
    $ galm_stage_fade_begin(173)
    hide stage_img_44_mcl1m2
    $ galm_bg_fade_begin(173, 'bg_qia2', 1)
    scene bg_qia2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(173)
    $ galm_bg_fade_commit()
    li_ming "……" id galm_d0173
    "还是叫GAL高手吧。" id galm_d0174
    li_ming "居然是自己开的店…我还以为你只是普普通通来打工的呢。" id galm_d0175
    "明明看着像同龄人，就已经有这么强的能力了。" id galm_d0176
    $ galm_stage_fade_begin(177)
    $ galm_bg_fade_begin(177, 'bg_qia2da', 1)
    scene bg_qia2da at bg_wide
    show img_45_mcl2f1 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show portrait_img_45_mcl2f1 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(177)
    $ galm_bg_fade_commit()
    voice audio.vMCL_1_22
    mo_chuling "呜啊…！被发现了吗，其实我是打工战士的事实…！" id galm_d0177
    li_ming "你玩过的GAL也太多了吧！？" id galm_d0178
    $ galm_stage_fade_begin(179)
    hide img_45_mcl2f1
    show img_7_mcl2d2 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show portrait_img_7_mcl2d2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(179)
    voice audio.vMCL_1_23
    mo_chuling "你也很厉害啊！" id galm_d0179
    $ galm_stage_fade_begin(180)
    hide img_7_mcl2d2
    $ galm_bg_fade_begin(180, 'bg_qia2', 1)
    scene bg_qia2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(180)
    $ galm_bg_fade_commit()
    "话匣子一下子打开了！" id galm_d0180
    li_ming "喜欢哪个剧本家？" id galm_d0181
    $ galm_stage_fade_begin(182)
    $ galm_bg_fade_begin(182, 'bg_qia2daq', 1)
    scene bg_qia2daq at bg_wide
    show stage_img_46_mcl1d1 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_46_mcl1d1 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(182)
    $ galm_bg_fade_commit()
    voice audio.vMCL_1_24
    mo_chuling "和泉千夜哦。" id galm_d0182
    $ galm_stage_fade_begin(183)
    hide stage_img_46_mcl1d1
    $ galm_bg_fade_begin(183, 'bg_qia2', 1)
    scene bg_qia2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(183)
    $ galm_bg_fade_commit()
    li_ming "……" id galm_d0183
    "话匣子一下子闭上了！！" id galm_d0184
    $ galm_stage_fade_begin(185)
    show stage_img_47_mcl1l1 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_47_mcl1l1 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(185)
    voice audio.vMCL_1_25
    mo_chuling "啊、别做出那种表情嘛，他有好多作品其实都很不错的！无限轮舞曲写得超好啊。" id galm_d0185
    "他原来写过很优秀的剧情吗，没太了解过……我还以为都是……" id galm_d0186
    $ galm_stage_fade_begin(187)
    hide stage_img_47_mcl1l1
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(187)
    li_ming "啊哈哈…那个我有听过，但是画风太老了…" id galm_d0187
    $ galm_stage_fade_begin(188)
    show stage_img_36_mcl2l2 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_36_mcl2l2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(188)
    voice audio.vMCL_1_261
    mo_chuling "画风有点老没错啦，但是不要只看画风嘛！那个剧情…诶，就是，很！" id galm_d0188
    $ galm_stage_fade_begin(189)
    hide stage_img_36_mcl2l2
    show stage_img_48_mcl2i2 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_48_mcl2i2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(189)
    voice audio.vMCL_1_262
    mo_chuling "…啊，我和你说，你都不知道，就是非常…！\n呜诶——要怎么说啊，剧透一点就没法玩了——" id galm_d0189
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    li_ming "好的好的，我有机会就试试！" id galm_d0190
    $ galm_dialog_fx_clear()
    $ galm_stage_fade_begin(191)
    show img_15_cg1_1 at galm_cg_layout('img_15_cg1_1')
    hide stage_img_48_mcl2i2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(191)
    voice audio.a_1
    mo_chuling "那你喜欢哪一个剧本家啊？" id galm_d0191
    li_ming "欸，我的话……" id galm_d0192
    $ galm_clear_avatar_layer()
    menu (galm_index=193):
        "旧岛多" if not galm_choice_selected(193, 0):
            $ galm_record_choice(193, 0)
            pass
        "铜月" if not galm_choice_selected(193, 1):
            $ galm_record_choice(193, 1)
            jump sc_199
        "保不住闰" if not galm_choice_selected(193, 2):
            $ galm_record_choice(193, 2)
            jump sc_203
        "龟骑士006" if not galm_choice_selected(193, 3):
            $ galm_record_choice(193, 3)
            jump sc_211
        "马志淳" if not galm_choice_selected(193, 4):
            $ galm_record_choice(193, 4)
            jump sc_216
    hide img_15_cg1_1
    show img_17_cg1_4 at galm_cg_layout('img_17_cg1_4')
    $ galm_clear_avatar_layer()
    voice audio.a_2
    mo_chuling "这一位吗，暖人心田！" id galm_d0194
    li_ming "也有网友吐槽他小时候被女朋友甩了才写出了某部作品。" id galm_d0195
    li_ming "不过，文笔其实还是有挺多闪光点的。" id galm_d0196
    "应该吧！" id galm_d0197
    hide img_17_cg1_4
    show img_49_cg1_9 at galm_cg_layout('img_49_cg1_9')
    $ galm_clear_avatar_layer()
    voice audio.a_3
    mo_chuling "虽然能猜到结局是什么发展，但是还是很让人感动啊——" id galm_d0198
    jump sc_221

label sc_199:
    hide img_49_cg1_9
    show img_50_cg1_7 at galm_cg_layout('img_50_cg1_7')
    $ galm_clear_avatar_layer()
    voice audio.a_4
    mo_chuling "哦！我也喜欢这一位！" id galm_d0199
    hide img_50_cg1_7
    show img_51_cg1_17 at galm_cg_layout('img_51_cg1_17')
    $ galm_clear_avatar_layer()
    voice audio.a_5
    mo_chuling "他写的开头都很吸引人呢！" id galm_d0200
    li_ming "嗯，只要打开了就能玩下去，下限很高的作家！" id galm_d0201
    "就是每次都不小心把他的名字和某个知名人气画师搞混。" id galm_d0202
    jump sc_221

label sc_203:
    hide img_51_cg1_17
    show img_52_cg1_16 at galm_cg_layout('img_52_cg1_16')
    $ galm_clear_avatar_layer()
    voice audio.a_6
    mo_chuling "啊。" id galm_d0203
    li_ming "……" id galm_d0204
    "为什么我会选这个。" id galm_d0205
    hide img_52_cg1_16
    show img_53_cg1_15 at galm_cg_layout('img_53_cg1_15')
    $ galm_clear_avatar_layer()
    voice audio.a_7
    mo_chuling "嗯……嗯！很稳定的写手，对吧！" id galm_d0206
    li_ming "啊哈哈，对对对！" id galm_d0207
    "很稳定地让我打瞌睡那种。" id galm_d0208
    hide img_53_cg1_15
    show img_54_cg1_12 at galm_cg_layout('img_54_cg1_12')
    $ galm_clear_avatar_layer()
    voice audio.a_8
    mo_chuling "不过已经隐退了，有点可惜呢……" id galm_d0209
    "应、应该吧。" id galm_d0210
    jump sc_221

label sc_211:
    hide img_54_cg1_12
    show img_51_cg1_17 at galm_cg_layout('img_51_cg1_17')
    $ galm_clear_avatar_layer()
    voice audio.a_9
    mo_chuling "没有爱、就看不见！" id galm_d0211
    li_ming "其实我只看过动画版……" id galm_d0212
    hide img_51_cg1_17
    show img_49_cg1_9 at galm_cg_layout('img_49_cg1_9')
    $ galm_clear_avatar_layer()
    voice audio.a_10
    mo_chuling "呜啊！快去玩原作游戏啊！明明那么精彩！" id galm_d0213
    li_ming "好的好的！" id galm_d0214
    "个人风格的确很强烈呢……" id galm_d0215
    jump sc_221

label sc_216:
    hide img_49_cg1_9
    show img_55_cg1_5 at galm_cg_layout('img_55_cg1_5')
    $ galm_clear_avatar_layer()
    voice audio.a_11
    mo_chuling "又能写歌又能写故事，很厉害的人呢！" id galm_d0216
    li_ming "是的，老马写的歌我都很喜欢听。" id galm_d0217
    hide img_55_cg1_5
    show img_54_cg1_12 at galm_cg_layout('img_54_cg1_12')
    $ galm_clear_avatar_layer()
    voice audio.a_12
    mo_chuling "可惜不回来写旮旯了……" id galm_d0218
    li_ming "能在烧烤天堂里自由创作，对他和粉丝来说也是幸运吧。" id galm_d0219
    "老马！！回来吧老马！！" id galm_d0220

label sc_221:
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(221, 1, True, 'PPT')
    "" id galm_d0221 nointeract
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_begin(222, 'bg_qia2', 1)
    scene bg_qia2
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 221)
    "不知不觉间，雨势变小，天空逐渐放晴。" id galm_d0222
    li_ming "太…太强了…" id galm_d0223
    $ galm_stage_fade_begin(224)
    $ galm_bg_fade_begin(224, 'bg_qia2daq', 1)
    scene bg_qia2daq at bg_wide
    show img_32_mcl1a2 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show portrait_img_32_mcl1a2 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(224)
    $ galm_bg_fade_commit()
    voice audio.vMCL_1_27
    mo_chuling "唔诶？" id galm_d0224
    li_ming "作品阅历…说是专门写评测的我都信了。" id galm_d0225
    $ galm_stage_fade_begin(226)
    hide img_32_mcl1a2
    show img_42_mcl1d2 at char_center_near, stage_mcl_near_native_scale, galm_stage_sway
    $ galm_clear_avatar_layer()
    show portrait_img_42_mcl1d2 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(226)
    voice audio.vMCL_1_28
    mo_chuling "啊、嘿嘿嘿，过奖啦——" id galm_d0226
    $ galm_bg_fade_begin(227, 'bg_qia2da', 1)
    scene bg_qia2da at bg_wide
    show img_42_mcl1d2 at char_center_near, stage_mcl_near_native_scale
    show img_3_heibian at frame
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "莫楚玲的双手放在脸颊上，满脸得意的样子。" id galm_d0227
    $ galm_stage_fade_begin(228)
    hide img_42_mcl1d2
    $ galm_clear_avatar_layer()
    show bg_qia2da at galm_bg_pan_to(150, 0, 10), bg_wide
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(228)
    "跟她聊了各种嘎啦给木的话题，剧情、画师、声优等等，全都接下来了。" id galm_d0228
    "大部分时候说的还是我没了解过的东西。" id galm_d0229
    "毫无疑问，眼前的这个女孩，是顶级的GAL高手…！" id galm_d0230
    $ galm_bg_fade_begin(231, 'bg_qia2', 1)
    scene bg_qia2
    hide img_3_heibian
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    li_ming "哦、外面雨停了。" id galm_d0231
    $ galm_stage_fade_begin(232)
    $ galm_bg_fade_begin(232, 'bg_qia2daq', 1)
    scene bg_qia2daq at bg_wide
    show img_57_mcl2k4 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show portrait_img_57_mcl2k4 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(232)
    $ galm_bg_fade_commit()
    voice audio.vMCL_1_29
    mo_chuling "真的诶…你要走了？" id galm_d0232
    "她的声音还有些不舍。" id galm_d0233
    li_ming "嗯，妹妹应该快来接我了。" id galm_d0234
    $ galm_stage_fade_begin(235)
    hide img_57_mcl2k4
    show stage_img_58_mcl2k3 at char_center_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_58_mcl2k3 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(235)
    voice audio.vMCL_1_30
    mo_chuling "这样啊…" id galm_d0235
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(236, 1, True, 'PPT')
    "" id galm_d0236 nointeract
    $ galm_stage_fade_begin(237)
    show img_14_cg1_2 at galm_cg_layout('img_14_cg1_2')
    hide stage_img_58_mcl2k3
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(237)
    $ galm_ppt_finish(None, 236)
    "她停顿了一瞬，然后点点头，在柜台里站直身子。" id galm_d0237
    $ galm_clear_avatar_layer()
    voice audio.vMCL_1_31
    mo_chuling "谢谢惠顾~欢迎再来哦！" id galm_d0238
    li_ming "你这么一说，我还什么都没买…太过意不去了，我再——" id galm_d0239
    hide img_14_cg1_2
    show img_59_cg1_13 at galm_cg_layout('img_59_cg1_13')
    $ galm_clear_avatar_layer()
    voice audio.vMCL_1_32
    mo_chuling "哪有什么过意不去的，被我拉着说了这么多话，我才是有点担心被讨厌了呢。" id galm_d0240
    li_ming "很久没跟人聊这么多了，感觉不坏。" id galm_d0241
    "准备离去时，再次注意到了放在柜台旁的立牌。" id galm_d0242
    li_ming "雨也停了，那个立牌我顺便帮你摆回外边？" id galm_d0243
    hide img_59_cg1_13
    show img_60_cg1_6 at galm_cg_layout('img_60_cg1_6')
    $ galm_clear_avatar_layer()
    voice audio.vMCL_1_33
    mo_chuling "可以吗！谢谢你！" id galm_d0244
    hide img_60_cg1_6
    $ galm_bg_fade_begin(245, 'bg_qia2', 1)
    scene bg_qia2
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "看着这个女孩的笑脸，内心就有种想为她做些什么的念头。" id galm_d0245
    "这是什么魔法吗，展露出笑容就会让别人也跟着笑的魔法。" id galm_d0246
    li_ming "呼…" id galm_d0247
    "双手抱起了立牌。" id galm_d0248
    li_ming "……" id galm_d0249
    $ galm_stage_fade_begin(250)
    show img_8_lipai at scene_overlay_standee onlayer master
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(250)
    "不、不行，近距离一看真的好壮观…" id galm_d0250
    "突然间对帮忙摆立牌的提议感到了后悔。" id galm_d0251
    "要是被外面的人看见这幅模样，未免太羞耻了…莫楚玲平时这么做时根本不在意吗！？" id galm_d0252
    "可既然答应了的事还是好好做完吧。" id galm_d0253
    $ galm_stage_fade_begin(254)
    show img_61_mcl1l3 at char_center_mid
    hide img_8_lipai onlayer master
    $ galm_clear_avatar_layer()
    show portrait_img_61_mcl1l3 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(254)
    voice audio.vMCL_1_34
    mo_chuling "啊！等一下，那里有——" id galm_d0254
    $ galm_stage_fade_begin(255)
    hide img_61_mcl1l3
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(255)
    "在她喊出这句话的一瞬间，右脚下的摩擦力如同消失一般。" id galm_d0255
    li_ming "呜啊！！" id galm_d0256
    "糟…糟了！忘了店门口的瓷砖地上的雨水——" id galm_d0257
    "身体和立牌不受控制地往前倾倒。" id galm_d0258
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(259, 0.5, True, 'BlackScreen')
    $ galm_dialog_fx_trigger()
    li_ming "咕呃！" id galm_d0259
    $ galm_dialog_fx_clear()
    $ galm_bg_fade_begin(260, 'bg_qiaodi', 1)
    scene bg_qiaodi
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 259)
    "左手护住立牌的背面，右手抓住了柜台边缘，勉强没有摔在地上。" id galm_d0260
    $ galm_stage_fade_begin(261)
    show img_8_lipai at scene_overlay_standee onlayer master
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(261)
    "但维持了非常奇妙的姿势——单膝跪地着，像拥抱着公主一般单手环抱立牌，和靠在膝盖上的二次元美少女对视。" id galm_d0261
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    "脸都快凑一起了，简直像某种狂热的角色厨…！" id galm_d0262
    $ galm_dialog_fx_clear()
    $ galm_stage_fade_begin(263)
    hide img_8_lipai onlayer master
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(263)
    li_ming "太好了，立牌没弄湿…" id galm_d0263
    "姑且护住了，否则真没法交代。" id galm_d0264
    $ galm_fade_story_music(2)
    $ galm_clear_avatar_layer()
    voice audio.vMCL_1_35
    mo_chuling "那个不重要啦！你没有受伤吧…！？" id galm_d0265
    "莫楚玲急促的脚步声从柜台后传来。" id galm_d0266
    li_ming "没问题没问题，不用担心…" id galm_d0267
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_4
    xiaoye "老哥？" id galm_d0268
    $ galm_bg_fade_begin(269, 'bg_qiaodiq', 1)
    scene bg_qiaodiq
    $ galm_play_story_music("14搞怪1", audio.a_14gg1, 1)
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "……" id galm_d0269
    "诶呀…外面是还在下雨吗？" id galm_d0270
    "一定是的吧？" id galm_d0271
    "就是，把雨声错听成了认识的人的声音——这种事，对吧？" id galm_d0272
    "不然我今晚真的要睡觉踢被子了！！" id galm_d0273
    "我鼓起勇气抬头。" id galm_d0274
    $ galm_stage_fade_begin(275)
    $ galm_bg_fade_begin(275, 'bg_qia2', 1)
    scene bg_qia2
    show img_62_mm2j2 at char_center_mid
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(275)
    $ galm_bg_fade_commit()
    "妹妹晓夜呆呆地站在门口，就这么、一言不发地、看着我。" id galm_d0275
    "看着那个像是主动把脸凑到立牌上的我。" id galm_d0276
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    "和我抱着的二次元大雷美少女立牌。" id galm_d0277
    $ galm_dialog_fx_clear()
    li_ming "……" id galm_d0278
    $ galm_stage_fade_begin(279)
    show img_62_mm2j2 at char_center_mid, galm_stage_nod
    $ galm_clear_avatar_layer()
    show portrait_img_62_mm2j2 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(279)
    voice audio.vMM_1_5
    xiaoye "……" id galm_d0279
    li_ming "晓夜，你到了啊，我们回去吧，今晚吃什么？雨下得真大啊，鞋子没弄湿吧…" id galm_d0280
    "我缓缓起身，把立牌递给身边的莫楚玲。" id galm_d0281
    $ galm_stage_fade_begin(282)
    hide img_62_mm2j2
    show img_63_mcl2q1 at char_center_mid
    $ galm_clear_avatar_layer()
    show portrait_img_63_mcl2q1 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(282)
    voice audio.vMCL_1_36
    mo_chuling "……" id galm_d0282
    $ galm_stage_fade_begin(283)
    hide img_63_mcl2q1
    show img_62_mm2j2 at char_center_mid
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(283)
    li_ming "……" id galm_d0283
    $ galm_stage_fade_begin(284)
    hide img_62_mm2j2
    show stage_img_64_mm1j3 at char_center_mid
    $ galm_clear_avatar_layer()
    show img_64_mm1j3 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(284)
    xiaoye "……" id galm_d0284
    $ galm_stage_fade_begin(285)
    $ galm_bg_fade_begin(285, 'bg_qia2da', 1)
    scene bg_qia2da at bg_wide
    hide stage_img_64_mm1j3
    show img_65_mm1i2 at char_center_near
    voice audio.vMM_1_6
    hide stage_img_64_mm1j3
    $ galm_clear_avatar_layer()
    show portrait_img_65_mm1i2 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_dialog_fx_trigger()
    $ galm_stage_fade_commit(285)
    $ galm_bg_fade_commit()
    xiaoye "笨、笨蛋老哥！！你、你在别人店里干了什么啊！？居然在外面做这种事…！快和人家道歉…！" id galm_d0285
    $ galm_dialog_fx_clear()
    $ galm_stage_fade_begin(286)
    show img_65_mm1i2 at char_center_near, galm_stage_shake
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(286)
    "晓夜的脸红到了耳根，双手扒拉在我的肩上，把我转向莫楚玲。" id galm_d0286
    $ galm_stage_fade_begin(287)
    hide img_65_mm1i2
    show img_61_mcl1l3 at char_center_mid
    $ galm_clear_avatar_layer()
    show portrait_img_61_mcl1l3 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(287)
    voice audio.vMCL_1_37
    mo_chuling "啊、不、不是这样的，刚才是帮我搬立牌的时候滑了一跤，对不起！" id galm_d0287
    $ galm_stage_fade_begin(288)
    hide img_61_mcl1l3
    show img_66_mm1f2 at char_center_mid
    $ galm_clear_avatar_layer()
    show portrait_img_66_mm1f2 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(288)
    voice audio.vMM_1_7
    xiaoye "我家老哥做了这种事情，真的对不起！" id galm_d0288
    $ galm_stage_fade_begin(289)
    hide img_66_mm1f2
    show stage_img_67_mm2l1 at char_center_mid
    $ galm_clear_avatar_layer()
    show img_67_mm2l1 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(289)
    voice audio.vMM_1_8
    xiaoye "…诶？" id galm_d0289
    li_ming "都说了嘛…" id galm_d0290
    $ galm_fade_story_music(2)
    $ galm_stage_fade_begin(291)
    hide stage_img_67_mm2l1
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(291)
    "误会倒是立刻解除了。" id galm_d0291
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(292, 1, True, 'PPT')
    "" id galm_d0292 nointeract
    $ galm_stage_fade_begin(293)
    $ galm_bg_fade_begin(293, 'bg_qia2da', 1)
    scene bg_qia2da at bg_wide
    show img_68_mm1k2h at char_center_near
    $ galm_play_story_music("10欢快", audio.audio_77, 1)
    $ galm_clear_avatar_layer()
    show portrait_img_68_mm1k2h as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(293)
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(xiaoye, 292)
    voice audio.vMM_1_9
    xiaoye "……" id galm_d0293
    $ galm_stage_fade_begin(294)
    hide img_68_mm1k2h
    show stage_img_69_mm1k3 at char_center_near
    $ galm_clear_avatar_layer()
    show img_69_mm1k3 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(294)
    voice audio.vMM_1_10
    xiaoye "抱歉，刚才一时心急、所以…" id galm_d0294
    li_ming "没事，换位思考一下，我看到你抱着立牌这么干，一样会大脑短路的。" id galm_d0295
    $ galm_stage_fade_begin(296)
    hide stage_img_69_mm1k3
    show img_62_mm2j2 at char_center_near
    hide stage_img_69_mm1k3
    $ galm_clear_avatar_layer()
    show portrait_img_62_mm2j2 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(296)
    voice audio.vMM_1_11
    xiaoye "我才不会做这种事情啊！？" id galm_d0296
    li_ming "……" id galm_d0297
    $ galm_stage_fade_begin(298)
    hide img_62_mm2j2
    voice audio.vMM_1_12
    show stage_img_70_mm2l2 at char_center_near
    $ galm_clear_avatar_layer()
    show img_70_mm2l2 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_dialog_fx_trigger()
    $ galm_stage_fade_commit(298)
    xiaoye "别想象啊！？" id galm_d0298
    $ galm_dialog_fx_clear()
    $ galm_stage_fade_begin(299)
    show img_32_mcl1a2 at char_left_near, stage_mcl_near_native_scale
    show stage_img_70_mm2l2 at char_right_near
    $ galm_clear_avatar_layer()
    show portrait_img_32_mcl1a2 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(299)
    voice audio.vMCL_1_38
    mo_chuling "这位是、你的妹妹吗？" id galm_d0299
    $ galm_stage_fade_begin(300)
    show stage_img_70_mm2l2 at char_right_near
    show img_32_mcl1a2 at char_left_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(300)
    li_ming "嗯，是的，晓夜、来打声招呼吧？" id galm_d0300
    $ galm_stage_fade_begin(301)
    hide stage_img_70_mm2l2
    show stage_img_71_mm2b1 at char_right_near
    show img_32_mcl1a2 at char_left_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_71_mm2b1 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(301)
    xiaoye "……" id galm_d0301
    $ galm_stage_fade_begin(302)
    show img_32_mcl1a2 at char_left_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    show img_69_mm1k3 as dialogue_avatar at avatar_mm1 onlayer avatar
    hide stage_img_71_mm2b1
    show stage_img_69_mm1k3 as stage_img_71_mm2b1 at char_right_near, galm_stage_nod
    $ galm_stage_fade_commit(302)
    voice audio.vMM_1_13
    xiaoye "…刚才我有些太激动了，让你见笑了，实在不好意思。" id galm_d0302
    $ galm_stage_fade_begin(303)
    hide img_32_mcl1a2
    show img_72_mcl2e2 at char_left_near, stage_mcl_near_native_scale
    hide stage_img_71_mm2b1
    show stage_img_69_mm1k3 at char_right_near
    $ galm_clear_avatar_layer()
    show portrait_img_72_mcl2e2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(303)
    voice audio.vMCL_1_39
    mo_chuling "没没没，是我没有提醒你的哥哥地板很滑，我也很抱歉！" id galm_d0303
    $ galm_stage_fade_begin(304)
    show stage_img_69_mm1k3 at char_right_near
    show img_72_mcl2e2 at char_left_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(304)
    "两个人莫名其妙地相互鞠躬道歉，真是奇妙的场面。" id galm_d0304
    $ galm_stage_fade_begin(305)
    show stage_img_69_mm1k3 at char_right_near
    show img_72_mcl2e2 at char_left_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(305)
    li_ming "那么、我们就先走了，打扰得太久了呢。" id galm_d0305
    $ galm_stage_fade_begin(306)
    hide stage_img_69_mm1k3
    show img_73_mm2a1 at char_right_near
    hide img_72_mcl2e2
    show stage_img_74_mcl1c1 at char_left_near, stage_mcl_near_native_scale
    hide stage_img_69_mm1k3
    $ galm_clear_avatar_layer()
    show img_74_mcl1c1 as dialogue_avatar at avatar_mcl1 onlayer avatar
    $ galm_stage_fade_commit(306)
    voice audio.vMCL_1_40
    mo_chuling "对了，有个东西想请你收下！" id galm_d0306
    $ galm_stage_fade_begin(307)
    hide img_73_mm2a1
    show img_75_mm2a2 at char_right_near
    hide stage_img_74_mcl1c1
    show stage_img_46_mcl1d1 at char_left_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(307)
    "她蹦蹦跳跳地跑回店里，从柜台后拿出小物件，又蹦蹦跳跳地跑出来。" id galm_d0307
    $ galm_stage_fade_begin(308)
    show img_75_mm2a2 at char_right_near
    show stage_img_46_mcl1d1 at char_left_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(308)
    "那是两个钥匙扣，上面印着立牌角色的Q版形象。" id galm_d0308
    $ galm_stage_fade_begin(309)
    hide img_75_mm2a2
    hide stage_img_46_mcl1d1
    show stage_img_77_mcl2d1 at char_left_near, stage_mcl_near_native_scale
    show stage_img_76_mm2c1 at char_right_near
    $ galm_clear_avatar_layer()
    show img_77_mcl2d1 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(309)
    voice audio.vMCL_1_41
    mo_chuling "基本上、来这边玩的人都能拿到哦。" id galm_d0309
    $ galm_stage_fade_begin(310)
    show stage_img_76_mm2c1 at char_right_near
    show stage_img_77_mcl2d1 at char_left_near, stage_mcl_near_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(310)
    li_ming "哦哦，很可爱诶。" id galm_d0310
    $ galm_stage_fade_begin(311)
    hide stage_img_76_mm2c1
    show img_78_mm2d1 at char_right_near
    hide stage_img_76_mm2c1
    hide stage_img_77_mcl2d1
    show img_7_mcl2d2 at char_left_near, stage_mcl_near_native_scale
    hide stage_img_77_mcl2d1
    $ galm_clear_avatar_layer()
    show portrait_img_7_mcl2d2 as dialogue_avatar at avatar_mcl2 onlayer avatar
    $ galm_stage_fade_commit(311)
    voice audio.vMCL_1_42
    mo_chuling "嘿嘿，对吧对吧~是看板娘哦！" id galm_d0311
    $ galm_stage_fade_begin(312)
    hide img_78_mm2d1
    hide img_7_mcl2d2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(312)
    "收下钥匙扣后，我们相互道别。" id galm_d0312
    $ galm_fade_story_music(2)
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(313, 0.5, True, 'BlackScreen')
    "……" id galm_d0313
    $ galm_bg_fade_begin(314, 'bg_tianwan', 1)
    scene bg_tianwan at bg_standard_native_1302083
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 313)
    "……" id galm_d0314
    "在出租车上，我回想着莫楚玲最后对我说的话。" id galm_d0315
    "——这里平时几乎没有客人呢，如果你还能再来玩的话，我会很开心的。" id galm_d0316
    "她笑着如此说道。" id galm_d0317
    "但是，那个笑容之下，似乎藏着几分难以察觉的落寞。" id galm_d0318
    "离开掐搂之家前，最后留在眼前的画面，是孤零零站在柜台后的莫楚玲。" id galm_d0319
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(320, 1, True, 'PPT')
    "" id galm_d0320 nointeract
    $ galm_bg_fade_begin(321, 'bg_wo5', 1)
    scene bg_wo5
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 320)
    "因为还没有入手厨具，便和晓夜在外面吃完了晚餐。回来时天已经完全黑了。" id galm_d0321
    li_ming "今晚打算住下来吗？" id galm_d0322
    $ galm_stage_fade_begin(323)
    show stage_img_79_mm1c1 at char_center_mid
    $ galm_play_story_music("04妹妹", audio.a_04mm, 1)
    $ galm_clear_avatar_layer()
    show img_79_mm1c1 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(323)
    voice audio.vMM_1_14
    xiaoye "嗯，一开始就是这么想的。" id galm_d0323
    li_ming "和那边说过了？" id galm_d0324
    $ galm_stage_fade_begin(325)
    hide stage_img_79_mm1c1
    show stage_img_80_mm2k3 at char_center_mid
    $ galm_clear_avatar_layer()
    show img_80_mm2k3 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(325)
    voice audio.vMM_1_15
    xiaoye "妈妈好像有点不太高兴呢，主要是因为老哥几乎没有回来过，偶尔也回去看看嘛？" id galm_d0325
    li_ming "……" id galm_d0326
    li_ming "…以后，有机会的话吧。" id galm_d0327
    $ galm_stage_fade_begin(328)
    hide stage_img_80_mm2k3
    show stage_img_81_mm1b2 at char_center_mid
    $ galm_clear_avatar_layer()
    show img_81_mm1b2 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(328)
    voice audio.vMM_1_16
    xiaoye "明明看起来天天都很闲？" id galm_d0328
    li_ming "那是…单纯不想回去。" id galm_d0329
    $ galm_stage_fade_begin(330)
    hide stage_img_81_mm1b2
    show stage_img_82_mm2k4 at char_center_mid
    $ galm_clear_avatar_layer()
    show img_82_mm2k4 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(330)
    voice audio.vMM_1_17
    xiaoye "每次这么问你都说不想回家，这么…讨厌那里吗？" id galm_d0330
    $ galm_stage_fade_begin(331)
    $ galm_bg_fade_begin(331, 'bg_wo5daq', 1)
    scene bg_wo5daq at bg_wide
    show img_3_heibian at frame
    hide stage_img_82_mm2k4
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(331)
    $ galm_bg_fade_commit()
    "我没有立刻回答。" id galm_d0331
    "与其说是讨厌，不如说是毫无感觉。" id galm_d0332
    "是的，没有喜欢、没有厌恶，只是——对那里没有任何感觉。" id galm_d0333
    "尽管内心深处是在感谢着他们，但距离感始终无法消掉。" id galm_d0334
    "毕竟，晓夜口中的那个家里，并没有我真正的父母。" id galm_d0335
    $ galm_stage_fade_begin(336)
    $ galm_bg_fade_begin(336, 'bg_wo5da', 1)
    scene bg_wo5da at bg_wide
    hide img_3_heibian
    show stage_img_80_mm2k3 at char_center_near
    $ galm_clear_avatar_layer()
    show img_80_mm2k3 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(336)
    $ galm_bg_fade_commit()
    voice audio.vMM_1_18
    xiaoye "是因为，我上大学之后、也不住在家里的缘故吗？" id galm_d0336
    "见许久未回答，晓夜侧着头悄悄地看着我的眼睛问道。" id galm_d0337
    "果然，不管过了多久，当年和她结下的约定依旧记得。" id galm_d0338
    "相互成为——对方容身之处的约定。" id galm_d0339
    li_ming "别想太多啦，我怎么会讨厌家人呢？" id galm_d0340
    $ galm_stage_fade_begin(341)
    hide stage_img_80_mm2k3
    show stage_img_69_mm1k3 at char_center_near
    $ galm_clear_avatar_layer()
    show img_69_mm1k3 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(341)
    xiaoye "……" id galm_d0341
    "晓夜看着还想继续说些什么，动了动嘴唇，最终没有发出声音。" id galm_d0342
    "为了转移这个沉闷的话题，我从抽屉中拿出一条崭新的钥匙。" id galm_d0343
    li_ming "这个是昨天刚配的。以后，要是想来这边的话，不用提前跟我说，直接过来就好。" id galm_d0344
    $ galm_stage_fade_begin(345)
    hide stage_img_69_mm1k3
    show img_75_mm2a2 at char_center_near
    hide stage_img_69_mm1k3
    $ galm_clear_avatar_layer()
    show portrait_img_75_mm2a2 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(345)
    voice audio.vMM_1_19
    xiaoye "诶，可以吗？" id galm_d0345
    li_ming "只有我一个人在这里，有时候会觉得太过安静了。" id galm_d0346
    $ galm_stage_fade_begin(347)
    hide img_75_mm2a2
    show stage_img_83_mm2n4 at char_center_near
    $ galm_clear_avatar_layer()
    show img_83_mm2n4 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(347)
    voice audio.vMM_1_20
    xiaoye "我是说不怕哪天我突然打开门发现老哥在看奇怪的东西吗？" id galm_d0347
    li_ming "不会看啊！？别在这种奇怪的地方为我着想啊！？" id galm_d0348
    $ galm_stage_fade_begin(349)
    hide stage_img_83_mm2n4
    show img_84_mm1d2 at char_center_near
    hide stage_img_83_mm2n4
    $ galm_clear_avatar_layer()
    show portrait_img_84_mm1d2 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(349)
    voice audio.vMM_1_21
    xiaoye "呵呵…开玩笑的。谢谢老哥啦。" id galm_d0349
    $ galm_stage_fade_begin(350)
    hide img_84_mm1d2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(350)
    "她微笑着，像是揣着什么宝贵的东西一样，轻轻地放进了自己的包里。" id galm_d0350
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(351, 1, True, 'PPT')
    "" id galm_d0351 nointeract
    $ galm_bg_fade_begin(352, 'bg_wo5', 1)
    scene bg_wo5
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 351)
    "和晓夜在地板上铺好了被褥。" id galm_d0352
    "虽然几次说了让她睡床上，我躺地上就可以，但说什么也没答应。" id galm_d0353
    li_ming "呼…就先摆成这样吧。" id galm_d0354
    "从刚才开始就跃跃欲试的晓夜马上扑进被窝。" id galm_d0355
    "其实我也很想这么做，铺在地上的被子不知为何比床铺还要吸引人。" id galm_d0356
    $ galm_stage_fade_begin(357)
    $ galm_bg_fade_begin(357, 'bg_wo5da', 1)
    scene bg_wo5da at bg_wide
    show img_85_mm2m3 at char_center_near, galm_stage_jump
    $ galm_clear_avatar_layer()
    show portrait_img_85_mm2m3 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(357)
    $ galm_bg_fade_commit()
    voice audio.vMM_1_22
    xiaoye "一躺下来就完全不想动了…呼哇…好舒服的枕头…" id galm_d0357
    li_ming "还没洗澡呢，别等下直接睡着了。" id galm_d0358
    $ galm_stage_fade_begin(359)
    hide img_85_mm2m3
    show stage_img_82_mm2k4 at char_center_near
    $ galm_clear_avatar_layer()
    show img_82_mm2k4 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(359)
    voice audio.vMM_1_23
    xiaoye "可是今天真的很累了嘛——" id galm_d0359
    "她毫无顾忌地上下摆动脚丫子，拍打在被子上。" id galm_d0360
    li_ming "…可别被其他人看到你这种样子。" id galm_d0361
    $ galm_stage_fade_begin(362)
    hide stage_img_82_mm2k4
    show img_86_mm1k4 at char_center_near
    hide stage_img_82_mm2k4
    $ galm_clear_avatar_layer()
    show portrait_img_86_mm1k4 as dialogue_avatar at avatar_mm1 onlayer avatar
    show img_86_mm1k4 at char_center_near, galm_stage_sway
    $ galm_stage_fade_commit(362)
    voice audio.vMM_1_24
    xiaoye "又没有别人在嘛……" id galm_d0362
    "说着就闭上了眼睛。" id galm_d0363
    $ galm_stage_fade_begin(364)
    hide img_86_mm1k4
    show img_78_mm2d1 at char_center_near
    $ galm_clear_avatar_layer()
    show portrait_img_78_mm2d1 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(364)
    voice audio.vMM_1_25
    xiaoye "嘶呀~" id galm_d0364
    li_ming "真的马上睡着了！？起来了起来了，先去洗澡。" id galm_d0365
    $ galm_stage_fade_begin(366)
    hide img_78_mm2d1
    show img_87_mm2k1 at char_center_near
    $ galm_clear_avatar_layer()
    show portrait_img_87_mm2k1 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(366)
    voice audio.vMM_1_26
    xiaoye "诶~好困的啊…" id galm_d0366
    li_ming "再不起来我要挠你痒痒了。" id galm_d0367
    $ galm_stage_fade_begin(368)
    hide img_87_mm2k1
    show stage_img_88_mm1g3 at char_center_near
    $ galm_clear_avatar_layer()
    show img_88_mm1g3 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(368)
    voice audio.vMM_1_27
    xiaoye "……那我挠回去。" id galm_d0368
    $ galm_stage_fade_begin(369)
    hide stage_img_88_mm1g3
    show stage_img_89_mm1m1 at char_center_near
    $ galm_clear_avatar_layer()
    show img_89_mm1m1 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(369)
    voice audio.vMM_1_28
    xiaoye "咯哩咯哩咯哩~" id galm_d0369
    li_ming "呜、呜啊，别、别挠了！" id galm_d0370
    $ galm_stage_fade_begin(371)
    $ galm_bg_fade_begin(371, 'bg_wo5', 1)
    scene bg_wo5
    hide stage_img_89_mm1m1
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(371)
    $ galm_bg_fade_commit()
    "废了好大的劲才成功把晓夜推进浴室。" id galm_d0371
    "小时候也是这样，一碰到床或者沙发就跟变了个人一样，这种时候除非等她休息够，不然都很难拉起来。" id galm_d0372
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(373, 1, True, 'PPT')
    "" id galm_d0373 nointeract
    $ galm_bg_fade_begin(374, 'bg_wo4', 1)
    scene bg_wo4
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 373)
    "轮到我洗完澡出来时，晓夜已经安安静静地躺在被褥里了。" id galm_d0374
    "在这么冷的地板上睡真的能睡好吗……实在心疼。" id galm_d0375
    "我悄悄关上灯，准备上床。" id galm_d0376
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_begin(377, 'bg_wo3', 1)
    scene bg_wo3
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "" id galm_d0377
    $ galm_stage_fade_begin(378)
    $ galm_bg_fade_begin(378, 'bg_wo3daq', 1)
    scene bg_wo3daq at bg_wide
    show img_90_mm2b2 at char_center_near
    $ galm_clear_avatar_layer()
    show portrait_img_90_mm2b2 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(378)
    $ galm_bg_fade_commit()
    voice audio.vMM_1_29
    xiaoye "……老哥？" id galm_d0378
    li_ming "吵醒你了？抱歉，睡觉吧。" id galm_d0379
    $ galm_stage_fade_begin(380)
    hide img_90_mm2b2
    show stage_img_71_mm2b1 at char_center_near
    $ galm_clear_avatar_layer()
    show img_71_mm2b1 as dialogue_avatar at avatar_mm2 onlayer avatar
    $ galm_stage_fade_commit(380)
    voice audio.vMM_1_30
    xiaoye "…嗯。" id galm_d0380
    li_ming "地板不会冷吗？" id galm_d0381
    $ galm_stage_fade_begin(382)
    hide stage_img_71_mm2b1
    show img_91_mm1e1 at char_center_near
    hide stage_img_71_mm2b1
    $ galm_clear_avatar_layer()
    show portrait_img_91_mm1e1 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(382)
    voice audio.vMM_1_31
    xiaoye "…不会的…" id galm_d0382
    "我不由得苦笑，伸手揉了揉她的小脑袋。" id galm_d0383
    li_ming "那就晚安了。" id galm_d0384
    $ galm_stage_fade_begin(385)
    hide img_91_mm1e1
    show stage_img_92_mm1d1 at char_center_near
    $ galm_clear_avatar_layer()
    show img_92_mm1d1 as dialogue_avatar at avatar_mm1 onlayer avatar
    $ galm_stage_fade_commit(385)
    voice audio.vMM_1_32
    xiaoye "嗯…" id galm_d0385
    $ galm_stage_fade_begin(386)
    hide stage_img_92_mm1d1
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(386)
    "我关掉灯，钻进床上的被窝。" id galm_d0386
    xiaoye "……" id galm_d0387
    "寂静的房间里，能清楚地听见晓夜平静的呼吸声。" id galm_d0388
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(389, 1, True, 'PPT')
    "" id galm_d0389 nointeract
    show img_93_cg2_1 at galm_cg_layout('img_93_cg2_1')
    $ galm_clear_avatar_layer()
    $ galm_ppt_finish(xiaoye, 389)
    voice audio.vMM_1_33
    xiaoye "好久没有在一个房间睡过了呢…" id galm_d0390
    li_ming "那都小学的事了吧，也太久了。" id galm_d0391
    hide img_93_cg2_1
    show img_94_cg2_2 at galm_cg_layout('img_94_cg2_2')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_34
    xiaoye "呵呵，我其实、很怀念那个时候呢。" id galm_d0392
    li_ming "……" id galm_d0393
    "十多年前，第一次遇见晓夜的时候吗……" id galm_d0394
    li_ming "我记得有次家里停电了，又只有我们两个在家，你晚上直接跑来我这边睡呢。" id galm_d0395
    hide img_94_cg2_2
    show img_95_cg2_13 at galm_cg_layout('img_95_cg2_13')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_35
    xiaoye "当时还小，很正常吧？" id galm_d0396
    li_ming "然后根本睡不着，还把被子踢来踢去。" id galm_d0397
    li_ming "早上起来发现我被你踹到墙角了，胸口还被你的脚压着。" id galm_d0398
    hide img_95_cg2_13
    show img_96_cg2_6 at galm_cg_layout('img_96_cg2_6')
    $ galm_clear_avatar_layer()
    voice audio.audio_111
    xiaoye "唔…唔呃…不要提那个了。我现在…睡相没有那么差了。" id galm_d0399
    li_ming "说不准喔？明天早上就知道了。" id galm_d0400
    "我向另外一边侧身，准备合上双眼。" id galm_d0401
    hide img_96_cg2_6
    show img_97_cg2_10 at galm_cg_layout('img_97_cg2_10')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_36
    xiaoye "老…老哥，再稍微聊一下嘛。" id galm_d0402
    "又把身子转回去。" id galm_d0403
    li_ming "这么多话，睡不着了？" id galm_d0404
    hide img_97_cg2_10
    show img_98_cg2_12 at galm_cg_layout('img_98_cg2_12')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_37
    xiaoye "…原本其实快睡着了的，被老哥吵醒了。" id galm_d0405
    li_ming "抱歉，我刚才已经尽量很小声了。" id galm_d0406
    hide img_98_cg2_12
    show img_93_cg2_1 at galm_cg_layout('img_93_cg2_1')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_38
    xiaoye "嗯…我知道的，看到老哥蹑手蹑脚的样子了，呵呵。" id galm_d0407
    li_ming "别说的我准备干什么坏事一样。" id galm_d0408
    hide img_93_cg2_1
    show img_99_cg2_3 at galm_cg_layout('img_99_cg2_3')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_39
    xiaoye "要不，再试试小时候睡不着的时候玩的那个游戏？" id galm_d0409
    li_ming "哦~在手掌上写字，猜写了什么的？" id galm_d0410
    hide img_99_cg2_3
    show img_93_cg2_1 at galm_cg_layout('img_93_cg2_1')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_40
    xiaoye "嗯，每次玩这个都能睡着，不觉得很神奇吗？" id galm_d0411
    li_ming "你这不睡地板上吗，我得把手垂下去，好累的。" id galm_d0412
    hide img_93_cg2_1
    show img_100_cg2_9 at galm_cg_layout('img_100_cg2_9')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_41
    xiaoye "就来一次，好吗？" id galm_d0413
    li_ming "好好，都听你的。" id galm_d0414
    "我苦笑着把手从床边垂下去，碰到了晓夜的手掌。" id galm_d0415
    "伸出手指，在她细腻的掌间轻轻滑动着。" id galm_d0416
    "竖、撇、捺、竖、横、横、半圆……" id galm_d0417
    "久违的记忆在脑海中苏醒，当初也是这样在同一个被窝里和晓夜度过无人的夜晚。" id galm_d0418
    hide img_100_cg2_9
    show img_97_cg2_10 at galm_cg_layout('img_97_cg2_10')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_42
    xiaoye "呜、呜啊，好痒…你写了什么？" id galm_d0419
    li_ming "KFC。" id galm_d0420
    hide img_97_cg2_10
    show img_96_cg2_6 at galm_cg_layout('img_96_cg2_6')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_43
    xiaoye "为什么是KFC啊…" id galm_d0421
    li_ming "被KFC星人附体了，啊——啊啊——" id galm_d0422
    hide img_96_cg2_6
    show img_101_cg2_7 at galm_cg_layout('img_101_cg2_7')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_44
    xiaoye "唔呃…笨蛋老哥…这回轮到我了。" id galm_d0423
    hide img_101_cg2_7
    show img_93_cg2_1 at galm_cg_layout('img_93_cg2_1')
    "纤细的手指触碰到了皮肤，轻轻搔动。" id galm_d0424
    "明明触感来源于手掌，但却有种酥麻的感觉从心底出现。" id galm_d0425
    "虽然是有些痒，但并不讨厌，甚至渐渐放松了下来。" id galm_d0426
    "横、竖、横、竖、横……" id galm_d0427
    "好多笔画，写了什么呢……" id galm_d0428
    "困意逐渐涌上，晓夜究竟写了什么我也没有去想。" id galm_d0429
    hide img_93_cg2_1
    show img_102_cg2_11 at galm_cg_layout('img_102_cg2_11')
    $ galm_clear_avatar_layer()
    xiaoye "……" id galm_d0430
    hide img_102_cg2_11
    show img_97_cg2_10 at galm_cg_layout('img_97_cg2_10')
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_45
    xiaoye "哥哥…偶尔…也回去一下吧…" id galm_d0431
    li_ming "……" id galm_d0432
    $ galm_clear_avatar_layer()
    voice audio.vMM_1_46
    xiaoye "他们一定…还爱着哥哥的…" id galm_d0433
    "如同梦呓般的语调。" id galm_d0434
    "我没有回答晓夜，在轻柔的触感中渐渐沉睡。" id galm_d0435
    $ galm_ppt_begin(436, 0.5, True, 'BlackScreen')
    hide img_97_cg2_10
    "…" id galm_d0436
    $ galm_fade_story_music(2)
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_begin(437, 'bg_tianzao', 1)
    scene bg_tianzao at bg_standard_native_1302762
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 436)
    "……" id galm_d0437
    $ galm_bg_fade_begin(438, 'bg_5367_1', 1)
    scene bg_5367_1
    show img_103_rili2 at calendar_top_right onlayer overlay
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    "……为什么晓夜盖的被子会飞到我的床上。" id galm_d0438
    "被踢飞的吗！？好可怕的睡相！" id galm_d0439
    "" id galm_d0440
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(441, 1, False, 'PPT')
    $ galm_bg_fade_begin(441, 'bg_tianzao', 1)
    scene bg_tianzao at bg_standard_native_1302762
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 441)
    "……" id galm_d0441
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_begin(442, 'bg_jie', 1)
    scene bg_jie at bg_standard_native
    $ galm_bg_fade_commit()
    "" id galm_d0442
    li_ming "呼啊…" id galm_d0443
    "这应该是今天早上的第三个哈欠。" id galm_d0444
    $ galm_clear_avatar_layer()
    voice audio.vHXC_2_1
    han_xiaocheng "黎铭、熬夜了吗？" id galm_d0445
    show img_104_cg3_1da1 at galm_cg_layout('img_104_cg3_1da1')
    $ galm_play_story_music("17日常现代", audio.audio_124, 1)
    "" id galm_d0446
    hide img_104_cg3_1da1
    show img_105_cg3_1da2 at galm_cg_layout('img_105_cg3_1da2')
    "" id galm_d0447
    hide img_105_cg3_1da2
    show img_106_cg3_1 at galm_cg_layout('img_106_cg3_1')
    "" id galm_d0448
    "慵懒的声音从身边传来。" id galm_d0449
    "声音的主人，是坐在一旁的双马尾少女。" id galm_d0450
    li_ming "…没有，只是因为周六也要来上课很没劲。" id galm_d0451
    "最让人不爽的是仅仅前三节有课，为什么不放到周一周五呢，偏偏还是早八。" id galm_d0452
    "韩小澄看着我歪了歪脑袋。" id galm_d0453
    hide img_106_cg3_1
    show img_107_cg3_3 at galm_cg_layout('img_107_cg3_3')
    "她没有追问，然后，和往常一样拿出平板。" id galm_d0454
    "不过，那个平板并不是用来上课做笔记的。" id galm_d0455
    li_ming "又打算画画了？" id galm_d0456
    hide img_107_cg3_3
    show img_106_cg3_1 at galm_cg_layout('img_106_cg3_1')
    $ galm_clear_avatar_layer()
    voice audio.vHXC_2_2
    han_xiaocheng "嗯，拜托了。" id galm_d0457
    li_ming "小心点啊，今天那个老头很严格的。" id galm_d0458
    hide img_106_cg3_1
    show img_108_cg3_9 at galm_cg_layout('img_108_cg3_9')
    $ galm_clear_avatar_layer()
    voice audio.vHXC_2_3
    han_xiaocheng "黎铭在的话…就不用担心。" id galm_d0459
    li_ming "……" id galm_d0460
    "明明就有过一次差点被发现的经历。" id galm_d0461
    "我无奈地坐直身子，尽可能把她挡住，顺便和其他同学隔开来。" id galm_d0462
    "帮韩小澄上课打掩护——这个习惯已经持续了两个多月。" id galm_d0463
    hide img_108_cg3_9
    "最初遇到韩小澄，也是类似的情况。" id galm_d0464
    $ galm_clear_avatar_layer()
    $ galm_ppt_begin(465, 1, True, 'PPT')
    "" id galm_d0465 nointeract
    $ galm_clear_avatar_layer()
    $ galm_bg_fade_begin(466, 'bg_jiedaq', 1)
    scene bg_jiedaq at galm_bg_native_bg_jiedaq
    $ galm_bg_fade_commit()
    $ galm_ppt_finish(None, 465)
    "……" id galm_d0466
    show img_3_heibian at frame
    "应该是快3个月前的事了。" id galm_d0467
    $ galm_stage_fade_begin(468)
    $ galm_bg_fade_begin(468, 'bg_jie', 1)
    scene bg_jie at bg_standard_native
    hide img_3_heibian
    show stage_img_109_hxc1a1 at char_center_mid, stage_hxc_mid_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(468)
    $ galm_bg_fade_commit()
    "当时，在阶梯教室上课，韩小澄坐在我的前方。" id galm_d0468
    "她当时也在埋头画画，但在别人看来，上课在平板写写画画是很正常的事。" id galm_d0469
    "前提是，没有看到她画的是什么的话。" id galm_d0470
    "因为存在高低差，不经意间我便看到了她在平板上画的内容。" id galm_d0471
    $ galm_stage_fade_begin(472)
    hide stage_img_109_hxc1a1
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(472)
    "我靠！！" id galm_d0472
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    "大雷！！" id galm_d0473
    $ galm_dialog_fx_clear()
    $ galm_stage_fade_begin(474)
    show stage_img_110_hxc2a1 at char_center_mid, stage_hxc_mid_native_scale
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(474)
    "丰满的美少女在她的笔下不断成型。" id galm_d0474
    $ galm_stage_fade_begin(475)
    hide stage_img_110_hxc2a1
    $ galm_clear_avatar_layer()
    show bg_jie at galm_bg_lookaround_horizontal, bg_standard_native
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(475)
    "我不由得四处张望，替她捏了把冷汗。" id galm_d0475
    $ galm_bg_reapply(476, 'bg_jie', 1)
    show bg_jie at galm_bg_lookaround_reset, bg_standard_native
    "并没有人朝她这边看，讲台上的老师依旧在讲课。" id galm_d0476
    "那个老师是出了名的严格啊…" id galm_d0477
    "光明正大地画这个没问题吗？" id galm_d0478
    "虽然放在如今的游戏里不算什么，但不管怎么说也有点不合时宜吧？" id galm_d0479
    npc "喂！那边那个同学！在干什么啊？" id galm_d0480
    "老头突然对着这边喊了一声。" id galm_d0481
    "完蛋，真被注意到了！" id galm_d0482
    $ galm_clear_avatar_layer()
    $ galm_dialog_fx_trigger()
    "不行！要是被他看见画的是什么东西的话！想想就社死！" id galm_d0483
    $ galm_dialog_fx_clear()
    "我悄悄拍了拍她的肩膀。" id galm_d0484
    li_ming "喂…喂，同学，被发现了，注意一下！" id galm_d0485
    $ galm_stage_fade_begin(486)
    show stage_img_111_hxc1a2 at char_center_mid, stage_hxc_mid_native_scale
    $ galm_clear_avatar_layer()
    show img_111_hxc1a2 as dialogue_avatar at avatar_hxc1 onlayer avatar
    $ galm_stage_fade_commit(486)
    voice audio.vHXC_2_4
    han_xiaocheng "…哦…谢谢。" id galm_d0486
    $ galm_stage_fade_begin(487)
    $ galm_bg_fade_begin(487, 'bg_jieda', 1)
    scene bg_jieda at galm_bg_native_bg_jieda
    hide stage_img_111_hxc1a2
    show stage_img_112_hxc1h1 at char_center_near
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(487)
    $ galm_bg_fade_commit()
    "韩小澄缓缓起身。" id galm_d0487
    $ galm_stage_fade_begin(488)
    hide stage_img_112_hxc1h1
    show stage_img_113_hxc2g1 at char_center_near
    $ galm_clear_avatar_layer()
    show img_113_hxc2g1 as dialogue_avatar at avatar_hxc2 onlayer avatar
    $ galm_stage_fade_commit(488)
    voice audio.vHXC_2_5
    han_xiaocheng "呃…I DONT KNOW。" id galm_d0488
    npc "你在说什么东西。" id galm_d0489
    "你在说什么东西！？" id galm_d0490
    $ galm_stage_fade_begin(491)
    hide stage_img_113_hxc2g1
    show stage_img_114_hxc1j2 at char_center_near
    $ galm_clear_avatar_layer()
    show img_114_hxc1j2 as dialogue_avatar at avatar_hxc1 onlayer avatar
    $ galm_stage_fade_commit(491)
    voice audio.vHXC_2_6
    han_xiaocheng "…英语课？" id galm_d0491
    npc "这节是高数课！！" id galm_d0492
    $ galm_stage_fade_begin(493)
    hide stage_img_114_hxc1j2
    show img_115_hxc2j2 at char_center_near
    hide stage_img_114_hxc1j2
    $ galm_clear_avatar_layer()
    show portrait_img_115_hxc2j2 as dialogue_avatar at avatar_hxc2 onlayer avatar
    $ galm_stage_fade_commit(493)
    voice audio.vHXC_2_7
    han_xiaocheng "……那上面写的那堆、英语，是什么……" id galm_d0493
    li_ming "……" id galm_d0494
    npc "……" id galm_d0495
    $ galm_stage_fade_begin(496)
    $ galm_bg_fade_begin(496, 'bg_jie', 1)
    scene bg_jie at bg_standard_native
    hide img_115_hxc2j2
    $ galm_clear_avatar_layer()
    $ galm_stage_fade_commit(496)
    $ galm_bg_fade_commit()
    "…第一次见到老头抓狂诶，好有意思。" id galm_d0496
    "呃不对，不能再激怒他了。" id galm_d0497
    li_ming "你就说对不起，在做笔记就可以了！" id galm_d0498
    "尽管没有回头，但她应该听见了我的话。" id galm_d0499

    jump part_0001
# 区块结束：story/part_0000.rpy
