# Japanese original. Native script; reusable definitions live in story/definitions.

label kg_chapter01_p00004 hide:

    # Chapter01:4
    $ kg_begin('Chapter01', 4)
    $ mouse_visible = True
    $ kg_end()

    # Chapter01:5
    $ kg_begin('Chapter01', 5)
    $ kg_clear_sprites('Bustshot1', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:6
    $ kg_begin('Chapter01', 6)
    show bg white as Bustshot1 at kg_center
    show cg kkcg_1_1_昼1 as Bg at kg_background
    $ renpy.music.set_pause(False, channel='kogane_bgm0')
    stop kogane_bgm0
    $ kg_end()

    # Chapter01:7
    $ kg_begin('Chapter01', 7)
    $ kg_move_sprite('Bustshot1', kg_center_2)
    $ kg_play_audio('kogane_bgm0', 'audio/bgm/m14.opus', loop=True)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0001.opus"
    window show
    yuto "「い、一億五千万円！？」" id kg_chapter01_d00007

    # Chapter01:8
    $ kg_begin('Chapter01', 8)
    $ kg_play_audio('kogane_se0', 'audio/ambience/se009_113_evening_cicadas.opus')
    window show
    narration "蝉の鳴き声が聞こえ始めた六月の居間。" id kg_chapter01_d00008

    # Chapter01:9
    window show
    narration "座布団の上に正座したまま、僕は大きな声を上げた。" id kg_chapter01_d00009

    # Chapter01:10
    window show
    narration "馴染みのない桁数。目がくらむほどの金額。理性と平常心はひらひらどこかへ飛んでいった。" id kg_chapter01_d00010

    # Chapter01:12
    $ kg_begin('Chapter01', 12)
    $ kg_capture()
    $ kg_end()

    # Chapter01:13
    $ kg_begin('Chapter01', 13)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:14
    $ kg_begin('Chapter01', 14)
    window hide None
    $ kg_crossfade(1.0)
    show cg kkcg_1_2_縁側 as Bg at kg_background
    window hide
    $ kg_end()

    # Chapter01:15
    $ kg_begin('Chapter01', 15)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0001.opus"
    window show
    aratani "「いえ、一億五千六百五十万飛んで三百八十八円です」" id kg_chapter01_d00015

    # Chapter01:16
    window show
    narration "僕たちの向かい側に座っているのは、細縁メガネをかけた営業さん。" id kg_chapter01_d00016

    # Chapter01:17
    window show
    narration "眉一つ動かさず、僕の言葉を訂正した。" id kg_chapter01_d00017

    # Chapter01:18
    $ kg_begin('Chapter01', 18)
    $ kg_capture()
    $ kg_end()

    # Chapter01:19
    $ kg_begin('Chapter01', 19)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:20
    $ kg_begin('Chapter01', 20)
    $ kg_crossfade(1.0)
    show cg kkcg_1_3_a1 as Bg at kg_background
    $ kg_end()

    # Chapter01:21
    $ kg_begin('Chapter01', 21)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0002.opus"
    window show
    yuto "「そ、そうですよね。六百五十万円は大金です」" id kg_chapter01_d00021

    # Chapter01:22
    window show
    narration "端数扱いしてしまったことを反省しながら頭を下げた。汗が首筋を伝って落ちていく。" id kg_chapter01_d00022

    # Chapter01:23
    window show
    narration "そのまま、もう一度名刺に目をやった。" id kg_chapter01_d00023

    # Chapter01:24
    window show
    narration "{rb}大正{/rb}{rt}たいしょう{/rt}不動産　課長　{rb}新谷幸二{/rb}{rt}あらたにこうじ{/rt}。" id kg_chapter01_d00024

    # Chapter01:25
    window show
    narration "本物、だよな。" id kg_chapter01_d00025

    # Chapter01:26
    $ kg_begin('Chapter01', 26)
    $ kg_capture()
    $ kg_end()

    # Chapter01:27
    $ kg_begin('Chapter01', 27)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:28
    $ kg_begin('Chapter01', 28)
    $ kg_crossfade(1.0)
    show cg kkcg_1_3_b1 as Bg at kg_background
    $ kg_end()

    # Chapter01:29
    $ kg_begin('Chapter01', 29)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0001.opus"
    window show
    hina "「お兄ちゃん、三百八十八円も大事なお金だよ」" id kg_chapter01_d00029

    # Chapter01:30
    window show
    narration "妹の{rb}姫菜{/rb}{rt}ひな{/rt}が耳元で突っ込みを入れた。" id kg_chapter01_d00030

    # Chapter01:31
    $ kg_begin('Chapter01', 31)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0003.opus"
    window show
    yuto "「わ、わかってる」" id kg_chapter01_d00031

    # Chapter01:32
    window show
    narration "ハンカチを取り出して汗をぬぐう。" id kg_chapter01_d00032

    # Chapter01:33
    window show
    narration "今飛び交った数字は僕たちが住むこの家の値段だ。" id kg_chapter01_d00033

    # Chapter01:34
    window show
    narration "姿勢よく座っていたおばあちゃんが、ようやく口を開いてくれた。" id kg_chapter01_d00034

    # Chapter01:35
    $ kg_begin('Chapter01', 35)
    $ kg_capture()
    $ kg_end()

    # Chapter01:36
    $ kg_begin('Chapter01', 36)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:37
    $ kg_begin('Chapter01', 37)
    $ kg_crossfade(1.0)
    show cg kkcg_1_4_1a as Bg at kg_background
    $ kg_end()

    # Chapter01:38
    $ kg_begin('Chapter01', 38)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kiyo/chapter01/kiyo_0101_0001.opus"
    window show
    kiyo "「せっかく足を運んでいただいたのに申し訳ありませんが、いくら積まれても売る気はないと、別の方に何度もお伝えしているはずですけどねえ。大正不動産さんはお暇な方ばかりでいらっしゃるのかしら」" id kg_chapter01_d00038

    # Chapter01:39
    window show
    narration "聞きようによっては嫌味っぽく聞こえるのかもしれない。だけどおばあちゃんにそんなつもりがないことは、メガネの奥の柔和な笑みで大抵の人はわかってくれる。" id kg_chapter01_d00039

    # Chapter01:40
    $ kg_begin('Chapter01', 40)
    $ kg_capture()
    $ kg_end()

    # Chapter01:41
    $ kg_begin('Chapter01', 41)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:42
    $ kg_begin('Chapter01', 42)
    $ kg_crossfade(1.0)
    show cg kkcg_1_5_1a as Bg at kg_background
    $ kg_end()

    # Chapter01:43
    $ kg_begin('Chapter01', 43)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0002.opus"
    window show
    aratani "「はい、それは前任から聞いておりますが、無理は承知でお願いに上がっている次第です。今回は相場よりもだいぶ金額を上げておりますし、いかがでしょう。このあたりでご決断いただけませんか？」" id kg_chapter01_d00043

    # Chapter01:44
    window show
    narration "新谷さんはテーブルの上に両手を置いて、無表情のまま深々と頭を下げる。" id kg_chapter01_d00044

    # Chapter01:45
    $ kg_begin('Chapter01', 45)
    $ kg_capture()
    $ kg_end()

    # Chapter01:46
    $ kg_begin('Chapter01', 46)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:47
    $ kg_begin('Chapter01', 47)
    $ kg_crossfade(0.5)
    show cg kkcg_1_5_1b as Bg at kg_background
    $ kg_end()

    # Chapter01:48
    $ kg_begin('Chapter01', 48)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0003.opus"
    window show
    aratani "「この通り、お願いします」" id kg_chapter01_d00048

    # Chapter01:49
    window show
    narration "だけどワックスで固められたと思しき髪はピクリとも動かない。" id kg_chapter01_d00049

    # Chapter01:50
    window show
    narration "以前来た人は新人だったようだけど、この人は四十前後だろうか。" id kg_chapter01_d00050

    # Chapter01:51
    $ kg_begin('Chapter01', 51)
    $ kg_capture()
    $ kg_end()

    # Chapter01:52
    $ kg_begin('Chapter01', 52)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:53
    $ kg_begin('Chapter01', 53)
    $ kg_crossfade(1.0)
    show cg kkcg_1_4_1a as Bg at kg_background
    $ kg_end()

    # Chapter01:54
    $ kg_begin('Chapter01', 54)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kiyo/chapter01/kiyo_0101_0002.opus"
    window show
    kiyo "「どれだけ頭を下げていただいても、無理なものは無理なんですねえ。うちに下宿してくださっている方もいますし、今日から新しく来てくれる人もいますから、やっぱり無理ですねえ」" id kg_chapter01_d00054

    # Chapter01:55
    $ kg_begin('Chapter01', 55)
    $ kg_capture()
    $ kg_end()

    # Chapter01:56
    $ kg_begin('Chapter01', 56)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:57
    $ kg_begin('Chapter01', 57)
    $ kg_crossfade(1.0)
    show cg kkcg_1_5_1a as Bg at kg_background
    $ kg_end()

    # Chapter01:58
    $ kg_begin('Chapter01', 58)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0004.opus"
    window show
    aratani "「新しい方？」" id kg_chapter01_d00058

    # Chapter01:59
    window show
    narration "寝耳に水だとばかりに頭を起こし、新谷さんは片眉を上げた。" id kg_chapter01_d00059

    # Chapter01:60
    $ kg_begin('Chapter01', 60)
    $ kg_capture()
    $ kg_end()

    # Chapter01:61
    $ kg_begin('Chapter01', 61)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:62
    $ kg_begin('Chapter01', 62)
    $ kg_crossfade(1.0)
    show cg kkcg_1_4_1a as Bg at kg_background
    $ kg_end()

    # Chapter01:63
    $ kg_begin('Chapter01', 63)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kiyo/chapter01/kiyo_0101_0003.opus"
    window show
    kiyo "「ええ。それはもう、遠くから来てくださるんですよ。女の子一人で。それなのに引っ越してすぐにここがなくなってしまうなんて、とても言えないでしょう。人として」" id kg_chapter01_d00063

    # Chapter01:64
    window show
    narration "おばあちゃんのメガネがきらりと光った……ような気がした。" id kg_chapter01_d00064

    # Chapter01:65
    $ kg_begin('Chapter01', 65)
    $ kg_capture()
    $ kg_end()

    # Chapter01:66
    $ kg_begin('Chapter01', 66)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:67
    $ kg_begin('Chapter01', 67)
    $ kg_crossfade(1.0)
    show cg kkcg_1_5_1c as Bg at kg_background
    $ kg_end()

    # Chapter01:68
    $ kg_begin('Chapter01', 68)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0005.opus"
    window show
    aratani "「賃貸部のやつら……聞いてないぞ」" id kg_chapter01_d00068

    # Chapter01:69
    window show
    narration "新谷さんは顔を{rb}顰{/rb}{rt}しか{/rt}める。" id kg_chapter01_d00069

    # Chapter01:70
    window show
    narration "まずい。思っていたより空気が読めないこの{rb}営業{/rb}{rt}ひ{/rt}{rb}さん{/rb}{rt}と{/rt}も、そろそろおばあちゃんの逆鱗に触れそうだ。" id kg_chapter01_d00070

    # Chapter01:71
    window show
    narration "……前の人みたいに。" id kg_chapter01_d00071

    # Chapter01:72
    $ kg_begin('Chapter01', 72)
    $ kg_capture()
    $ kg_end()

    # Chapter01:73
    $ kg_begin('Chapter01', 73)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:74
    $ kg_begin('Chapter01', 74)
    $ kg_crossfade(0.4)
    show cg kkcg_1_5_1a as Bg at kg_background
    $ kg_end()

    # Chapter01:75
    $ kg_begin('Chapter01', 75)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0006.opus"
    window show
    aratani "「すぐに引き渡せとは申しません。契約さえ行なっていただければ、引き渡し時期は柔軟に対応するつもりです」" id kg_chapter01_d00075

    # Chapter01:76
    window show
    narration "まるで準備していたかのように、新谷さんは自信たっぷりの表情で『ご入居者様にも引っ越し費用と立ち退き料を合わせ、七十万円ずつご用意します』と続けた。" id kg_chapter01_d00076

    # Chapter01:77
    $ kg_begin('Chapter01', 77)
    $ kg_capture()
    $ kg_end()

    # Chapter01:78
    $ kg_begin('Chapter01', 78)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:79
    $ kg_begin('Chapter01', 79)
    $ kg_crossfade(0.5)
    show cg kkcg_1_5_1d as Bg at kg_background
    $ kg_end()

    # Chapter01:80
    $ kg_begin('Chapter01', 80)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0007_b.opus"
    window show
    aratani "「新しくご入居される方も、わずかな期間で大金を手にするわけですから、喜んでご退去されるのではないでしょうか」" id kg_chapter01_d00080

    # Chapter01:81
    $ kg_begin('Chapter01', 81)
    $ kg_capture()
    $ kg_end()

    # Chapter01:82
    $ kg_begin('Chapter01', 82)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:83
    $ kg_begin('Chapter01', 83)
    $ kg_crossfade(1.0)
    show cg kkcg_1_2_縁側 as Bg at kg_background
    $ kg_end()

    # Chapter01:84
    $ kg_begin('Chapter01', 84)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kiyo/chapter01/kiyo_0101_0004.opus"
    window show
    kiyo "「喜んで……」" id kg_chapter01_d00084

    # Chapter01:85
    window show
    narration "僕だけに聞こえるくらいの声量で、おばあちゃんがぼそりと漏らした。" id kg_chapter01_d00085

    # Chapter01:86
    window show
    narration "しばし沈黙が落ちる。" id kg_chapter01_d00086

    # Chapter01:87
    $ kg_begin('Chapter01', 87)
    $ kg_play_audio('kogane_se0', 'audio/ambience/se009_113_evening_cicadas.opus')
    window show
    narration "蝉の声だけが耳に届き、気まずい時間が流れていく。" id kg_chapter01_d00087

    # Chapter01:88
    window show
    narration "もう一度汗をぬぐうと、おばあちゃんが低い声で言った。" id kg_chapter01_d00088

    # Chapter01:89
    $ kg_begin('Chapter01', 89)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kiyo/chapter01/kiyo_0101_0005.opus"
    window show
    kiyo "「……そろそろお帰りくださいますか」" id kg_chapter01_d00089

    # Chapter01:90
    $ kg_begin('Chapter01', 90)
    $ kg_capture()
    $ kg_end()

    # Chapter01:91
    $ kg_begin('Chapter01', 91)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:92
    $ kg_begin('Chapter01', 92)
    $ kg_crossfade(1.0)
    show cg kkcg_1_5_1e as Bg at kg_background
    $ kg_end()

    # Chapter01:93
    $ kg_begin('Chapter01', 93)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0008.opus"
    window show
    aratani "「は？」" id kg_chapter01_d00093

    # Chapter01:94
    window show
    narration "新谷さんは目を見開いた。" id kg_chapter01_d00094

    # Chapter01:95
    $ kg_begin('Chapter01', 95)
    $ kg_capture()
    $ kg_end()

    # Chapter01:96
    $ kg_begin('Chapter01', 96)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:97
    $ kg_begin('Chapter01', 97)
    $ kg_crossfade(1.0)
    show cg kkcg_1_4_1b as Bg at kg_background
    $ renpy.music.set_pause(False, channel='kogane_bgm0')
    stop kogane_bgm0 fadeout 1.0
    $ kg_end()

    # Chapter01:98
    $ kg_begin('Chapter01', 98)
    $ renpy.music.set_pause(False, channel='kogane_bgm0')
    stop kogane_bgm0
    $ kg_play_audio('kogane_bgm1', 'audio/bgm/m04.opus', loop=True)
    $ kg_end()

    # Chapter01:99
    $ kg_begin('Chapter01', 99)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kiyo/chapter01/kiyo_0101_0006.opus"
    window show
    kiyo "「帰れ、と言っているのです」" id kg_chapter01_d00099

    # Chapter01:100
    $ kg_begin('Chapter01', 100)
    $ kg_capture()
    $ kg_end()

    # Chapter01:101
    $ kg_begin('Chapter01', 101)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:102
    $ kg_begin('Chapter01', 102)
    $ kg_crossfade(1.0)
    show cg kkcg_1_5_1f as Bg at kg_background
    $ kg_end()

    # Chapter01:103
    $ kg_begin('Chapter01', 103)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0009.opus"
    window show
    aratani "「え、あの……」" id kg_chapter01_d00103

    # Chapter01:104
    window show
    narration "さっきまでの冷静さはどこへやら。彼は助けを求めるように目を{rb}彷徨{/rb}{rt}さまよ{/rt}わせている。" id kg_chapter01_d00104

    # Chapter01:105
    window show
    narration "目が合ってしまい、視線を外した。" id kg_chapter01_d00105

    # Chapter01:106
    $ kg_begin('Chapter01', 106)
    $ kg_capture()
    $ kg_end()

    # Chapter01:107
    $ kg_begin('Chapter01', 107)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:108
    $ kg_begin('Chapter01', 108)
    $ kg_crossfade(1.0)
    show cg kkcg_1_4_1a as Bg at kg_background
    $ kg_end()

    # Chapter01:109
    $ kg_begin('Chapter01', 109)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kiyo/chapter01/kiyo_0101_0007.opus"
    window show
    kiyo "「{rb}悠斗{/rb}{rt}ゆうと{/rt}、{rb}姫菜{/rb}{rt}ひな{/rt}、あとはよろしく」" id kg_chapter01_d00109

    # Chapter01:111
    $ kg_begin('Chapter01', 111)
    $ kg_capture()
    $ kg_end()

    # Chapter01:112
    $ kg_begin('Chapter01', 112)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:113
    $ kg_begin('Chapter01', 113)
    window hide None
    $ kg_crossfade(1.0)
    show bg black as Bg at kg_background
    window hide
    $ kg_end()

    # Chapter01:114
    $ kg_begin('Chapter01', 114)
    $ kg_capture()
    $ kg_end()

    # Chapter01:115
    $ kg_begin('Chapter01', 115)
    $ kg_clear_sprites('Bustshot9', 'Bustshot1', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:116
    $ kg_begin('Chapter01', 116)
    $ kg_crossfade(1.0)
    show bg screen_bw as Bustshot9 at kg_center_3
    show kiyo medium pose_a_m_私服1_a face_2_ma_微笑2 light_02_m_内_a_朝昼_multiply as Bustshot1 at kg_center_4
    show bg 小金井荘_居間a_昼 as Bg at kg_background
    $ kg_end()

    # Chapter01:117
    window show
    narration "おばあちゃんは有無を言わさず、ゆっくりと立ち上がる。" id kg_chapter01_d00117

    # Chapter01:118
    $ kg_begin('Chapter01', 118)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    show kiyo close pose_a_l_私服1_a face_1_la_微笑1 light_02_l_内_a_朝昼_multiply as Bustshot2 at kg_center_5
    $ kg_end()

    # Chapter01:119
    $ kg_begin('Chapter01', 119)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kiyo/chapter01/kiyo_0101_0008.opus"
    window show
    kiyo "「それでは、わたしは失礼いたします」" id kg_chapter01_d00119

    # Chapter01:121
    $ kg_begin('Chapter01', 121)
    window hide None
    $ kg_hide_sprite('Bustshot2', kg_center_out_2)
    show kiyo medium pose_a_m_私服1_a face_1_ma_微笑1 light_02_m_内_a_朝昼_multiply as Bustshot1 at kg_center_6
    window hide
    $ kg_end()

    # Chapter01:122
    $ kg_begin('Chapter01', 122)
    $ kg_move_sprite('Bustshot1', kg_center_7)
    $ renpy.pause(2.4, hard=False)
    $ kg_end()

    # Chapter01:123
    $ kg_begin('Chapter01', 123)
    $ kg_move_sprite('Bustshot1', kg_center_8)
    $ kg_play_audio('kogane_se0', 'audio/se/se002_073.opus')
    window show
    narration "暑さを冷ます、拒絶の空気。" id kg_chapter01_d00123

    # Chapter01:124
    window show
    narration "礼儀正しく会釈してから、居間を出ていく。小さな背中を見送った。" id kg_chapter01_d00124

    # Chapter01:125
    $ kg_begin('Chapter01', 125)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    show aratani medium pose_a_m_新谷 face_1_ma_哀2 light_01_m_内_朝昼_multiply as Bustshot2 at kg_center_9
    $ kg_end()

    # Chapter01:126
    $ kg_begin('Chapter01', 126)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0010.opus"
    window show
    aratani "「小金井さん……」" id kg_chapter01_d00126

    # Chapter01:127
    window show
    narration "今さら届かない声がした。姿勢を戻すと、新谷さんは眉間に皺を寄せていた。" id kg_chapter01_d00127

    # Chapter01:128
    $ kg_begin('Chapter01', 128)
    $ kg_hide_sprite('Bustshot2', kg_center_out)
    show yuto medium pose_a_m_私服1 face_0_ma_苦笑2 light_03_m_内_私服1_朝昼_multiply as Bustshot1 at kg_center_9
    $ kg_end()

    # Chapter01:129
    $ kg_begin('Chapter01', 129)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0004.opus"
    window show
    yuto "「すいません、今日はもう無理みたいです。お帰りください」" id kg_chapter01_d00129

    # Chapter01:130
    window show
    narration "おばあちゃんの代わりに謝ると、姫菜も『すいません』と僕に続いた。" id kg_chapter01_d00130

    # Chapter01:131
    $ kg_begin('Chapter01', 131)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    show aratani medium pose_a_m_新谷 face_1_ma_哀3 light_01_m_内_朝昼_multiply as Bustshot2 at kg_center_10
    $ kg_end()

    # Chapter01:132
    window show
    narration "希望を吐き出すかのようなため息をつき、新谷さんはカバンを手に取り立ち上がった。" id kg_chapter01_d00132

    # Chapter01:133
    window show
    narration "眺めていると、彼は一歩近づいてくる。香水だろうか、爽やかな匂いがする。" id kg_chapter01_d00133

    # Chapter01:134
    $ kg_begin('Chapter01', 134)
    $ kg_hide_sprite('Bustshot2', kg_center_out)
    show aratani close pose_a_l_新谷 face_1_la_真剣1 light_01_l_内_朝昼_multiply as Bustshot1 at kg_center_11
    $ kg_end()

    # Chapter01:135
    $ kg_begin('Chapter01', 135)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0011.opus"
    window show
    aratani "「ね、僕たち、本当にわかってる？　この建物はだいぶくたびれているし、今回の条件は破格……相当いいんだよ。おばあちゃんを説得した方がいいんじゃない？」" id kg_chapter01_d00135

    # Chapter01:136
    $ kg_begin('Chapter01', 136)
    show hina medium pose_a_m_私服1 face_0_ma_怒3 light_03_m_内_私服1_朝昼_multiply as Bustshot2 at kg_left
    $ kg_end()

    # Chapter01:137
    $ kg_begin('Chapter01', 137)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0002.opus"
    window show
    hina "「僕たちって、お兄ちゃんは高校生なんですけど！」" id kg_chapter01_d00137

    # Chapter01:138
    window show
    narration "急にタメ口で話しかけられたからか、姫菜は口を尖らせる。" id kg_chapter01_d00138

    # Chapter01:139
    $ kg_begin('Chapter01', 139)
    show aratani close pose_a_l_新谷 face_1_la_驚き小1 light_01_l_内_朝昼_multiply as Bustshot1 at kg_center_12
    $ kg_end()

    # Chapter01:140
    window show
    narration "新谷さんが固まった。" id kg_chapter01_d00140

    # Chapter01:141
    $ kg_begin('Chapter01', 141)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0012.opus"
    window show
    aratani "「ああ、そうだったんだ。失礼、中学生かと思ってしまって」" id kg_chapter01_d00141

    # Chapter01:142
    window show
    narration "謝っているようで、そうでもなさそうだったからか、" id kg_chapter01_d00142

    # Chapter01:143
    $ kg_begin('Chapter01', 143)
    show hina medium pose_a_m_私服1 face_0_ma_怒2 light_03_m_内_私服1_朝昼_multiply as Bustshot2 at kg_center_12
    $ kg_end()

    # Chapter01:144
    $ kg_begin('Chapter01', 144)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0003.opus"
    window show
    hina "「ちょっと！」と、姫菜はなおもクレームを入れようとする。" id kg_chapter01_d00144

    # Chapter01:145
    window show
    narration "『姫菜、待って』と声をかけ、新谷さんの耳元に口を寄せた。" id kg_chapter01_d00145

    # Chapter01:146
    $ kg_begin('Chapter01', 146)
    $ kg_hide_sprite('Bustshot1', kg_center_out_3)
    $ kg_hide_sprite('Bustshot2', kg_center_out_3)
    show aratani medium pose_a_m_新谷 face_2_ma_真剣2 light_01_m_内_朝昼_multiply as Bustshot3 at kg_left_2
    show yuto medium pose_a_m_私服1 face_0_ma_微笑2 light_03_m_内_私服1_朝昼_multiply as Bustshot4 at kg_right
    $ kg_end()

    # Chapter01:147
    $ kg_begin('Chapter01', 147)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0005.opus"
    window show
    yuto "「あの、これに懲りず、また来てください。僕は応援してますから」" id kg_chapter01_d00147

    # Chapter01:148
    $ kg_begin('Chapter01', 148)
    show aratani medium pose_a_m_新谷 face_1_ma_驚き小1 light_01_m_内_朝昼_multiply as Bustshot3 at kg_center_12
    $ kg_end()

    # Chapter01:149
    $ kg_begin('Chapter01', 149)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0013.opus"
    window show
    aratani "「え、そうなの？」" id kg_chapter01_d00149

    # Chapter01:150
    window show
    narration "新谷さんは口元を手で隠す。" id kg_chapter01_d00150

    # Chapter01:151
    window show
    narration "僕も同じようにしてからヒソヒソ声で会話を始めた。" id kg_chapter01_d00151

    # Chapter01:152
    $ kg_begin('Chapter01', 152)
    $ kg_hide_sprite('Bustshot3', kg_center_out)
    $ kg_hide_sprite('Bustshot4', kg_center_out)
    show aratani close pose_a_l_新谷 face_1_la_真剣2 light_01_l_内_朝昼_multiply as Bustshot1 at kg_left_3
    show yuto close pose_a_l_私服1 face_0_la_苦笑1 light_03_l_内_私服1_朝昼_multiply as Bustshot2 at kg_right_2
    $ kg_end()

    # Chapter01:153
    $ kg_begin('Chapter01', 153)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0006.opus"
    window show
    yuto "「言われた通り、この家は古いし、おばあちゃんも足腰が弱くなってきてるみたいなので、高く買ってもらえるならチャンスなんじゃないかって」" id kg_chapter01_d00153

    # Chapter01:154
    $ kg_begin('Chapter01', 154)
    show aratani close pose_a_l_新谷 face_1_la_真剣1 light_01_l_内_朝昼_multiply as Bustshot1 at kg_center_12
    $ kg_end()

    # Chapter01:155
    $ kg_begin('Chapter01', 155)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0014.opus"
    window show
    aratani "「私もそう思うよ。だって三百段の階段だからね。裏から回れば車で来られるけど、車もないみたいだし、君もまだ免許を取れる年齢じゃないだろう」" id kg_chapter01_d00155

    # Chapter01:156
    $ kg_begin('Chapter01', 156)
    show yuto close pose_a_l_私服1 face_0_la_微笑2 light_03_l_内_私服1_朝昼_multiply as Bustshot2 at kg_center_12
    $ kg_end()

    # Chapter01:157
    $ kg_begin('Chapter01', 157)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0007.opus"
    window show
    yuto "「そうなんです。おばあちゃんの機嫌がいい時に僕からも言っておきますから」" id kg_chapter01_d00157

    # Chapter01:158
    $ kg_begin('Chapter01', 158)
    show aratani close pose_a_l_新谷 face_1_la_笑顔3 light_01_l_内_朝昼_multiply as Bustshot1 at kg_center_12
    $ kg_end()

    # Chapter01:159
    window show
    narration "息を吐く音がした。" id kg_chapter01_d00159

    # Chapter01:160
    $ kg_begin('Chapter01', 160)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    $ kg_hide_sprite('Bustshot2', kg_center_out)
    $ kg_end()

    # Chapter01:161
    window show
    narration "一歩離れてから、僕たちは微笑み合った。" id kg_chapter01_d00161

    # Chapter01:162
    $ kg_begin('Chapter01', 162)
    show aratani medium pose_a_m_新谷 face_1_ma_微笑1 light_01_m_内_朝昼_multiply as Bustshot1 at kg_center_9
    $ kg_end()

    # Chapter01:163
    $ kg_begin('Chapter01', 163)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0015.opus"
    window show
    aratani "「承知しました。あ、お兄さん、連絡先教えてもらえますか」" id kg_chapter01_d00163

    # Chapter01:164
    window show
    narration "声に希望が戻っていた。" id kg_chapter01_d00164

    # Chapter01:165
    $ kg_begin('Chapter01', 165)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    show yuto medium pose_a_m_私服1 face_0_ma_微笑2 light_03_m_内_私服1_朝昼_multiply as Bustshot2 at kg_center_9
    $ kg_end()

    # Chapter01:166
    $ kg_begin('Chapter01', 166)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0008.opus"
    window show
    yuto "「はい、もちろん」" id kg_chapter01_d00166

    # Chapter01:167
    $ kg_begin('Chapter01', 167)
    $ kg_hide_sprite('Bustshot2', kg_center_out)
    $ kg_end()

    # Chapter01:168
    window show
    narration "電話番号とメッセージのＩＤを交換し、玄関まで見送りに行った。" id kg_chapter01_d00168

    # Chapter01:170
    $ kg_begin('Chapter01', 170)
    $ kg_capture()
    $ kg_end()

    # Chapter01:171
    $ kg_begin('Chapter01', 171)
    $ kg_clear_sprites('Bustshot0', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:172
    $ kg_begin('Chapter01', 172)
    window hide None
    $ kg_crossfade(1.0)
    show bg screen_bw as Bustshot0 at kg_center_3
    show bg 小金井荘_玄関_廊下_昼 as Bg at kg_background
    window hide
    $ kg_end()

    # Chapter01:173
    $ kg_begin('Chapter01', 173)
    show aratani medium pose_a_m_新谷 face_1_ma_微笑1 light_01_m_内_朝昼_multiply as Bustshot1 at kg_center_9
    $ kg_end()

    # Chapter01:174
    $ kg_begin('Chapter01', 174)
    $ kg_voice_gain(1.0)
    voice "audio/voice/aratani/chapter01/aratani_0101_0016.opus"
    window show
    aratani "「それでは、失礼いたします」" id kg_chapter01_d00174

    # Chapter01:175
    $ kg_begin('Chapter01', 175)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    $ kg_end()

    # Chapter01:176
    window show
    narration "今度は丁寧な口調で一礼してから新谷さんは帰って行った。" id kg_chapter01_d00176

    # Chapter01:177
    $ kg_begin('Chapter01', 177)
    show yuto medium pose_a_m_私服1 face_0_ma_驚き小1 light_03_m_内_私服1_朝昼_multiply as Bustshot2 at kg_right_3
    show hina medium pose_a_m_私服1 face_0_ma_じとめ1 light_03_m_内_私服1_朝昼_multiply as Bustshot1 at kg_left_4
    $ kg_end()

    # Chapter01:178
    $ kg_begin('Chapter01', 178)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0004.opus"
    window show
    hina "「塩{rb}撒{/rb}{rt}ま{/rt}いておく？」" id kg_chapter01_d00178

    # Chapter01:179
    $ kg_begin('Chapter01', 179)
    show yuto medium pose_a_m_私服1 face_0_ma_苦笑2 light_03_m_内_私服1_朝昼_multiply as Bustshot2 at kg_center_12
    $ kg_end()

    # Chapter01:180
    $ kg_begin('Chapter01', 180)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0009.opus"
    window show
    yuto "「いや、いいよ」" id kg_chapter01_d00180

    # Chapter01:181
    window show
    narration "もちろん僕や姫菜に決定権なんてない。" id kg_chapter01_d00181

    # Chapter01:182
    window show
    narration "だけどおばあちゃんに希望を伝えることはできる。" id kg_chapter01_d00182

    # Chapter01:184
    $ kg_begin('Chapter01', 184)
    $ kg_capture()
    $ kg_end()

    # Chapter01:185
    $ kg_begin('Chapter01', 185)
    $ kg_clear_sprites('Bustshot1', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:186
    $ kg_begin('Chapter01', 186)
    window hide None
    $ kg_crossfade(1.0)
    show cg kkcg_1_10 as Bustshot1 at kg_center_13
    show bg black as Bg at kg_background
    $ renpy.music.set_pause(False, channel='kogane_bgm1')
    stop kogane_bgm1 fadeout 2.0
    window hide
    $ kg_end()

    # Chapter01:187
    $ kg_begin('Chapter01', 187)
    $ kg_move_sprite('Bustshot1', kg_center_14)
    window show
    narration "お客さんが帰って静かになった居間。テーブルには、クルミをかじる猫のマークが描かれた高価なお菓子が積み上がっている。新谷さんが持ってきてくれた手土産だ。" id kg_chapter01_d00187

    # Chapter01:188
    window show
    narration "姫菜は箱を開け、一つ手に取り口に入れた。" id kg_chapter01_d00188

    # Chapter01:189
    $ kg_begin('Chapter01', 189)
    $ renpy.music.set_pause(False, channel='kogane_bgm1')
    stop kogane_bgm1
    $ kg_play_audio('kogane_bgm0', 'audio/bgm/m06.opus', loop=True)
    $ kg_end()

    # Chapter01:190
    $ kg_begin('Chapter01', 190)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0005.opus"
    window show
    hina "「あっまー。同じのじゃなくていろいろ買ってきてくれたらよかったのに。でもこれ高いんだよね。残りはメロトレで売っちゃおうか。たぶん五千円ぐらいにはなると思うよ」" id kg_chapter01_d00190

    # Chapter01:191
    $ kg_begin('Chapter01', 191)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0010.opus"
    window show
    yuto "「いや、食べ物の売買は禁止されてるんじゃなかったっけ」" id kg_chapter01_d00191

    # Chapter01:192
    window show
    narration "メロトレは個人売買を仲介するサービスだ。安価な手数料で売り買いできるため、僕たちはいらないものを見つけては出品している。" id kg_chapter01_d00192

    # Chapter01:194
    $ kg_begin('Chapter01', 194)
    $ kg_capture()
    $ kg_end()

    # Chapter01:195
    $ kg_begin('Chapter01', 195)
    $ kg_clear_sprites('Bg', 'Message')
    $ kg_end()

    # Chapter01:196
    $ kg_begin('Chapter01', 196)
    window hide None
    $ kg_crossfade(1.0)
    show bg black as Bg at kg_background
    window hide
    $ kg_end()

    # Chapter01:197
    $ kg_begin('Chapter01', 197)
    $ kg_capture()
    $ kg_end()

    # Chapter01:198
    $ kg_begin('Chapter01', 198)
    $ kg_clear_sprites('Bustshot0', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:199
    $ kg_begin('Chapter01', 199)
    $ kg_crossfade(1.0)
    show bg screen_bw as Bustshot0 at kg_center_3
    show bg 小金井荘_居間a_昼 as Bg at kg_background
    $ kg_end()

    # Chapter01:200
    $ kg_begin('Chapter01', 200)
    show kaede medium pose_a_m_私服1_b face_0_ma_驚き小1 light_06_m_内_私服1_朝昼_multiply as Bustshot1 at kg_right_4
    $ kg_end()

    # Chapter01:201
    $ kg_begin('Chapter01', 201)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kaede/chapter01/kaede_0101_0001.opus"
    window show
    kaede "「あれ、お客さんもう帰ったんだ」" id kg_chapter01_d00201

    # Chapter01:202
    window show
    narration "言いながら、入ってきたのは楓だった。" id kg_chapter01_d00202

    # Chapter01:203
    window show
    narration "今日はお腹が見えていて、彼女の眼差しのように涼しげな装い……とも言えるけれど、正直目のやり場に困る。" id kg_chapter01_d00203

    # Chapter01:204
    window show
    narration "彼女は{rb}長瀬楓{/rb}{rt}ながせかえで{/rt}。私立{rb}嶺南{/rb}{rt}れいなん{/rt}学園進学科の二年生。" id kg_chapter01_d00204

    # Chapter01:205
    window show
    narration "僕と同じクラスで、この家に同居している。" id kg_chapter01_d00205

    # Chapter01:206
    window show
    narration "といっても親戚っていうわけじゃない。" id kg_chapter01_d00206

    # Chapter01:207
    window show
    narration "ここは僕と姫菜、そしておばあちゃんの家。シェアハウス『小金井荘』として一部の部屋を貸し出している。" id kg_chapter01_d00207

    # Chapter01:208
    window show
    narration "楓からも毎月家賃を貰っているから、ある意味ではお客様とも言える。" id kg_chapter01_d00208

    # Chapter01:209
    window show
    narration "ちなみに、高校生の彼女がどうしてここに住んでいるのか……それは僕の口からは言えない。" id kg_chapter01_d00209

    # Chapter01:210
    $ kg_begin('Chapter01', 210)
    show kaede medium pose_a_m_私服1_b face_0_ma_微笑2 light_06_m_内_私服1_朝昼_multiply as Bustshot1 at kg_center_12
    $ kg_end()

    # Chapter01:211
    $ kg_begin('Chapter01', 211)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kaede/chapter01/kaede_0101_0002.opus"
    window show
    kaede "「姫菜ちゃん、クルミネコ一個貰ってもいい？」" id kg_chapter01_d00211

    # Chapter01:212
    $ kg_begin('Chapter01', 212)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    show hina medium pose_a_m_私服1 face_0_ma_苦笑2 light_03_m_内_私服1_朝昼_multiply as Bustshot2 at kg_center_15
    $ kg_end()

    # Chapter01:213
    $ kg_begin('Chapter01', 213)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0006.opus"
    window show
    hina "「売るほどあるから好きなだけ食べて」" id kg_chapter01_d00213

    # Chapter01:214
    $ kg_begin('Chapter01', 214)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    show kaede medium pose_a_m_私服1_b face_0_ma_微笑2 light_06_m_内_私服1_朝昼_multiply as Bustshot2 at kg_center_9
    $ kg_end()

    # Chapter01:215
    $ kg_begin('Chapter01', 215)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kaede/chapter01/kaede_0101_0003.opus"
    window show
    kaede "「ありがと。じゃあお言葉に甘えて一箱貰っちゃうね」" id kg_chapter01_d00215

    # Chapter01:216
    window show
    narration "屈んでクルミネコの箱を手に取る楓。" id kg_chapter01_d00216

    # Chapter01:217
    window show
    narration "長い黒髪がさらりと揺れる。" id kg_chapter01_d00217

    # Chapter01:218
    window show
    narration "背が高く、ほっそりとして、どこか猫を連想させる彼女。" id kg_chapter01_d00218

    # Chapter01:219
    window show
    narration "クール美人とラベルを付けられ、学校では男女問わず人気がある。" id kg_chapter01_d00219

    # Chapter01:220
    $ kg_begin('Chapter01', 220)
    $ kg_hide_sprite('Bustshot2', kg_center_out_2)
    show kaede close pose_a_l_私服1_b face_0_la_苦笑1 light_06_l_内_私服1_朝昼_multiply as Bustshot1 at kg_center_5
    $ kg_end()

    # Chapter01:221
    $ kg_begin('Chapter01', 221)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kaede/chapter01/kaede_0101_0004.opus"
    window show
    kaede "「そうだ悠斗。今日、新人さんが来る日でしょ。気になって部屋に入ってみたんだけど、中から鍵かけてみたら開かなくなって大変だった。あれじゃ困ると思うから、あとで見ておいて」" id kg_chapter01_d00221

    # Chapter01:222
    $ kg_begin('Chapter01', 222)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0011.opus"
    window show
    yuto "「わかった。ありがとう」" id kg_chapter01_d00222

    # Chapter01:223
    window show
    narration "僕でも直せるだろうか。鍵屋さんにお願いすればお金がかかるから、できれば呼ばないで済ませたいところだ。" id kg_chapter01_d00223

    # Chapter01:224
    $ kg_begin('Chapter01', 224)
    $ kg_hide_sprite('Bustshot1', kg_center_out_2)
    show kaede medium pose_a_m_私服1_b face_0_ma_微笑1 light_06_m_内_私服1_朝昼_multiply as Bustshot2 at kg_center_16
    $ kg_end()

    # Chapter01:225
    $ kg_begin('Chapter01', 225)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kaede/chapter01/kaede_0101_0005.opus"
    window show
    kaede "「あとどれくらいで来るの？」" id kg_chapter01_d00225

    # Chapter01:226
    window show
    narration "楓は普段、あまり他人に関心を示さないのに、さすがに新しい同居人は気になるようだ。" id kg_chapter01_d00226

    # Chapter01:227
    $ kg_begin('Chapter01', 227)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0012.opus"
    window show
    yuto "「確か……」" id kg_chapter01_d00227

    # Chapter01:228
    window show
    narration "腕時計に視線を落とす。針は午後二時を指していた。" id kg_chapter01_d00228

    # Chapter01:229
    $ kg_begin('Chapter01', 229)
    $ kg_hide_sprite('Bustshot2', kg_center_out)
    show yuto medium pose_a_m_私服1 face_0_ma_微笑1 light_03_m_内_私服1_朝昼_multiply as Bustshot1 at kg_center_15
    $ kg_end()

    # Chapter01:230
    $ kg_begin('Chapter01', 230)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0013.opus"
    window show
    yuto "「四時頃って聞いてるから、あと二時間くらいかな」" id kg_chapter01_d00230

    # Chapter01:231
    $ kg_begin('Chapter01', 231)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    show kaede medium pose_a_m_私服1_b face_0_ma_笑顔1 light_06_m_内_私服1_朝昼_multiply as Bustshot2 at kg_center_9
    $ kg_end()

    # Chapter01:232
    $ kg_begin('Chapter01', 232)
    $ kg_voice_gain(1.0)
    voice "audio/voice/kaede/chapter01/kaede_0101_0006.opus"
    window show
    kaede "「そ。私、でかけてくるから。じゃあね」" id kg_chapter01_d00232

    # Chapter01:233
    $ kg_begin('Chapter01', 233)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0014.opus"
    window show
    yuto "「おい、引っ越し手伝ってくれないのかよ」" id kg_chapter01_d00233

    # Chapter01:234
    $ kg_begin('Chapter01', 234)
    $ kg_hide_sprite('Bustshot2', kg_center_out)
    $ kg_end()

    # Chapter01:235
    window show
    narration "ひらひらと手を振って、楓は居間を出て行った。" id kg_chapter01_d00235

    # Chapter01:236
    window show
    narration "クルミネコをかじりながら姫菜が言う。" id kg_chapter01_d00236

    # Chapter01:237
    $ kg_begin('Chapter01', 237)
    show hina medium pose_a_m_私服1 face_0_ma_微笑1 light_03_m_内_私服1_朝昼_multiply as Bustshot1 at kg_center_15
    $ kg_end()

    # Chapter01:238
    $ kg_begin('Chapter01', 238)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0007.opus"
    window show
    hina "「お兄ちゃんと私がいれば大丈夫じゃない？　女の子一人だから荷物もそんなにないだろうし。そうじゃなかったら午前中に引っ越してくるはずだよ」" id kg_chapter01_d00238

    # Chapter01:239
    window show
    narration "それは理にかなった考えだった。『常識的に考えれば』という但し書きつきで。" id kg_chapter01_d00239

    # Chapter01:240
    $ kg_begin('Chapter01', 240)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    show yuto medium pose_a_m_私服1 face_0_ma_哀5 light_03_m_内_私服1_朝昼_multiply as Bustshot2 at kg_center_15
    $ kg_end()

    # Chapter01:241
    $ kg_begin('Chapter01', 241)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0015.opus"
    window show
    yuto "「まあ、そうだけどさ。でも、荷物を運んだりして、手伝いながら打ち解けることも多いのに、あいつそういうところがないんだよな」" id kg_chapter01_d00241

    # Chapter01:242
    $ kg_begin('Chapter01', 242)
    $ kg_hide_sprite('Bustshot2', kg_center_out)
    show hina medium pose_a_m_私服1 face_0_ma_笑顔1 light_03_m_内_私服1_朝昼_multiply as Bustshot1 at kg_center_15
    $ kg_end()

    # Chapter01:243
    $ kg_begin('Chapter01', 243)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0008_b.opus"
    window show
    hina "「楓ちゃんは自由気ままな猫だから。もしかしたらバイトかもしれないよ」" id kg_chapter01_d00243

    # Chapter01:244
    $ kg_begin('Chapter01', 244)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    $ kg_end()

    # Chapter01:245
    $ kg_begin('Chapter01', 245)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0016.opus"
    window show
    yuto "「ん……」" id kg_chapter01_d00245

    # Chapter01:246
    window show
    narration "それで納得する僕もどうかと思う。とはいえ実際、楓にはそういうところがあった。" id kg_chapter01_d00246

    # Chapter01:247
    window show
    narration "高校生になったタイミングで小金井荘に引っ越してきて、生活費はバイトで稼いでいる。" id kg_chapter01_d00247

    # Chapter01:248
    window show
    narration "寄りかかることもなく、寄りかからせることもない。それがシェアハウスと言えばそうなんだけど。" id kg_chapter01_d00248

    # Chapter01:249
    $ kg_begin('Chapter01', 249)
    show hina medium pose_a_m_私服1 face_0_ma_微笑2 light_03_m_内_私服1_朝昼_multiply as Bustshot1 at kg_left_5
    show yuto medium pose_a_m_私服1 face_0_ma_驚き小1 light_03_m_内_私服1_朝昼_multiply as Bustshot2 at kg_right_5
    $ kg_end()

    # Chapter01:250
    $ kg_begin('Chapter01', 250)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0009.opus"
    window show
    hina "「お兄ちゃん、『{rb}葵{/rb}{rt}あおい{/rt}』を見ておこうよ」" id kg_chapter01_d00250

    # Chapter01:251
    $ kg_begin('Chapter01', 251)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0017.opus"
    window show
    yuto "「ああ、そうだった」" id kg_chapter01_d00251

    # Chapter01:253
    $ kg_begin('Chapter01', 253)
    $ kg_capture()
    $ kg_end()

    # Chapter01:254
    $ kg_begin('Chapter01', 254)
    $ kg_clear_sprites('Bustshot0', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:255
    $ kg_begin('Chapter01', 255)
    window hide None
    $ kg_crossfade(1.0)
    show bg screen_bw as Bustshot0 at kg_center_3
    show bg 小金井荘_2階廊下a_昼 as Bg at kg_background
    window hide
    $ kg_end()

    # Chapter01:256
    window show
    narration "僕たちは今日引っ越してくる変わった名前の賃借人――『{rb}黒崎揚羽{/rb}{rt}くろさきあげは{/rt}』さんが入る『葵』の部屋をチェックした。" id kg_chapter01_d00256

    # Chapter01:257
    window show
    narration "鍵穴にシリコンスプレーを何度か吹き付け、鍵を抜き差しすると、スムーズに回るようになった。" id kg_chapter01_d00257

    # Chapter01:258
    window show
    narration "どうやら錆のせいで回りにくくなっていただけだったみたいだ。" id kg_chapter01_d00258

    # Chapter01:259
    window show
    narration "ついでにサッシにもスプレーをかけて滑りを良くしておいた。何事も最初の印象が肝心だし、長く住みたいと思ってもらうためにもストレス源は減らしておきたい。" id kg_chapter01_d00259

    # Chapter01:261
    $ kg_begin('Chapter01', 261)
    $ kg_capture()
    $ kg_end()

    # Chapter01:262
    $ kg_begin('Chapter01', 262)
    $ kg_clear_sprites('Bustshot0', 'Bustshot1', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:263
    $ kg_begin('Chapter01', 263)
    window hide None
    $ kg_crossfade(1.0)
    show bg screen_bw as Bustshot0 at kg_center_3
    show hina close pose_a_l_私服1 face_0_la_微笑2 light_03_l_内_私服1_朝昼_multiply as Bustshot1 at kg_center_17
    show bg 小金井荘_揚羽の部屋_改装前_窓開け as Bg at kg_background
    window hide
    $ kg_end()

    # Chapter01:264
    $ kg_begin('Chapter01', 264)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0010.opus"
    window show
    hina "「もうそろそろかな」" id kg_chapter01_d00264

    # Chapter01:265
    window show
    narration "姫菜が部屋の窓を開けた。" id kg_chapter01_d00265

    # Chapter01:266
    window show
    narration "吹き込んだ風に驚きながら、待ちきれないように庭を覗き込んでいる。" id kg_chapter01_d00266

    # Chapter01:267
    $ kg_begin('Chapter01', 267)
    $ kg_hide_sprite('Bustshot1', kg_center_out_2)
    show hina medium pose_a_m_私服1 face_0_ma_微笑1 light_03_m_内_私服1_朝昼_multiply as Bustshot2 at kg_left_6
    show yuto medium pose_a_m_私服1 face_0_ma_微笑1 light_03_m_内_私服1_朝昼_multiply as Bustshot3 at kg_right_6
    $ kg_end()

    # Chapter01:268
    $ kg_begin('Chapter01', 268)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0018.opus"
    window show
    yuto "「まだ一時間ちょっとあるよ」" id kg_chapter01_d00268

    # Chapter01:269
    window show
    narration "姫菜の隣に立った。少しだけ顔を横に向ける。" id kg_chapter01_d00269

    # Chapter01:270
    window show
    narration "穏やかな眼差しで、遠くに広がる海を眺めている。" id kg_chapter01_d00270

    # Chapter01:271
    window show
    narration "肩までの髪が風に{rb}靡{/rb}{rt}なび{/rt}き、Ｔシャツの袖が小さく揺れ動く。" id kg_chapter01_d00271

    # Chapter01:272
    window show
    narration "視線が合うと、姫菜は顔をくしゃっとさせて笑った。" id kg_chapter01_d00272

    # Chapter01:273
    $ kg_begin('Chapter01', 273)
    $ kg_hide_sprite('Bustshot2', kg_center_out_2)
    $ kg_hide_sprite('Bustshot3', kg_center_out_2)
    show hina close pose_a_l_私服1 face_0_la_笑顔2 light_03_l_内_私服1_朝昼_multiply as Bustshot4 at kg_center_18
    $ kg_end()

    # Chapter01:274
    $ kg_begin('Chapter01', 274)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0011.opus"
    window show
    hina "「庭で待ってようか」" id kg_chapter01_d00274

    # Chapter01:275
    $ kg_begin('Chapter01', 275)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0019.opus"
    window show
    yuto "「え……」" id kg_chapter01_d00275

    # Chapter01:276
    $ kg_begin('Chapter01', 276)
    $ kg_hide_sprite('Bustshot4', kg_center_out_2)
    show hina medium pose_a_m_私服1 face_0_ma_微笑1 light_03_m_内_私服1_朝昼_multiply as Bustshot5 at kg_center_19
    $ kg_end()

    # Chapter01:277
    $ kg_begin('Chapter01', 277)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0012.opus"
    window show
    hina "「早く来るかもしれないし、行こっ」" id kg_chapter01_d00277

    # Chapter01:278
    $ kg_begin('Chapter01', 278)
    $ kg_hide_sprite('Bustshot5', kg_center_out)
    window show
    narration "浮かれた妹に手を引かれ、一階に下りて外へ出た。" id kg_chapter01_d00278

    # Chapter01:279
    $ kg_begin('Chapter01', 279)
    $ renpy.music.set_pause(False, channel='kogane_bgm0')
    stop kogane_bgm0 fadeout 2.0
    $ kg_end()

    # Chapter01:281
    $ kg_begin('Chapter01', 281)
    $ kg_capture()
    $ kg_end()

    # Chapter01:282
    $ kg_begin('Chapter01', 282)
    $ kg_clear_sprites('Bustshot0', 'Bustshot1', 'Bustshot2', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:283
    $ kg_begin('Chapter01', 283)
    window hide None
    $ kg_crossfade(2.0)
    show bg screen_bw as Bustshot0 at kg_center_3
    show bg white as Bustshot1 at kg_center_20
    show bg 小金井荘_庭l_昼2 as Bustshot2 at kg_right_7
    show bg 小金井荘_庭b_昼2 as Bg at kg_background
    window hide
    $ kg_end()

    # Chapter01:284
    $ kg_begin('Chapter01', 284)
    $ renpy.music.set_pause(False, channel='kogane_bgm0')
    stop kogane_bgm0
    $ kg_play_audio('kogane_bgm1', 'audio/bgm/m01.opus', loop=True)
    $ kg_end()

    # Chapter01:285
    $ kg_begin('Chapter01', 285)
    $ kg_move_sprite('Bustshot1', kg_center_21)
    $ kg_move_sprite('Bustshot2', kg_center_22)
    window show
    narration "玄関前の広い庭。中央の花壇には、さまざまな色の花が咲き乱れている。" id kg_chapter01_d00285

    # Chapter01:286
    window show
    narration "庭の向こうに広がるのは、新しい住人を歓迎するような青い空と海。" id kg_chapter01_d00286

    # Chapter01:287
    window show
    narration "高台にある小金井荘から見えるこの景色は、どれだけお金を積まれても手放したくない。僕だってそう思う。" id kg_chapter01_d00287

    # Chapter01:288
    window show
    narration "だけど振り返って目を凝らせば、海風を受けて劣化していく古い建物が、ジリジリと崖に追いやる獣のように僕たちの生活を脅かし始めている。" id kg_chapter01_d00288

    # Chapter01:289
    window show
    narration "今までのように、気づかないふりをして海側に向き直った。" id kg_chapter01_d00289

    # Chapter01:290
    window show
    narration "姫菜が笑みを向ける。" id kg_chapter01_d00290

    # Chapter01:292
    $ kg_begin('Chapter01', 292)
    $ kg_hide_sprite('Bustshot1', kg_center_out_4)
    $ kg_hide_sprite('Bustshot2', kg_center_out_4)
    show hina medium pose_a_m_私服1 face_0_ma_微笑2 light_03_m_外_私服1_朝昼_multiply as Bustshot3 at kg_center_15
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0013.opus"
    window show
    hina "「電車来たよ。新人さん乗ってるかな」" id kg_chapter01_d00292

    # Chapter01:293
    window show
    narration "ベンチにいる姫菜の側まで歩いた。" id kg_chapter01_d00293

    # Chapter01:294
    window show
    narration "海岸線に沿うように伸びる線路。視界の隅にゆっくりと駅に近づく電車が見えた。" id kg_chapter01_d00294

    # Chapter01:295
    $ kg_begin('Chapter01', 295)
    $ kg_hide_sprite('Bustshot3', kg_center_out)
    show yuto medium pose_a_m_私服1 face_0_ma_微笑1 light_03_m_外_私服1_朝昼_multiply as Bustshot1 at kg_center_15
    $ kg_end()

    # Chapter01:296
    $ kg_begin('Chapter01', 296)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0020.opus"
    window show
    yuto "「まだちょっと早いだろ」" id kg_chapter01_d00296

    # Chapter01:297
    window show
    narration "だけどあと一時間もすれば新しい同居人が黒髪を{rb}靡{/rb}{rt}なび{/rt}かせながらやってくる。" id kg_chapter01_d00297

    # Chapter01:299
    $ kg_begin('Chapter01', 299)
    window hide None
    $ kg_filter(0.0, bloom=0.0, threshold=0.3, scatter=1.0, dof=0.0)
    $ kg_hide_sprite('Bustshot1', kg_center_out)
    window hide
    $ kg_end()

    # Chapter01:300
    $ kg_begin('Chapter01', 300)
    $ kg_filter(1.5, bloom=3.0, threshold=0.3, scatter=3.0, dof=0.0)
    $ kg_end()

    # Chapter01:301
    $ kg_begin('Chapter01', 301)
    $ kg_capture()
    $ kg_end()

    # Chapter01:302
    $ kg_begin('Chapter01', 302)
    $ kg_clear_sprites('Bustshot1', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:303
    $ kg_begin('Chapter01', 303)
    $ kg_crossfade(1.0)
    show cg kkcg_1_11 as Bustshot1 at kg_center_20
    show bg black as Bg at kg_background
    $ kg_end()

    # Chapter01:304
    $ kg_begin('Chapter01', 304)
    $ kg_filter(2.0, bloom=0.0, threshold=0.3, scatter=1.0, dof=0.0)
    $ kg_end()

    # Chapter01:305
    $ kg_begin('Chapter01', 305)
    $ kg_move_sprite('Bustshot1', kg_center_23)
    $ kg_voice_gain(1.0)
    voice "audio/voice/hina/chapter01/hina_0101_0014.opus"
    window show
    hina "「あ、揚羽蝶だ！」" id kg_chapter01_d00305

    # Chapter01:306
    $ kg_begin('Chapter01', 306)
    $ kg_filter(0.0, bloom=0, threshold=0, scatter=0, dof=0)
    $ kg_end()

    # Chapter01:307
    window show
    narration "姫菜が指差したのは、下の道路から小金井荘につながる三百段の階段。" id kg_chapter01_d00307

    # Chapter01:308
    window show
    narration "緑に覆われた階段の上を、一匹の蝶がひらひらと飛んでくる。" id kg_chapter01_d00308

    # Chapter01:310
    $ kg_begin('Chapter01', 310)
    $ kg_capture()
    $ kg_end()

    # Chapter01:311
    $ kg_begin('Chapter01', 311)
    $ kg_clear_sprites('Bustshot1', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:312
    $ kg_begin('Chapter01', 312)
    window hide None
    $ kg_crossfade(1.0)
    show cg kkcg_1_12 as Bustshot1 at kg_center_20
    show bg black as Bg at kg_background
    window hide
    $ kg_end()

    # Chapter01:313
    window show
    narration "眺めていると、蝶はそのまま庭木に舞い降りた。" id kg_chapter01_d00313

    # Chapter01:314
    window show
    narration "僕は羽を休めている蝶に黒崎さんの姿を重ねた。" id kg_chapter01_d00314

    # Chapter01:316
    $ kg_begin('Chapter01', 316)
    $ kg_capture()
    $ kg_end()

    # Chapter01:317
    $ kg_begin('Chapter01', 317)
    $ kg_clear_sprites('Bustshot1', 'Bustshot2', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:318
    $ kg_begin('Chapter01', 318)
    window hide None
    $ kg_crossfade(1.0)
    show cg kkcg_1_13 as Bustshot1 at kg_center
    show cg kkcg_1_14 as Bustshot2 at kg_center_24
    show bg black as Bg at kg_background
    window hide
    $ kg_end()

    # Chapter01:319
    window show
    narration "ふたたび飛び立った蝶。羽が陽光に照らされ、金色に輝いた瞬間――新しい住人との明るく楽しい生活が見えた気がした。" id kg_chapter01_d00319

    # Chapter01:320
    $ kg_begin('Chapter01', 320)
    $ kg_move_sprite('Bustshot1', kg_center_animated)
    $ kg_move_sprite('Bustshot2', kg_center_animated_2)
    window show
    narration "だけど――。" id kg_chapter01_d00320

    # Chapter01:321
    window show
    narration "黒崎揚羽はまるで相模湾を襲う金色の嵐だった。" id kg_chapter01_d00321

    # Chapter01:322
    window show
    narration "彼女を迎え入れた小金井荘は、揺れに揺れ、軋みに軋み。錆びついた鍵のように簡単に直ることもなく。" id kg_chapter01_d00322

    # Chapter01:323
    window show
    narration "嵐の先、晴れ渡った空の下。" id kg_chapter01_d00323

    # Chapter01:324
    window show
    narration "住人たちが手に入れたのは――かすかに輝く小さな星座だけだった。" id kg_chapter01_d00324

    # Chapter01:326
    $ kg_begin('Chapter01', 326)
    $ kg_capture()
    $ kg_end()

    # Chapter01:327
    $ kg_begin('Chapter01', 327)
    $ kg_clear_sprites('Bustshot1', 'Bg', 'Message')
    $ kg_end()

    # Chapter01:328
    $ kg_begin('Chapter01', 328)
    window hide None
    $ kg_crossfade(3.0)
    show bg white as Bustshot1 at kg_center_25
    show bg black as Bg at kg_background
    $ renpy.music.set_pause(False, channel='kogane_bgm1')
    stop kogane_bgm1 fadeout 2.0
    $ renpy.music.set_pause(False, channel='voice')
    stop voice
    window hide
    $ kg_end()

    # Chapter01:329
    $ kg_begin('Chapter01', 329)
    $ kg_release_scene('bustshot1', keep_filter=False, keep_transition=False)
    $ kg_end()

    # Chapter01:330
    $ kg_begin('Chapter01', 330)
    $ config.skipping = None
    $ kg_end()

    # Chapter01:331
    $ kg_begin('Chapter01', 331)
    $ kg_move_sprite('Bustshot1', kg_center_26)
    $ kg_end()
    if not (kg_flags['lwrk2'] == 1):
        jump kg_chapter01_p00337

    # Chapter01:333
    $ kg_begin('Chapter01', 333)
    $ mouse_visible = False
    $ kg_end()

    # Chapter01:334
    $ kg_begin('Chapter01', 334)
    window hide None
    $ kg_play_movie('movies/opening.mp4', skip=1, cover_image='images/backgrounds/common/white.webp')
    $ kg_end()
    jump kg_chapter01_p00345
label kg_chapter01_p00337 hide:
    pass
    if not (kg_flags['lwrk2'] == 2):
        jump kg_chapter01_p00343

    # Chapter01:339
    $ kg_begin('Chapter01', 339)
    $ mouse_visible = False
    $ kg_end()

    # Chapter01:340
    $ kg_begin('Chapter01', 340)
    window hide None
    $ kg_play_movie('movies/opening.mp4', skip=2, cover_image='images/backgrounds/common/white.webp')
    $ kg_end()
    jump kg_chapter01_p00345
label kg_chapter01_p00343 hide:

    # Chapter01:343
    $ kg_begin('Chapter01', 343)
    $ mouse_visible = False
    $ kg_end()

    # Chapter01:344
    $ kg_begin('Chapter01', 344)
    window hide None
    $ kg_play_movie('movies/opening.mp4', skip=1, cover_image='images/backgrounds/common/white.webp')
    $ kg_end()
    jump kg_chapter01_p00345
