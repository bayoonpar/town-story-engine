"""Prop library metadata (no Blender). The geometry lives in render/proplib.py; this file says how big each prop is,
whether it can be held, how a hand holds it, and where the furniture surfaces are in each set.

Use in plan.json:
    "props": [{"prop": "cookie_jar", "on": "dining_table", "x": -3},            # sits on the table top
              {"prop": "lamp_broken", "pos": [1.6, -1.0, 0], "yaw": 30}]        # on the floor
    {"who": "leo", "do": "hold", "item": "controller", "at": "w2", "until": "w9"}   # in the right hand
"""

# name: size (x, y, z studs, base at z=0, front = +y), hand: can be held. Held items use the classic Roblox tool
# hold: the right arm points forward and the item sits upright in the fist, its front (+y) pointing away from the
# body (grip computed by grip()). Optional per-item "grip" (x, y, z in arm space) / "hold_rot" overrides.
PROPS = {
    # hand props
    "controller":   dict(size=(1.4, 0.8, 0.45), hand=True),
    "mug":          dict(size=(0.9, 0.7, 0.9), hand=True),
    "knife":        dict(size=(0.25, 2.0, 0.12), hand=True),
    "soda":         dict(size=(0.55, 0.55, 1.0), hand=True),
    "toothbrush":   dict(size=(0.18, 1.5, 0.2), hand=True),
    "ticket":       dict(size=(1.0, 0.04, 0.55), hand=True),
    "remote":       dict(size=(0.4, 1.3, 0.18), hand=True),
    "cookie":       dict(size=(0.6, 0.6, 0.15), hand=True),
    "pizza_slice":  dict(size=(1.0, 1.4, 0.15), hand=True),
    "homework":     dict(size=(1.3, 1.7, 0.12), hand=True),
    "phone":        dict(size=(0.55, 0.12, 0.95), hand=True),          # built in blender_render._hand_item
    "camera":       dict(size=(1.0, 0.6, 0.65), hand=True),
    # table / floor props
    "lamp":         dict(size=(1.4, 1.4, 3.2)),
    "lamp_broken":  dict(size=(3.0, 2.4, 0.6)),
    "mud":          dict(size=(4.5, 3.5, 0.06)),
    "cookie_jar":   dict(size=(1.3, 1.3, 1.7)),
    "plates_broken": dict(size=(3.2, 2.6, 0.2)),
    "plate_stack":  dict(size=(1.6, 1.6, 0.7)),
    "pizza_box":    dict(size=(2.4, 2.4, 0.5), hand=True),          # held flat, like a tray
    "nest":         dict(size=(1.8, 1.8, 0.7)),
    "night_light":  dict(size=(0.5, 0.25, 0.7)),
    "homework_desk": dict(size=(2.2, 1.6, 0.2)),
    "console":      dict(size=(3.0, 1.6, 2.6)),
    "skateboard":   dict(size=(0.9, 2.8, 0.45)),
    "bike":         dict(size=(0.7, 4.6, 3.0)),
    "swing_set":    dict(size=(10.0, 4.0, 7.0)),
    "bleachers":    dict(size=(12.0, 6.0, 4.5)),
    "stairs":       dict(size=(5.0, 6.0, 3.0)),
    "remote_floor": dict(size=(0.4, 1.3, 0.18)),
    "tray":         dict(size=(1.8, 1.3, 0.55), hand=True),
    # cooties (2026-11-19)
    "marker":       dict(size=(0.5, 0.5, 2.7), hand=True),
    "pool_noodle":  dict(size=(0.64, 5.0, 0.64), hand=True, grip=(0.0, 0.0, -1.7)),
    "oven_mitt":    dict(size=(0.9, 0.7, 1.0), hand=True),
    "mailbag":      dict(size=(1.5, 0.6, 1.4), hand=True),
    "microphone":   dict(size=(1.2, 1.2, 4.9)),
    "soccer_ball":  dict(size=(1.3, 1.3, 1.3)),
    "cereal_bowl":  dict(size=(1.6, 1.6, 0.7)),
    "wedding_arch": dict(size=(8.0, 1.0, 7.8)),
    "rocking_chair": dict(size=(2.2, 2.8, 4.0)),
    "shelf_photo":  dict(size=(3.0, 0.9, 1.4)),
    "sandbox":      dict(size=(9.0, 8.4, 0.9)),
    "slide":        dict(size=(3.0, 11.0, 6.4)),
    "jungle_gym":   dict(size=(6.4, 3.4, 5.0)),
    "exam_bed":     dict(size=(2.7, 6.1, 3.2)),
    "medical_cabinet": dict(size=(4.1, 1.7, 5.2)),
    # the maze (2026-11-20)
    "maze_door":    dict(size=(7.4, 2.0, 36.0)),
    "maze_slab":    dict(size=(16.0, 3.0, 36.0)),
    "door_leaf":    dict(size=(3.6, 0.4, 5.6)),
    "statue_broken": dict(size=(4.4, 4.4, 8.4)),
    "puddle":       dict(size=(4.4, 4.4, 0.1)),
    "fallen_slab":  dict(size=(9.0, 7.0, 7.5)),
    "map_paper":    dict(size=(1.5, 0.05, 1.15), hand=True),
    "map_stack":    dict(size=(2.6, 2.0, 9.8)),
    "map_pile":     dict(size=(3.0, 2.0, 0.4)),
    "pizza_box_open": dict(size=(2.4, 2.4, 2.6), hand=True),
    "finish_ribbon": dict(size=(8.4, 0.6, 4.8)),
    # golf (render/golf_kit.py). Clubs continue the arm: grip in the fist, head at the far end
    "golf_ball":    dict(size=(0.72, 0.72, 0.72)),
    "golf_tee_peg": dict(size=(0.24, 0.24, 0.3)),
    "golf_club":    dict(size=(0.4, 1.0, 3.4), hand=True, grip=(-0.25, 0.0, -0.75), hold_rot=(180.0, 0.0, 0.0)),
    "golf_club_wrong":    dict(size=(0.4, 1.0, 3.4), hand=True, grip=(-0.25, 0.0, -0.75), hold_rot=(180.0, 0.0, 0.0)),
    "golf_putter":  dict(size=(0.3, 1.0, 3.4), hand=True, grip=(-0.25, 0.0, -0.75), hold_rot=(180.0, 0.0, 0.0)),
    "golf_rake":    dict(size=(1.9, 0.3, 3.6), hand=True, grip=(-0.25, 0.0, -0.75), hold_rot=(180.0, 0.0, 0.0)),
    "golf_flag":    dict(size=(1.0, 0.3, 9.0)),
    "handbag":      dict(size=(3.8, 1.9, 4.0)),
    "handbag_open": dict(size=(3.8, 2.2, 4.0)),
    "bucket_sand":  dict(size=(2.6, 2.6, 2.4)),
    "big_nest":     dict(size=(5.6, 4.8, 1.2)),
    "big_egg":      dict(size=(3.0, 3.0, 3.8)),
    "big_egg_cracked": dict(size=(3.0, 3.0, 3.8)),
    "sandwich":     dict(size=(1.9, 1.8, 0.95), hand=True),
    "mayor_hat":    dict(size=(2.3, 2.3, 1.4), hand=True),
    "windmill_sails": dict(size=(0.9, 15.0, 15.0)),
    "golf_cart":    dict(size=(3.8, 6.4, 6.1)),
    "frog":         dict(size=(2.2, 2.4, 2.0)),
    "scorecard":    dict(size=(1.7, 0.06, 1.25), hand=True),
    "fish":         dict(size=(3.4, 0.8, 1.4)),
    "big_pencil":   dict(size=(4.8, 0.6, 0.6)),
    "shoe":         dict(size=(1.9, 0.8, 1.25)),
    "chick_wing":   dict(size=(7.0, 5.4, 0.1)),
    "big_shadow":   dict(size=(9.0, 7.0, 0.05)),
    "cloud":        dict(size=(8.0, 3.0, 3.0)),
    "egg_shell":    dict(size=(3.0, 3.0, 1.9)),
    "ball_pile":    dict(size=(4.6, 3.8, 2.4)),
    "school_mini":  dict(size=(12.4, 7.2, 8.7)),
    "pizza_shop":   dict(size=(10.0, 7.4, 11.0)),
    "mulligan":     dict(size=(1.9, 0.1, 1.3), hand=True),
    "mohawk":       dict(size=(0.6, 2.0, 1.6)),
    "feather_arms": dict(size=(6.8, 0.5, 2.4)),
    "big_wings":    dict(size=(12.0, 0.6, 5.5)),
    "nose_beak":    dict(size=(1.3, 2.4, 1.3)),
    "bus":          dict(size=(38.0, 8.6, 10.5)),
    "splash":       dict(size=(4.4, 4.4, 4.6)),
    "sand_pile":    dict(size=(5.6, 4.6, 1.5)),
    # mini golf (render/mini_kit.py)
    "lunchbox":     dict(size=(4.4, 3.0, 3.6)),
    "cupcake":      dict(size=(3.9, 3.9, 5.6)),
    "croc_tooth":   dict(size=(3.8, 3.4, 6.5)),
    "mouth_teeth":  dict(size=(29.0, 3.8, 5.0)),
    # football (render/football_kit.py)
    "red_card":     dict(size=(1.3, 0.12, 1.8), hand=True, grip=(0.0, 0.0, -0.95), hold_rot=(180.0, 0.0, 0.0)),
    "yellow_card":  dict(size=(1.3, 0.12, 1.8), hand=True, grip=(0.0, 0.0, -0.95), hold_rot=(180.0, 0.0, 0.0)),
    "gold_whistle": dict(size=(0.7, 1.2, 0.9), hand=True),
    "ball_dave":    dict(size=(1.44, 1.6, 1.44)),
    "ball_nan":     dict(size=(1.8, 1.6, 1.6)),
    "ball_nan_joy": dict(size=(1.8, 1.6, 1.6)),
    "gate_frame":   dict(size=(13.0, 2.0, 13.8)),
    "gate_leaf":    dict(size=(4.4, 0.4, 10.5)),
    "brick_wall":   dict(size=(9.4, 1.1, 10.6)),
    "goal_net":     dict(size=(13.2, 3.4, 7.0)),
    "chalk_line":   dict(size=(26.0, 0.75, 0.1)),
    "paint_roller": dict(size=(1.8, 3.2, 3.6)),
    "offside_chart": dict(size=(6.4, 0.6, 7.0)),
    # swimming (render/swim_kit.py). Water is listed as flat, so it never counts as something in the way.
    "bug_net":      dict(size=(2.7, 2.7, 7.7), hand=True, grip=(0.0, 0.0, -1.7)),
    "bfly_wings": dict(size=(3.0, 0.6, 4.0)),
    "jar": dict(size=(2.5, 2.5, 3.9)),
    "jar_open": dict(size=(2.5, 2.5, 3.4)),
    "jar_kai": dict(size=(2.5, 2.5, 3.9)),
    "jar_milo": dict(size=(2.5, 2.5, 3.4)),
    "jar_lid": dict(size=(2.4, 2.4, 0.5)),
    "jar_heap": dict(size=(12, 4, 6)),
    "pool_water": dict(size=(28, 30, 0.1)),
    "pool_water_night": dict(size=(28, 30, 0.1)),
    "flood_water": dict(size=(36, 52, 0.1)),
    "town_water": dict(size=(280, 150, 0.1)),
    "big_wave": dict(size=(27, 8, 6.4)),
    "whirl": dict(size=(9, 9, 0.2)),
    "bubbles": dict(size=(3, 2, 5)),
    "rain_curtain": dict(size=(1, 1, 0.1)),
    "magic_puff": dict(size=(4.6, 3.6, 5.6)),
    "bfly_blue": dict(size=(3.0, 0.6, 4.0)),
    "picket_fence": dict(size=(11.0, 0.5, 3.0)),
    "foam": dict(size=(5.0, 5.0, 0.2)),
    "float_board": dict(size=(2.6, 0.5, 3.8)),
    "float_blue": dict(size=(2.6, 0.5, 3.8)),
    "flippers": dict(size=(2.6, 4.4, 0.5)),
    "dog_lead": dict(size=(4.4, 0.3, 0.2)),
    "wave_lever": dict(size=(4.4, 1.8, 4.6)),
    "lever_arm": dict(size=(1.2, 1.2, 4.2)),
    "big_plug": dict(size=(3.8, 3.8, 7.4)),
    "old_sign": dict(size=(13, 0.8, 10.4)),
    "old_sign_free": dict(size=(13, 0.8, 10.4)),
    "old_sign_style": dict(size=(13, 0.8, 10.4)),
    "milo_dog": dict(size=(1.5, 4.4, 3.6)),
    "milo_dog_bow": dict(size=(1.5, 4.4, 3.6)),
    "teacher_dog": dict(size=(1.4, 4.4, 3.2)),
    "mayor_dog": dict(size=(1.7, 4.4, 4.1)),
    "croc_eyes": dict(size=(8.4, 1.2, 3)),
    "jax_fish": dict(size=(2, 4, 2)),
    "fish_bowl": dict(size=(6.2, 6.2, 5.5)),
    "lane_float": dict(size=(1.6, 2.2, 2)),
    "swim_croc": dict(size=(11, 24.5, 10)),
    "swim_croc_shut": dict(size=(11, 24.5, 9)),
    "swim_croc_open": dict(size=(11, 24.5, 11)),
    "swim_croc_wide": dict(size=(11, 24.5, 12)),
    "fly_kai": dict(size=(2.0, 0.5, 2.4)),
    "fly_kai_scared": dict(size=(2.0, 0.5, 2.4)),
    "fly_kai_sad": dict(size=(2.0, 0.5, 2.4)),
    "fly_baker": dict(size=(2.0, 0.5, 2.4)),
    "fly_postman": dict(size=(2.0, 0.5, 2.4)),
    "fly_mia": dict(size=(2.0, 0.5, 2.4)),
    "fly_mayor": dict(size=(2.0, 0.5, 2.4)),
    "fly_zoe": dict(size=(2.0, 0.5, 2.4)),
    "fly_gary": dict(size=(2.0, 0.5, 2.4)),
    "jar_baker": dict(size=(2.5, 2.5, 3.9)),
    "jar_postman": dict(size=(2.5, 2.5, 3.9)),
    "jar_mia": dict(size=(2.5, 2.5, 3.9)),
    "jar_mayor": dict(size=(2.5, 2.5, 3.9)),
    "jar_kai_in": dict(size=(2.5, 2.5, 3.9)),
    "jar_zoe": dict(size=(2.5, 2.5, 3.9)),
    "jar_gary": dict(size=(2.5, 2.5, 3.9)),
    # tennis (render/tennis_kit.py)
    "ace_dog":      dict(size=(1.7, 5.0, 3.0)),
    "collar":       dict(size=(1.5, 1.6, 0.4)),
    "tiny_heart":   dict(size=(1.6, 0.5, 1.4)),
    "tennis_ball":  dict(size=(0.9, 0.9, 0.9)),
    "big_ball":     dict(size=(3.6, 3.6, 3.6)),
    "ace_ball":     dict(size=(3.0, 3.0, 3.0)),
    "tennis_basketball": dict(size=(2.0, 2.0, 2.0)),
    "racket":       dict(size=(1.6, 0.2, 3.3), hand=True, grip=(-0.05, 0.0, -0.85), hold_rot=(180.0, 0.0, 0.0)),
    "racket_jax":   dict(size=(1.6, 0.2, 3.3), hand=True, grip=(-0.05, 0.0, -0.85), hold_rot=(180.0, 0.0, 0.0)),
    "bathtub":      dict(size=(7.0, 4.9, 4.2)),
    "house_walls":  dict(size=(13.5, 8.8, 9.2)),
    "house_roof":   dict(size=(15.0, 10.6, 15.0)),
    "house_mini":   dict(size=(15.0, 10.6, 15.0)),
    "house_window": dict(size=(16.0, 6.0, 12.8)),
    "house_door":   dict(size=(15.0, 6.0, 12.8)),
    "door_slab":    dict(size=(3.7, 0.4, 6.9)),
    "bakery":       dict(size=(10.4, 7.6, 12.0)),
    "ice_van":      dict(size=(10.8, 4.9, 12.5)),
    "rule_book":    dict(size=(8.8, 0.9, 6.2)),
    "rule_page":    dict(size=(9.4, 0.5, 9.4)),
    "paint_bucket": dict(size=(2.3, 2.3, 2.4)),
    "white_splat":  dict(size=(5.5, 5.5, 0.1)),
    "out_puff":     dict(size=(5.0, 4.0, 5.5)),
    "moustache":    dict(size=(1.8, 0.4, 0.6)),
    "glasses":      dict(size=(2.5, 1.6, 1.2)),
    "big_cake":     dict(size=(6.4, 6.4, 6.0)),
    "cake_boom":    dict(size=(8.4, 7.0, 6.0)),
    "cream":        dict(size=(2.8, 1.0, 5.0)),
    "bread":        dict(size=(1.6, 0.8, 0.6), hand=True),
    "broccoli":     dict(size=(1.1, 1.1, 1.5), hand=True),
    "cloth":        dict(size=(1.0, 0.3, 1.0), hand=True),
    "cake_crumb":   dict(size=(0.4, 0.3, 0.4)),
    "name_list":    dict(size=(3.4, 0.4, 4.2)),
    "red_strike":   dict(size=(2.9, 0.1, 0.4)),
    "coin_jar":     dict(size=(1.6, 1.6, 2.2)),
    "snow_cap":     dict(size=(60.0, 40.0, 11.0)),
    "sun_big":      dict(size=(7.0, 1.0, 7.0)),
    "pit":          dict(size=(5.4, 5.4, 0.3)),
    "football":     dict(size=(1.44, 1.44, 1.44)),
    "giant_red_card": dict(size=(5.5, 0.6, 7.9)),
    "giant_yellow_card": dict(size=(5.5, 0.6, 7.9)),
    "red_puff":     dict(size=(4.6, 3.6, 5.6)),
    "black_puff":     dict(size=(4.6, 3.6, 5.6)),
    "nan_scarf":    dict(size=(6.0, 2.0, 1.0)),
    "ref_hat":      dict(size=(2.9, 2.9, 1.3)),
    "music_note":   dict(size=(2.0, 0.5, 2.7)),
    "shout_ring":   dict(size=(2.0, 0.2, 2.0)),
    "cobweb":       dict(size=(2.5, 0.2, 2.5)),
    "fans":         dict(size=(12.5, 3.4, 5.6)),
    "fans2":        dict(size=(12.5, 3.4, 5.6)),
    # mini golf, episodes 2-5 (render/mini_kit2.py)
    "ball_mom":     dict(size=(5.0, 5.0, 5.0)),
    "ball_note":    dict(size=(5.0, 5.0, 5.0)),
    "cupcake_flat": dict(size=(5.2, 5.2, 1.7)),
    "lunchbox_flat": dict(size=(5.2, 3.4, 0.9)),
    "ruler":        dict(size=(2.6, 13.0, 0.3)),
    "tee_board":    dict(size=(3.0, 10.0, 2.0)),
    "sand_swirl":   dict(size=(8.6, 8.6, 0.2)),
    "big_crown":    dict(size=(5.6, 5.6, 4.0)),
    "chef_hat":     dict(size=(2.4, 2.4, 2.6)),
    "wig":          dict(size=(3.2, 3.2, 2.6)),
    "big_cookie":   dict(size=(4.6, 0.8, 4.6)),
    "matchbox_bed": dict(size=(6.6, 3.4, 1.8)),
    "pencil_leg":   dict(size=(5.8, 1.8, 1.3)),
    "pencil_legs":  dict(size=(2.8, 1.8, 4.6)),
    "dad_watch":    dict(size=(1.8, 2.4, 2.0)),
    "night_window": dict(size=(12.0, 3.0, 8.8)),
    # basketball (render/hoops_kit.py)
    "basketball":   dict(size=(1.5, 1.5, 1.5)),
    "dad_ball":     dict(size=(1.5, 1.5, 1.5)),
    "shot_clock":   dict(size=(22.0, 1.8, 27.2)),
    "shot_clock_off": dict(size=(22.0, 1.8, 27.2)),
    "shot_clock_zero": dict(size=(22.0, 1.8, 27.2)),
    "moon_footprint": dict(size=(7.0, 15.6, 0.3)),
    "giant_legs":   dict(size=(10.6, 9.0, 24.0)),
    # basketball, episodes 2-5 (render/hoops_kit2.py)
    "big_moon":     dict(size=(30.0, 30.0, 30.0)),
    "flat_ball":    dict(size=(1.9, 1.9, 0.7)),
    "ball_mountain": dict(size=(13.0, 10.0, 8.4)),
    "zeke_ball":    dict(size=(1.5, 1.5, 1.5)),
    "donut":        dict(size=(4.7, 1.8, 4.7)),
    "old_sock":     dict(size=(1.6, 3.0, 4.0)),
    "mailbox":      dict(size=(1.7, 2.4, 4.1)),
    "mailbox_flat": dict(size=(4.4, 5.0, 0.3)),
    "car_flat":     dict(size=(6.4, 7.0, 0.6)),
    "clock_2000": dict(size=(22.0, 1.8, 27.2)),
    "clock_0200": dict(size=(22.0, 1.8, 27.2)),
    "clock_0010m": dict(size=(22.0, 1.8, 27.2)),
    "clock_0024": dict(size=(22.0, 1.8, 27.2)),
    "clock_0010": dict(size=(22.0, 1.8, 27.2)),
    "clock_0005": dict(size=(22.0, 1.8, 27.2)),
    "clock_0004": dict(size=(22.0, 1.8, 27.2)),
    "clock_0003": dict(size=(22.0, 1.8, 27.2)),
    "clock_0002": dict(size=(22.0, 1.8, 27.2)),
    "clock_0001": dict(size=(22.0, 1.8, 27.2)),
    # boxing (render/box_kit.py)
    "ice_block": dict(size=(5.6, 4.8, 5.2)),
    "ice_tall": dict(size=(5.2, 3.4, 6.9)),
    "ice_long": dict(size=(7.6, 5.0, 2.9)),
    "ice_shards": dict(size=(7.0, 5.0, 5.4)),
    "big_bell": dict(size=(6.6, 2.6, 7.6)),
    "bell_frame": dict(size=(6.6, 2.6, 7.6)),
    "bell_loose": dict(size=(3.8, 3.8, 3.8)),
    "ring_lamp": dict(size=(24.0, 14.0, 21.4)),
    "ring_lamp_on": dict(size=(24.0, 14.0, 21.4)),
    "pull_rope": dict(size=(1.2, 1.2, 19.0)),
    "tangle":    dict(size=(3.4, 2.0, 1.5)),
    "banana": dict(size=(3.0, 3.0, 1.2)),
    "towel": dict(size=(3.6, 1.0, 2.6)),
    "shadow_hand": dict(size=(11.0, 13.0, 2.4)),
    "tiny_steps": dict(size=(9.4, 1.0, 0.1)),
    "bow": dict(size=(1.8, 0.4, 1.4)),
    "long_lace": dict(size=(8.0, 1.2, 0.3)),
    "shadow_finger": dict(size=(18.0, 5.8, 5.0)),
    "clock_4": dict(size=(6.0, 0.8, 6.0)),
    "clock_5": dict(size=(6.0, 0.8, 6.0)),
    "freezer_open": dict(size=(6.6, 6.0, 10.8)),
    "freezer_shut": dict(size=(6.0, 4.6, 10.8)),
    "flat_mayor": dict(size=(6.0, 6.0, 0.2)),
    "flat_mom": dict(size=(6.0, 6.0, 0.2)),
    "flat_teacher": dict(size=(6.0, 6.0, 0.2)),
    "flat_fogg": dict(size=(6.0, 6.0, 0.2)),
    "flat_jax": dict(size=(6.0, 6.0, 0.2)),
    "flat_jax_wave": dict(size=(6.0, 6.0, 0.2)),
    "flat_jax_up": dict(size=(6.0, 6.0, 0.2)),
    "flat_milo": dict(size=(6.0, 6.0, 0.2)),
    "shade_milo": dict(size=(6.0, 6.0, 0.2)),
    "shade_milo_eyes": dict(size=(6.0, 6.0, 0.2)),
    "shade_jax": dict(size=(6.0, 6.0, 0.2)),
    "flat_kai": dict(size=(6.0, 6.0, 0.2)),
    "flat_baker": dict(size=(6.0, 6.0, 0.2)),
    "shade_mom": dict(size=(6.0, 6.0, 0.2)),
    "shade_mayor": dict(size=(6.0, 6.0, 0.2)),
    # the true golf story of 1913 (render/bag_kit.py)
    "golf_bag": dict(size=(1.8, 1.8, 7.0)),
    "bag_back": dict(size=(2.6, 2.4, 7.4)),
    "leg_harry": dict(size=(4.3, 7.2, 30.0)),
    "leg_ted": dict(size=(4.3, 7.2, 30.0)),
    "rule_board": dict(size=(9.6, 0.9, 11.4)),
    "score_board": dict(size=(9.8, 0.9, 13.0)),
    "low_board": dict(size=(9.6, 0.9, 8.4)),
    "gold_cup": dict(size=(3.6, 2.2, 3.6)),
    "silver_cup": dict(size=(3.6, 2.2, 3.6)),
    "calendar_june": dict(size=(9.4, 0.7, 11.0)),
    "calendar_sept": dict(size=(9.4, 0.7, 11.0)),
    "green_slab": dict(size=(11.0, 6.0, 8.6)),
    "rope": dict(size=(6.0, 0.3, 0.3)),
    # true stories (render/true_kit.py)
    "bed_low": dict(size=(7.0, 9.0, 7.0)),
    "bed_lid": dict(size=(6.8, 8.6, 3.4)),
    "bed_eyes": dict(size=(5.4, 2.6, 3.0)),
    "bed_eyes_shock": dict(size=(5.4, 2.6, 3.2)),
    "bed_eyes_sleep": dict(size=(5.4, 2.6, 2.4)),
    "leg_red": dict(size=(1.1, 2.4, 1.7)),
    "leg_farm": dict(size=(1.1, 2.4, 1.7)),
    "leg_purple": dict(size=(1.1, 2.4, 1.7)),
    "leg_orange": dict(size=(1.1, 2.4, 1.7)),
    "zzz": dict(size=(3.6, 0.3, 4.4)),
    "night_table": dict(size=(2.6, 2.2, 2.7)),
    "alarm_clock": dict(size=(2.8, 1.2, 3.7)),
    "straw_hat": dict(size=(2.9, 2.9, 0.9)),
    "potato": dict(size=(1.4, 1.1, 1.0)),
    "potato_sack": dict(size=(2.6, 2.2, 3.0)),
    "money_bag": dict(size=(2.1, 1.9, 2.8)),
    "race_start": dict(size=(18.6, 2.0, 12.8)),
    "race_finish": dict(size=(18.6, 2.0, 12.8)),
    "tape": dict(size=(15.6, 0.1, 0.5)),
    "true_board": dict(size=(13.4, 0.8, 11.6)),
    # the true story of Leicester (render/leicester_kit.py)
    "giant_leg": dict(size=(5.6, 2.6, 17.0)),
    "team_shoe": dict(size=(7.6, 3.2, 3.4)),
    "league_low": dict(size=(9.6, 1.1, 12.0)),
    "league_top": dict(size=(9.6, 1.1, 12.0)),
    "odds_board": dict(size=(15.8, 1.2, 11.2)),
    "reveal_board": dict(size=(14.0, 1.2, 13.2)),
    "big_pizza": dict(size=(6.6, 6.6, 0.6)),
    "xmas_tree": dict(size=(6.4, 6.4, 9.8)),
    "snowfall": dict(size=(1.0, 1.0, 0.1)),
    "trophy": dict(size=(4.8, 3.2, 4.3)),
    "gold_medal": dict(size=(4.4, 0.6, 8.0)),
    "tv_00": dict(size=(9.0, 2.0, 7.1)),
    "tv_20": dict(size=(9.0, 2.0, 7.1)),
    "tv_21": dict(size=(9.0, 2.0, 7.1)),
    "tv_22": dict(size=(9.0, 2.0, 7.1)),
    "tv_end": dict(size=(9.0, 2.0, 7.1)),
    "team_house": dict(size=(21.4, 14.0, 7.4)),
    "team_house_roof": dict(size=(23.0, 15.0, 7.0)),
    # true story of Eric Moussambani (render/true_kit2.py)
    "oly_water": dict(size=(48.0, 100.0, 0.1)),
    "oly_roof": dict(size=(1.0, 1.0, 0.1)),
    "hotel_water": dict(size=(12.0, 12.0, 0.1)),
    "sydney_sign": dict(size=(45.0, 1.2, 8.2)),
    "africa_map": dict(size=(13.0, 1.2, 14.6)),
    "map_pin": dict(size=(1.1, 1.2, 1.6)),
    "swim_trunks": dict(size=(2.3, 0.8, 1.6)),
    "swim_goggles": dict(size=(3.2, 0.6, 0.9)),
    "run_shoes": dict(size=(2.7, 2.4, 1.5)),
    "time_board": dict(size=(13.2, 1.1, 12.6)),
    "then_now": dict(size=(13.2, 1.1, 13.3)),
    "eric_board": dict(size=(13.4, 1.1, 13.5)),
    # the true story of Luke Littler (render/littler_kit.py)
    "dart_wall": dict(size=(12.0, 1.4, 15.0)),
    "dart": dict(size=(0.6, 1.9, 0.6)),
    "dart_held": dict(size=(0.6, 2.2, 0.6), hand=True, grip=(0.0, 0.66, -2.9)),
    "toy_board": dict(size=(3.1, 0.7, 3.4)),
    "toy_stand": dict(size=(3.5, 2.2, 5.2)),
    "home_board": dict(size=(5.6, 3.0, 7.6)),
    "score_00": dict(size=(10.0, 1.4, 11.3)),
    "school_banner": dict(size=(12.9, 0.5, 10.5)),
    "score_42": dict(size=(10.0, 1.4, 11.3)),
    "score_47": dict(size=(10.0, 1.4, 11.3)),
    "score_10": dict(size=(10.0, 1.4, 11.3)),
    "score_20": dict(size=(10.0, 1.4, 11.3)),
    "score_30": dict(size=(10.0, 1.4, 11.3)),
    "score_40": dict(size=(10.0, 1.4, 11.3)),
    "score_73": dict(size=(10.0, 1.4, 11.3)),
    "dart_arch": dict(size=(15.6, 5.0, 15.4)),
    "flames": dict(size=(1.7, 1.7, 6.4)),
    "fans_180": dict(size=(13.0, 4.6, 7.9)),
    "pound_shop": dict(size=(17.8, 9.0, 11.5)),
    "kebab_shop": dict(size=(17.8, 9.0, 11.5)),
    "kebab": dict(size=(1.2, 1.2, 1.9), hand=True),
    "kebab_big": dict(size=(2.9, 2.9, 4.3)),
    "luke_board": dict(size=(14.0, 1.2, 13.2)),
    "home_suitcase": dict(size=(2.6, 1.2, 5.0)),
    "home_ticket": dict(size=(9.0, 0.4, 4.4)),
    # the true tennis story "The Flight Home" (render/flight_kit.py)
    "exam_desk": dict(size=(3.4, 4.1, 3.4)),
    "court_bench": dict(size=(5.0, 2.0, 3.4)),
    "suitcase": dict(size=(3.0, 1.3, 6.4)),
    "flight_ticket": dict(size=(7.4, 0.4, 3.6)),
    "big_plane": dict(size=(24.0, 16.0, 7.0)),
    "entry_gate": dict(size=(14.0, 1.8, 12.4)),
    "gate_door": dict(size=(4.9, 0.6, 8.7)),
    "tick": dict(size=(2.4, 0.4, 2.0)),
    "earphones": dict(size=(2.6, 1.1, 2.3)),
    "ear_case": dict(size=(2.4, 1.4, 2.6)),
    "kit_bag": dict(size=(5.5, 2.0, 2.1)),
    "towel": dict(size=(2.2, 1.3, 0.4)),
    "rule_screen": dict(size=(11.0, 1.2, 13.0)),
    "score_53": dict(size=(11.0, 1.2, 13.0)),
    "score_63": dict(size=(11.0, 1.2, 13.0)),
    "sets_screen": dict(size=(11.0, 1.2, 13.0)),
    # the true football story "The Napkin" (render/napkin_kit.py)
    "napkin_blank": dict(size=(6.0, 0.3, 6.0)),
    "napkin_deal": dict(size=(6.0, 0.3, 6.0)),
    "napkin_signed": dict(size=(6.0, 0.3, 6.0)),
    "napkin_frame": dict(size=(8.4, 2.1, 11.1)),
    "big_pen": dict(size=(0.7, 0.7, 5.0)),
    "med_bottle": dict(size=(3.0, 3.0, 4.9)),
    "height_chart": dict(size=(4.9, 0.6, 8.2)),
    "stop_watch": dict(size=(4.4, 1.0, 5.3)),
    "cafe_table": dict(size=(5.4, 5.4, 3.4)),
    "gold_ball": dict(size=(2.6, 2.6, 3.8)),
    "world_cup": dict(size=(4.2, 2.2, 4.8)),
    "rule_small": dict(size=(11.0, 1.2, 13.0)),
    "score_3_3": dict(size=(11.0, 1.2, 13.0)),
    "score_1_0": dict(size=(11.0, 1.2, 13.0)),
    "score_3_2": dict(size=(11.0, 1.2, 13.0)),
    "calendar_oct": dict(size=(9.4, 0.6, 11.0)),
    "calendar_nov": dict(size=(9.4, 0.6, 11.0)),
    "calendar_dec": dict(size=(9.4, 0.6, 11.0)),
    "gavel": dict(size=(5.3, 1.6, 2.2)),
}
HAND = {k for k, v in PROPS.items() if v.get("hand")}

