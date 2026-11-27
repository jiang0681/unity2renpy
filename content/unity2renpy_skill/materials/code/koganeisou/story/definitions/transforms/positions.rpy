# Reusable at transforms; original movement parameters are retained.
define kg_background = KGTransform(**{'location': {'x': 960.0,
              'y': 540.0,
              'pivotX': -0.5,
              'pivotY': -0.5,
              'scale': 1.0,
              'alpha': 1.0,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absAlpha': 1},
 'animation': [{}]})
define kg_center = KGTransform(**{'location': {'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_3 = KGTransform(**{'location': {'order': 750, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 750, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_13 = KGTransform(**{'location': {'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_20 = KGTransform(**{'location': {'order': 780, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 780, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_7 = KGTransform(**{'location': {'x': 1420.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_out_4 = KGTransform(**{'location': {}, 'movements': [{'absAlpha': 1}]})
define kg_center_24 = KGTransform(**{'location': {'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_25 = KGTransform(**{'location': {'order': 200, 'absX': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_28 = KGTransform(**{'location': {'y': -90.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_32 = KGTransform(**{'location': {'y': -150.0,
              'scale': 0.78688526,
              'order': 100,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_13 = KGTransform(**{'location': {'x': -440.0, 'y': -110.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_16 = KGTransform(**{'location': {'x': 120.0, 'y': -40.0, 'order': 350, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 350, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_17 = KGTransform(**{'location': {'x': 40.0, 'y': -320.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_36 = KGTransform(**{'location': {'order': 150, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 150, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_37 = KGTransform(**{'location': {'order': 250, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 250, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_40 = KGTransform(**{'location': {'y': -90.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_41 = KGTransform(**{'location': {'y': -280.0,
              'rotation': 0.08726647,
              'order': 300,
              'absX': 1,
              'absY': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_42 = KGTransform(**{'location': {'y': -280.0,
              'rotation': 0.08726647,
              'order': 250,
              'absX': 1,
              'absY': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 250, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_14 = KGTransform(**{'location': {'x': -50.0, 'y': -280.0, 'order': 350, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 350, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_15 = KGTransform(**{'location': {'x': -50.0, 'y': -280.0, 'order': 150, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 150, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_43 = KGTransform(**{'location': {'y': -280.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_52 = KGTransform(**{'location': {'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_18 = KGTransform(**{'location': {'x': 1050.0, 'y': -230.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_19 = KGTransform(**{'location': {'x': 1050.0, 'y': -230.0, 'order': 250, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 250, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_20 = KGTransform(**{'location': {'x': 1050.0, 'y': -230.0, 'order': 350, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 350, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_21 = KGTransform(**{'location': {'x': 1050.0, 'y': -230.0, 'order': 150, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 150, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_22 = KGTransform(**{'location': {'x': 1050.0, 'y': -230.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_16 = KGTransform(**{'location': {'x': -150.0, 'y': -230.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_17 = KGTransform(**{'location': {'x': -150.0, 'y': -230.0, 'order': 250, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 250, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_18 = KGTransform(**{'location': {'x': -150.0, 'y': -230.0, 'order': 350, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 350, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_19 = KGTransform(**{'location': {'x': -150.0, 'y': -230.0, 'order': 150, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 150, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_20 = KGTransform(**{'location': {'x': -150.0, 'y': -230.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_21 = KGTransform(**{'location': {'x': -240.0, 'y': -90.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_23 = KGTransform(**{'location': {'x': 240.0, 'y': -90.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_65 = KGTransform(**{'location': {'order': 760, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 760, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_67 = KGTransform(**{'location': {'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_68 = KGTransform(**{'location': {'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_69 = KGTransform(**{'location': {'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_26 = KGTransform(**{'location': {'x': -240.0,
              'y': -90.0,
              'scale': 1.0,
              'order': 300,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_27 = KGTransform(**{'location': {'x': 240.0,
              'y': -90.0,
              'scale': 1.0,
              'order': 200,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_27 = KGTransform(**{'location': {'x': -100.0,
              'y': -90.0,
              'scale': 1.0,
              'order': 300,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_28 = KGTransform(**{'location': {'x': 100.0,
              'y': -90.0,
              'scale': 1.0,
              'order': 200,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_29 = KGTransform(**{'location': {'x': -240.0, 'y': -90.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_82 = KGTransform(**{'location': {'y': -270.0,
              'scale': 0.78688526,
              'order': 300,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_32 = KGTransform(**{'location': {'x': -240.0, 'y': -90.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_94 = KGTransform(**{'location': {'order': 600, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 600, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_95 = KGTransform(**{'location': {'order': 550, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 550, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_99 = KGTransform(**{'location': {'y': -90.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_32 = KGTransform(**{'location': {'x': 1420.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_33 = KGTransform(**{'location': {'x': -240.0, 'y': -150.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_35 = KGTransform(**{'location': {'x': 1420.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_111 = KGTransform(**{'location': {'y': -90.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_37 = KGTransform(**{'location': {'x': -1920.0, 'order': 760, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 760, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_127 = KGTransform(**{'location': {'y': -90.0, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_128 = KGTransform(**{'location': {'y': -90.0,
              'scale': 1.0,
              'order': 200,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_44 = KGTransform(**{'location': {'x': 240.0, 'y': -90.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_45 = KGTransform(**{'location': {'x': 360.0, 'y': -90.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_44 = KGTransform(**{'location': {'x': -360.0, 'y': -90.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_46 = KGTransform(**{'location': {'x': 600.0, 'y': -90.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_45 = KGTransform(**{'location': {'x': -1400.0, 'y': -90.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_47 = KGTransform(**{'location': {'x': 550.0, 'y': 300.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_136 = KGTransform(**{'location': {'y': -100.0, 'order': 350, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 350, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_47 = KGTransform(**{'location': {'x': -1920.0, 'y': -100.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_137 = KGTransform(**{'location': {'y': -100.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_143 = KGTransform(**{'location': {'y': -150.0,
              'scale': 0.78688526,
              'order': 500,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_52 = KGTransform(**{'location': {'x': 40.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_54 = KGTransform(**{'location': {'x': 360.0,
              'y': -270.0,
              'scale': 0.78688526,
              'order': 300,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_155 = KGTransform(**{'location': {'y': -1365.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_157 = KGTransform(**{'location': {'order': 550, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 550, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_61 = KGTransform(**{'location': {'x': 500.0, 'y': 300.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_51 = KGTransform(**{'location': {'x': -680.0, 'y': -80.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_161 = KGTransform(**{'location': {'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_169 = KGTransform(**{'location': {'y': -150.0,
              'scale': 0.78688526,
              'order': 400,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_183 = KGTransform(**{'location': {'y': -1800.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_66 = KGTransform(**{'location': {'x': -620.0, 'y': -90.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_75 = KGTransform(**{'location': {'x': 220.0, 'y': -90.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_195 = KGTransform(**{'location': {'y': -759.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_197 = KGTransform(**{'location': {'order': 400, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_79 = KGTransform(**{'location': {'x': 711.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_80 = KGTransform(**{'location': {'x': 164.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_206 = KGTransform(**{'location': {'y': -100.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_207 = KGTransform(**{'location': {'y': -100.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_208 = KGTransform(**{'location': {'order': 320, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 320, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_209 = KGTransform(**{'location': {'y': -100.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_81 = KGTransform(**{'location': {'x': 2200.0, 'y': -100.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_214 = KGTransform(**{'location': {}, 'animation': [{}]})
define kg_center_217 = KGTransform(**{'location': {'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 0.25, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_85 = KGTransform(**{'location': {'x': 240.0, 'y': -90.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_86 = KGTransform(**{'location': {'x': 240.0, 'y': -90.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_69 = KGTransform(**{'location': {'x': -960.0,
              'y': 1080.0,
              'pivotX': 0.5,
              'pivotY': -1.0,
              'scale': 1.0,
              'alpha': 0.5,
              'order': 200,
              'absX': 1,
              'absY': 1,
              'absOriginX': 1,
              'absOriginY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absAlpha': 1,
              'absOrder': 1},
 'movements': [{'alpha': 0.5, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_71 = KGTransform(**{'location': {'x': -1500.0, 'y': 200.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_72 = KGTransform(**{'location': {'x': -2200.0, 'y': 200.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_225 = KGTransform(**{'location': {'y': -100.0, 'order': 700, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 700, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_226 = KGTransform(**{'location': {'y': -100.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_248 = KGTransform(**{'location': {'y': -1589.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_256 = KGTransform(**{'location': {'y': -181.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_260 = KGTransform(**{'location': {'y': -150.0,
              'scale': 0.78688526,
              'order': 400,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_104 = KGTransform(**{'location': {'x': 562.0, 'y': 150.0, 'order': 180, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 180, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_105 = KGTransform(**{'location': {'x': 562.0, 'y': 150.0, 'order': 120, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 120, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_106 = KGTransform(**{'location': {'x': 600.0, 'y': 420.0, 'order': 170, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 170, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_286 = KGTransform(**{'location': {}, 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
define kg_center_289 = KGTransform(**{'location': {'y': -150.0,
              'scale': 0.78688526,
              'order': 200,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_97 = KGTransform(**{'location': {'x': -380.0, 'y': -460.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_98 = KGTransform(**{'location': {'x': -360.0, 'y': -90.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_109 = KGTransform(**{'location': {'x': 360.0, 'y': -90.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_302 = KGTransform(**{'location': {'y': -90.0, 'order': 600, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 600, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_303 = KGTransform(**{'location': {'y': -100.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_113 = KGTransform(**{'location': {'x': 1920.0, 'y': -100.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_313 = KGTransform(**{'location': {'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_314 = KGTransform(**{'location': {'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_315 = KGTransform(**{'location': {'y': -650.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_320 = KGTransform(**{'location': {'order': 600, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 600, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_112 = KGTransform(**{'location': {'x': -698.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_113 = KGTransform(**{'location': {'x': -711.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_119 = KGTransform(**{'location': {'x': 750.0, 'y': -90.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_114 = KGTransform(**{'location': {'x': -750.0, 'y': -90.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_331 = KGTransform(**{'location': {'order': 700, 'absX': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 0.296875, 'order': 700, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_128 = KGTransform(**{'location': {'x': -360.0, 'y': -90.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_342 = KGTransform(**{'location': {'order': 700, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 700, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_137 = KGTransform(**{'location': {'x': 360.0, 'y': -90.0, 'order': 300, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_130 = KGTransform(**{'location': {'x': -600.0, 'order': 150, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 150, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_348 = KGTransform(**{'location': {'order': 350, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 350, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_138 = KGTransform(**{'location': {'x': 800.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_351 = KGTransform(**{'location': {'order': 650, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 650, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_353 = KGTransform(**{'location': {'y': -150.0,
              'scale': 0.78688526,
              'order': 700,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 700, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_370 = KGTransform(**{'location': {'y': -1427.0, 'order': 700, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 700, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_372 = KGTransform(**{'location': {'y': -180.0, 'order': 100, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 100, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_377 = KGTransform(**{'location': {'y': -150.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_387 = KGTransform(**{'location': {'y': -1800.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_150 = KGTransform(**{'location': {'x': -240.0, 'y': -90.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_390 = KGTransform(**{'location': {'y': -90.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_399 = KGTransform(**{'location': {'y': -150.0,
              'scale': 0.78688526,
              'order': 300,
              'absX': 1,
              'absY': 1,
              'absScale': 1,
              'absRotation': 1,
              'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 300, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_155 = KGTransform(**{'location': {'x': 398.0, 'y': -179.0, 'order': 250, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 250, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_156 = KGTransform(**{'location': {'x': 662.0, 'y': 200.0, 'order': 150, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 150, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_157 = KGTransform(**{'location': {'x': 662.0, 'y': 200.0, 'order': 170, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 170, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_165 = KGTransform(**{'location': {'x': 570.0, 'y': -90.0, 'order': 200, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_161 = KGTransform(**{'location': {'x': -320.0, 'y': -90.0, 'order': 700, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 700, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_417 = KGTransform(**{'location': {'y': -90.0, 'order': 720, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 720, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_162 = KGTransform(**{'location': {'x': -790.0, 'y': -90.0, 'order': 400, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 400, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_163 = KGTransform(**{'location': {'x': -480.0, 'y': -90.0, 'order': 600, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 600, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_166 = KGTransform(**{'location': {'x': 340.0, 'y': -90.0, 'order': 500, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 500, 'absAlpha': 1, 'absOrder': 1}]})
define kg_right_167 = KGTransform(**{'location': {'x': 820.0, 'y': -90.0, 'order': 250, 'absX': 1, 'absY': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'alpha': 1.0, 'order': 250, 'absAlpha': 1, 'absOrder': 1}]})
define kg_center_419 = KGTransform(**{'location': {'order': 200, 'absX': 1, 'absRotation': 1, 'absOrder': 1},
 'movements': [{'order': 200, 'absAlpha': 1, 'absOrder': 1}]})
define kg_left_164 = KGTransform(**{'location': {'x': -1420.0, 'absX': 1, 'absY': 1, 'absRotation': 1},
 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
define kg_right_169 = KGTransform(**{'location': {'x': 1420.0, 'absX': 1, 'absY': 1, 'absRotation': 1},
 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
define kg_center_423 = KGTransform(**{'location': {'absX': 1, 'absY': 1, 'absRotation': 1}, 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
define kg_right_170 = KGTransform(**{'location': {'x': 164.0, 'absX': 1, 'absY': 1, 'absRotation': 1},
 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
define kg_center_445 = KGTransform(**{'location': {'y': -1365.0, 'absX': 1, 'absY': 1, 'absRotation': 1},
 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
define kg_center_450 = KGTransform(**{'location': {'y': -759.0, 'absX': 1, 'absY': 1, 'absRotation': 1},
 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
define kg_right_171 = KGTransform(**{'location': {'x': 711.0, 'absX': 1, 'absY': 1, 'absRotation': 1},
 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
define kg_center_457 = KGTransform(**{'location': {'y': -1589.0, 'absX': 1, 'absY': 1, 'absRotation': 1},
 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
define kg_center_464 = KGTransform(**{'location': {'y': -1396.0, 'absX': 1, 'absY': 1, 'absRotation': 1},
 'movements': [{'alpha': 1.0, 'absAlpha': 1}]})