# Furniture tops per set: name -> (x0, y0, x1, y1, z). A prop "on" one gets z = top and x/y clamped inside.
SURFACES = {
    "dining_room": {"dining_table": (-10.0, -8.4, 10.0, -3.6, 3.05)},
    "bedroom": {"desk": (8.7, -0.5, 11.6, 5.3, 3.15), "bed": (-11.4, -8.0, -5.4, 2.0, 2.5)},
    "cafeteria": {"caf_table_l": (-26.0, 3.8, -17.0, 6.2, 3.1), "caf_table_r": (17.0, 3.8, 26.0, 6.2, 3.1)},
    "map_room": {"desk": (-4.0, -4.4, 4.0, -1.6, 3.1)},
}


# Seats per set: name -> (x, y, yaw, h). yaw = the way the sitter faces (0 = toward the camera side +y).
SEATS = {
    "swim_pool": {"chair": (18.0, -11.9, 0.0, 5.9)},
    "swim_moon": {"chair": (18.0, -11.9, 0.0, 5.9)},
    "swim_hut": {"chair": (7.0, -2.2, 0.0, 1.05)},
    "dining_room": {"chair%d" % (i + 1): (x, -10.0, 0.0, 1.55) for i, x in enumerate((-8, -4, 0, 4, 8))},
    "park": {"bench%d" % (i + 1): (x, -4.6, 0.0, 1.45) for i, x in enumerate((-22.0, -6.0, 10.0, 34.0))},
    "school_front": {"bench": (30.0, 3.9, 0.0, 1.6)},
    "bedroom": {"bed": (-5.9, -3.0, -90.0, 2.5)},
    "map_room": {"chair": (0.0, -6.4, 0.0, 1.6)},
    "tennis_home": {"bath": (0.0, -0.9, 0.0, 0.9)},
    "tennis_court": {"chair": (9.2, -13.5, 0.0, 5.9), "bench1": (-10.2, -10.5, 0.0, 1.58), "bench2": (-7.2, -10.5, 0.0, 1.58)},
    "tennis_white": {"chair": (9.2, -13.5, 0.0, 5.9), "bench1": (-10.2, -10.5, 0.0, 1.58), "bench2": (-7.2, -10.5, 0.0, 1.58)},
    "tennis_empty": {"chair": (9.2, -13.5, 0.0, 5.9), "bench1": (-10.2, -10.5, 0.0, 1.58), "bench2": (-7.2, -10.5, 0.0, 1.58)},
    "tennis_moon": {"chair": (9.2, -13.5, 0.0, 5.9), "bench1": (-10.2, -10.5, 0.0, 1.58), "bench2": (-7.2, -10.5, 0.0, 1.58)},
    "tennis_first": {"chair": (9.2, -13.5, 0.0, 5.9), "bench1": (-10.2, -10.5, 0.0, 1.58), "bench2": (-7.2, -10.5, 0.0, 1.58)},
    "big_court": {"chair": (0.0, -11.9, 0.0, 5.9)},
    "exam_hall": {"desk": (0.0, -1.2, 0.0, 1.54), "desk_l": (5.25, -1.2, 0.0, 1.54), "desk_r": (-5.25, -1.2, 0.0, 1.54),
                  "back_l": (5.25, -8.1, 0.0, 1.54), "back_m": (0.0, -8.1, 0.0, 1.54), "back_r": (-5.25, -8.1, 0.0, 1.54)},
    "cafe": {"chair": (0.0, -2.2, 0.0, 1.62)},
    "change_room": {"bench": (0.0, -4.7, 0.0, 1.58)},
    "lei_lounge": {"sofa%d" % (i + 1): (x, -4.9, 0.0, 1.56) for i, x in enumerate((4.0, 0.0, -4.0))}
    | {"back%d" % (i + 1): (x, -7.0, 0.0, 4.8) for i, x in enumerate((2.0, -2.0))},
    "foot_pitch": {"bench%d" % (i + 1): (x, -23.7, 0.0, 1.47) for i, x in enumerate((15.0, 18.0, 21.0))},
}
SWING_SEATS = ((-2.2, 0.0), (2.2, 0.0))       # seat offsets inside a swing_set prop; seat top 1.66


def seat(set_name, name, props=()):
    """-> dict(x, y, yaw, h) for a named seat in the set, or "swing1"/"swing2" on a swing_set prop in the beat."""
    import math
    if name.startswith("swing"):
        k = int(name[5:] or 1) - 1
        for p in props:
            if p.get("prop") == "swing_set":
                ox, oy = SWING_SEATS[k]
                c, s = math.cos(math.radians(p.get("yaw", 0))), math.sin(math.radians(p.get("yaw", 0)))
                x, y = p["pos"][0] + ox * c - oy * s, p["pos"][1] + ox * s + oy * c
                return dict(x=x, y=y, yaw=p.get("yaw", 0), h=1.66)
        raise ValueError("sit on %r: the beat has no swing_set prop" % name)
    x, y, yaw, h = SEATS[set_name][name]
    return dict(x=x, y=y, yaw=yaw, h=h)


def grip(name):
    """-> (loc, rot_deg) of a held item in the right arm's space (arm local -z runs shoulder -> fist, arm local +y
    = world up when the arm points forward)."""
    info = PROPS.get(name, {})
    sx, sy, sz = info.get("size", (0.5, 0.5, 0.5))
    loc = info.get("grip", (0.0, -sz * 0.5 + 0.25, -1.6 - max(0.0, sy / 2 - 0.35)))
    return loc, info.get("hold_rot", (-90.0, 0.0, 0.0))


def size(name):
    return PROPS[name]["size"]


def place_on(set_name, on, x=None, y=None):
    """-> (x, y, z) on top of furniture `on` in `set_name` (x/y default to its middle, clamped inside)."""
    x0, y0, x1, y1, z = SURFACES[set_name][on]
    x = (x0 + x1) / 2 if x is None else min(max(x, x0 + 0.5), x1 - 0.5)
    y = (y0 + y1) / 2 if y is None else min(max(y, y0 + 0.5), y1 - 0.5)
    return x, y, z


# ------------------------------------------------------------------ the parts of each story: bounce/parts/<story>.json
# NEVER add a new story's things to the lists above: two stories made at the same time would change the same lines and
# block each other's merge. Each story has its own file (what goes in it: bounce/parts/README.md).
WORDS = {}              # word of the script -> what may show it, added to core/picture_words.json by tools/picture_check.py
SAME_NAME = []          # (thing, file): the name was taken already, so this one is not used. `check` reports it


def _load_parts():
    import glob
    import json
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    for path in sorted(glob.glob(os.path.join(here, "..", "parts", "*.json"))):
        with open(path, encoding="utf8") as f:
            d = json.load(f)
        for name, info in d.get("props", {}).items():
            if name in PROPS:
                SAME_NAME.append((name, os.path.basename(path)))
                continue
            PROPS[name] = {k: tuple(v) if isinstance(v, list) else v for k, v in info.items()}
            if info.get("hand"):
                HAND.add(name)
        for mine, all_ in ((d.get("seats", {}), SEATS), (d.get("surfaces", {}), SURFACES)):
            for set_name, spots in mine.items():
                for spot, v in spots.items():
                    all_.setdefault(set_name, {}).setdefault(spot, tuple(v))
        for word, need in d.get("words", {}).items():
            WORDS.setdefault(word.lower(), []).extend(need)


_load_parts()
