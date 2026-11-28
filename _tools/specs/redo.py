# Precise image specs for the exercises Karim marked "فيها مشكلة" (list sent 2026-11-28).
# Each spec answers his note. 'single': True = generate one image per pose (complex poses), else stacked panels.
import re, os
_HTML = open(os.path.join(os.path.dirname(__file__), '..', '..', 'index.html'), encoding='utf-8').read()
def _name(i):
    m = re.search(r"""\[\s*['"]%s['"]\s*,\s*['"][a-z]+['"]\s*,\s*['"][a-z_]+['"]\s*,\s*['"][^'"]*['"]\s*,\s*['"]([^'"]*)['"]""" % i, _HTML)
    return m.group(1) if m else i

MAT = 'a thin dark grey mat'
SIDE = 'pure side profile view, camera at hip height'
PRESS = ('elevated front three-quarter view from the foot end of the bench, about 30 degrees to his side and above, '
         'so the WHOLE bar with plates on both ends (or BOTH dumbbells), the bench and its angle are fully visible')
TOWERS = 'a cable crossover machine with two tall towers'
S = {}
def X(i, view, equip, frames, check, avoid, glow, **kw):
    S[i] = dict(name=_name(i), view=view, equip=equip, frames=frames, check=check, avoid=avoid, glow=glow, **kw)

# ---------- in Karim's routines ----------
X('s_child', SIDE, MAT,
  ['on hands and knees in a tabletop position: hands under the shoulders, knees under the hips, back flat',
   'hips sinking back halfway toward the heels, arms staying straight and reaching forward on the mat, head between the arms',
   "full child's pose: buttocks resting on the heels, chest lowered onto the thighs, forehead on the mat, arms stretched straight forward on the mat, palms down"],
  ['three phases: tabletop, sitting back, full rest', 'arms stay long and forward', 'forehead on the mat at the end'],
  ['arms by the sides', 'buttocks lifted high in the last frame'], 'lower back and lats')
X('dead_bug', 'camera directly above him looking straight down at the whole body (top-down view), his head at the top of the image', MAT,
  ['lying on his back, both arms pointing straight up at the ceiling, hips and knees bent 90 degrees with the shins parallel to the floor (tabletop legs)',
   'his RIGHT arm lowered straight back overhead to just above the floor while his LEFT leg straightens out long to just above the floor; his left arm still points up and his right leg stays bent in tabletop',
   'back to the start position: both arms up, both legs in tabletop',
   'his LEFT arm lowered straight back overhead to just above the floor while his RIGHT leg straightens out long to just above the floor; his right arm still points up and his left leg stays bent in tabletop'],
  ['opposite arm and leg move together', 'the other arm and leg stay still', 'frames 2 and 4 are mirror sides'],
  ['same-side arm and leg moving together', 'both legs moving', 'frames 2 and 4 identical'], 'deep abdominals', single=True)
X('seated_leg_press', SIDE,
  'a seated leg press machine: reclined padded seat and back rest, a large vertical foot plate in front of him on rails, a weight stack',
  ['seated with his back on the reclined pad, feet shoulder-width flat on the foot plate, knees bent about 90 degrees close to his chest, hands on the side handles',
   'pushing the foot plate away: knees halfway extended, back and hips still on the pad',
   'legs pushed out almost straight with a soft bend, knees NOT locked, foot plate at its farthest point, hips still on the seat'],
  ['three phases of the press', 'hips stay on the seat', 'knees never lock'], ['locked straight knees', 'hips lifting off the seat'], 'quads and glutes')
X('lat_pd', 'front three-quarter view facing the man from slightly to his side, so his face, chest, the bar and the cable are visible',
  'a lat pulldown machine: high pulley with a long wide bar on a cable, a seat and a padded knee bar holding his thighs',
  ['seated FACING the machine, thighs under the knee pad, arms fully straight overhead holding the wide bar with an overhand grip wider than the shoulders, torso upright',
   'pulling the bar down in front of his face: elbows bending and driving down and out, chest up',
   'bar pulled down in front to the top of his chest, elbows down by his sides and slightly back, chest lifted, torso leaning back only slightly'],
  ['facing the machine', 'bar comes down IN FRONT of the face to the upper chest', 'wide overhand grip'],
  ['bar behind the neck', 'his back to the machine', 'leaning far back'], 'lats')
X('bench', PRESS, 'a flat bench press bench with a barbell rack (uprights with J-hooks) and an Olympic barbell with plates on BOTH ends',
  ['lying on the flat bench, feet planted on the floor, holding the barbell straight above his shoulders with arms extended, grip slightly wider than the shoulders',
   'lowering the bar under control: elbows bent halfway, elbows about 45 degrees from the body',
   'bar touching the middle of his chest, elbows below the bench line at about 45 degrees from the body'],
  ['the whole barbell with both plates visible', 'bar moves between straight arms and mid-chest', 'feet planted'],
  ['the bar hidden behind a plate', 'elbows flared out to 90 degrees', 'feet on the bench'], 'chest')
X('incline_db', PRESS, 'an adjustable bench set at a 30-45 degree incline and two dumbbells',
  ['lying on the incline bench, feet planted, a dumbbell in each hand at the sides of his upper chest, elbows below the bench line',
   'pressing the dumbbells up: arms halfway extended',
   'arms extended above his upper chest, the two dumbbells close together over the collarbones, elbows soft'],
  ['both dumbbells fully visible', 'incline angle clearly visible', 'press path over the upper chest'], ['flat bench', 'one dumbbell hidden'], 'upper chest')
X('cable_fly', 'front three-quarter view facing the man, slightly to his side, showing both cable towers and both cables',
  TOWERS + ' with the pulleys set HIGH, a D-handle on each cable',
  ['standing in the middle one step forward in a split stance, torso leaning slightly forward, arms wide open and high out to the sides holding the handles, soft bend in the elbows, chest stretched',
   'arms sweeping down and forward in an arc, hands halfway to the middle at shoulder height',
   'hands brought together in front of his waist, arms still slightly bent, chest squeezed'],
  ['pulleys high', 'arc with a fixed slight elbow bend', 'hands meet in front of the waist'],
  ['pressing motion', 'pulleys low', 'one cable missing'], 'chest')

# ---------- chest-press family (same camera) ----------
X('decline_bb', PRESS, 'a decline bench (head lower than hips) with padded leg hooks, a barbell rack and an Olympic barbell with plates on BOTH ends',
  ['lying on the decline bench with his legs hooked under the pads, holding the barbell straight above his lower chest, arms extended',
   'lowering the bar under control: elbows bent halfway',
   'bar touching his LOWER chest, elbows about 45 degrees from the body'],
  ['decline angle clearly visible (head lower than hips)', 'whole barbell with both plates visible', 'bar path to the lower chest'],
  ['flat bench', 'bar hidden behind a plate'], 'lower chest')
X('db_bench', PRESS, 'a FLAT bench and two dumbbells',
  ['lying on the flat bench, feet planted, a dumbbell in each hand at the sides of his chest, elbows below the bench line',
   'pressing the dumbbells up: arms halfway extended',
   'arms extended over the chest, the two dumbbells almost touching, elbows soft'],
  ['both dumbbells fully visible', 'flat bench', 'press path over mid-chest'], ['incline bench', 'one dumbbell hidden'], 'chest')
X('incline_bb', PRESS, 'an incline bench (30-45 degrees) with a barbell rack and an Olympic barbell with plates on BOTH ends',
  ['lying on the incline bench, feet planted, holding the barbell above his upper chest with arms extended',
   'lowering the bar under control: elbows bent halfway',
   'bar touching his UPPER chest just below the collarbones, back flat on the bench'],
  ['incline angle clearly visible', 'whole barbell with both plates visible', 'bar path to the upper chest'],
  ['flat bench', 'bar hidden behind a plate'], 'upper chest')

# ---------- the rest ----------
X('s_lat', 'elevated three-quarter view from in front of his head and to one side', MAT,
  ['on hands and knees in a tabletop position',
   'hands walked far forward and hips sitting back toward the heels, arms straight, chest sinking toward the mat',
   'hips still sitting back on the heels while BOTH hands are walked over to the left side of the mat, so the body curves into a C and the right side of the torso is long and stretched'],
  ['hips stay back over the heels', 'arms straight', 'side curve clearly visible in the last frame'], ['hips lifted', 'bent arms'], 'right lat and side of the torso')
X('bicycle', 'elevated three-quarter view from beyond his feet and to one side', MAT,
  ['lying on his back in shorts, hands lightly behind his head, shoulders slightly lifted off the mat, both knees bent 90 degrees in the air (tabletop)',
   'his RIGHT elbow twisting toward his LEFT knee, which is pulled in toward the chest, while his RIGHT leg extends long and straight just above the floor',
   'back to the middle: both knees bent in tabletop, shoulders still lifted',
   'his LEFT elbow twisting toward his RIGHT knee, which is pulled in toward the chest, while his LEFT leg extends long and straight just above the floor'],
  ['opposite elbow to opposite knee', 'one leg long while the other knee comes in', 'shorts in every frame'],
  ['no shorts', 'both legs bent in frames 2 and 4', 'feet resting on the floor'], 'abdominals and obliques')
X('bw_squat', 'front three-quarter view, camera at waist height', 'no equipment',
  ['standing tall, feet shoulder-width, toes slightly out, arms straight forward at shoulder height',
   'sitting halfway down: hips back, knees bending over the toes, chest up, arms forward',
   'thighs parallel to the floor, heels down, chest up, arms forward for balance'],
  ['heels stay down', 'knees track over the toes', 'chest up'], ['knees caving in', 'heels lifted', 'rounded back'], 'quads and glutes')
X('inv_row', SIDE, 'a Smith machine with the bar fixed at waist height',
  ['hanging under the bar holding it with straight arms, overhand grip, body in one straight line from heels to head, heels on the floor',
   'pulling halfway: elbows bending, body still straight',
   'chest pulled up to touch the bar, elbows back, body straight like a plank'],
  ['body stays straight', 'heels on the floor', 'chest to the bar'], ['hips sagging', 'knees bent'], 'upper back')
X('rope_oh', 'pure side profile view', 'a cable column with the pulley set LOW behind him and a rope attachment',
  ['standing in a split stance FACING AWAY from the cable machine, leaning slightly forward, holding the rope behind his head with both hands, elbows bent and pointing forward next to his ears',
   'extending the arms: forearms halfway, elbows staying high and still',
   'arms fully straight forward and up in line with the torso, rope ends apart, elbows still high'],
  ['facing away from the machine', 'elbows stay high next to the head', 'only the forearms move'],
  ['facing the machine', 'elbows dropping', 'pushdown in front of the body'], 'triceps')
X('m_open_book', 'elevated view from in front of his chest and above', MAT,
  ['lying on his right side, head on the mat, hips and knees bent 90 degrees and stacked, both arms straight in front of the chest at shoulder height, palms together',
   'the left arm lifting in an arc straight up toward the ceiling, eyes following the hand, knees still stacked together',
   'the left arm opened all the way to the floor on the other side behind him, chest rotated open to the ceiling, knees still together on the mat'],
  ['knees stay together', 'arm stays straight through the arc', 'eyes follow the hand'], ['knees separating', 'bent arm'], 'mid back and chest')
X('s_calf', SIDE, 'a plain dark grey wall in front of him',
  ['standing facing the wall, both hands on the wall at shoulder height, one foot forward with a bent knee and the other leg stepped far back, straight',
   'leaning the hips forward toward the wall, back leg perfectly straight with the back heel pressed down flat on the floor'],
  ['back heel down', 'back knee straight'], ['back heel lifted'], 'back calf', )
X('s_sa_rhomboid', 'elevated three-quarter view from behind him and slightly to his right, the pole on the left of the image', 'a vertical metal pole fixed from floor to ceiling in front of him',
  ['standing facing the pole, his LEFT hand gripping it at chest height with a straight arm, his right arm relaxed by his side',
   'sitting the hips back into a half squat while keeping the left arm straight, the left shoulder blade starting to slide forward',
   'hips back and the chest rotated away to the RIGHT, left arm straight and long, the LEFT shoulder blade pulled wide around the rib cage'],
  ['only the LEFT hand on the pole', 'hips back', 'chest rotates away from the holding arm', 'the glow is on the LEFT side of the upper back, between the left shoulder blade and the spine'],
  ['two hands on the pole', 'bent holding arm', 'glow on the right side'], 'LEFT rhomboid (between the left shoulder blade and the spine)')
X('m_windmill', 'front view, camera at chest height', 'no equipment',
  ['standing with feet wide, arms straight out to the sides in a T',
   'hinged forward and rotated so the RIGHT hand touches the LEFT foot, left arm pointing straight up to the ceiling, both arms in one straight line',
   'standing back up in the wide stance with arms in a T',
   'hinged forward and rotated so the LEFT hand touches the RIGHT foot, right arm pointing straight up to the ceiling'],
  ['arms stay in one straight line', 'opposite hand to opposite foot', 'frames 2 and 4 are mirror sides'], ['bent arms', 'same-side hand to foot'], 'obliques and hamstrings')
X('cal_archer_pushup', 'front view from slightly above, camera in front of his head on the floor so both hands and arms are clearly visible', MAT,
  ['top of a push-up with the hands placed VERY wide (about twice shoulder width), arms straight, body in one straight line',
   'lowered toward his RIGHT hand: right elbow bent and chest near the right hand, LEFT arm fully straight out to the side',
   'pushed back up to the wide top position with both arms straight',
   'lowered toward his LEFT hand: left elbow bent and chest near the left hand, RIGHT arm fully straight out to the side'],
  ['very wide hands', 'one arm bends while the other stays fully straight', 'body straight'],
  ['both elbows bending equally (normal push-up)', 'narrow hands', 'hips sagging'], 'chest and triceps')
X('low_cable_fly', 'front three-quarter view facing the man, slightly to his side, showing both cable towers and both cables', TOWERS + ' with the pulleys set LOW near the floor, a D-handle on each cable',
  ['standing in the middle, arms down and out to the sides holding the handles low, soft bend in the elbows',
   'arms sweeping up and forward in an arc, hands at waist-to-chest height, palms up',
   'hands brought together in front of the chest at shoulder height, arms slightly bent, upper chest squeezed'],
  ['pulleys low', 'arc upward with a fixed slight elbow bend', 'hands meet at shoulder height'], ['pulleys high', 'pressing motion'], 'upper chest')
X('bb_row', 'pure side profile view with the man CENTERED in the image, the whole barbell and both plates visible', 'an Olympic barbell with plates',
  ['hinged forward about 45 degrees with a flat back, knees soft, holding the barbell with straight arms just below the knees',
   'pulling halfway: elbows bending and going back, bar at mid-thigh',
   'bar pulled to the lower chest / belly, elbows behind the body, back still flat at 45 degrees'],
  ['man centered in the frame', 'flat back at about 45 degrees', 'bar to the belly'], ['standing upright', 'rounded back', 'figure at the edge of the image'], 'upper back and lats')
X('cable_y_raise', 'front view facing the man, standing centered between the two towers, both cables visible', TOWERS + ' with BOTH pulleys at the very bottom',
  ['standing between the towers, slight forward hinge, arms crossed low in front of the thighs: his RIGHT hand holds the cable from the LEFT tower and his LEFT hand holds the cable from the RIGHT tower, so the cables form an X',
   'raising both straight arms up and out: hands at chest height, cables still crossing',
   'both straight arms raised up and out into a big Y shape, hands at head height and wider than the shoulders, thumbs up'],
  ['cables crossed in an X at the start', 'arms stay straight', 'ends in a Y at head height'],
  ['pulleys high', 'front raise with arms together', 'bent elbows'], 'lower traps and rear shoulders')
X('m_prone_irer', 'camera directly above him looking straight down (top-down view), his head at the top of the image', MAT,
  ['lying face down, both upper arms out to the sides at shoulder level, elbows bent 90 degrees, both forearms resting on the mat pointing forward toward the top of the image (goal-post / W arms)',
   'the RIGHT forearm stays pointing forward on the mat, while the LEFT forearm has rotated down and back so it now points toward his feet, left hand beside the left hip, palm up; the left elbow stays at shoulder level',
   'switched: the LEFT forearm points forward on the mat again, while the RIGHT forearm has rotated down and back toward his feet, right hand beside the right hip, palm up'],
  ['upper arms stay out at shoulder level', 'one forearm forward and the other pointing back to the hip', 'frames 2 and 3 are mirror sides'],
  ['arms straight overhead', 'lying on the back', 'both forearms in the same direction in frames 2 and 3'], 'shoulders (rotator cuff)', single=True)
X('m_hip_hinge', SIDE, 'a long thin wooden dowel',
  ['standing tall holding the dowel vertically along his back: right hand behind the neck holding the top, left hand behind the lower back holding the bottom; the dowel touches the back of the head, the upper back and the tailbone',
   'pushing the hips back and hinging forward about 45 degrees with soft knees, the dowel still touching head, upper back and tailbone',
   'hinged forward until the torso is almost parallel to the floor, hips far back, shins vertical, dowel still touching all three points'],
  ['dowel touches head, upper back and tailbone in every frame', 'movement comes from the hips', 'back stays flat'],
  ['rounded back', 'squatting down', 'dowel held in front of the body'], 'hamstrings and glutes')
X('m_stick_prone_tilt', 'elevated three-quarter view from in front of his head and to one side', MAT + ' and a long wooden dowel',
  ['lying face down holding the dowel with a wide overhand grip, arms reaching overhead in a Y and hovering just off the floor, forehead slightly lifted',
   'his RIGHT elbow pulled down and back toward his ribs so the right hand is beside the head at shoulder level, while the LEFT arm stays straight reaching forward, so the dowel tilts diagonally',
   'his LEFT elbow pulled down and back toward his ribs so the left hand is beside the head at shoulder level, while the RIGHT arm stays straight reaching forward, dowel tilted the other way'],
  ['face down', 'one arm pulls while the other stays straight', 'dowel tilts diagonally', 'frames 2 and 3 mirror'],
  ['both elbows pulling together', 'lying on the back', 'dowel level in frames 2 and 3'], 'lats and mid back', single=True)
X('m_stick_prone_pd', 'side profile view slightly from above', MAT + ' and a long wooden dowel',
  ['lying face down, arms straight overhead in a Y holding the dowel wider than the shoulders, palms down, arms hovering just off the floor',
   'chest slightly lifted, both elbows pulled down and back so the dowel comes down IN FRONT of his face at chin level',
   'arms reaching back overhead to the Y position',
   'chest slightly lifted, both elbows pulled down and back so the dowel comes down BEHIND his head onto the back of the neck and the top of the shoulders'],
  ['dowel in front of the face in frame 2', 'dowel behind the head in frame 4', 'face down, arms off the floor'],
  ['lying on the back', 'dowel in the same place in frames 2 and 4'], 'lats and rear shoulders')
X('m_stick_prone_rot', 'elevated view from beyond his head looking down along the body', MAT + ' and a long wooden dowel',
  ['lying face down holding the dowel with a very wide grip, arms straight overhead in a wide Y on the floor',
   'his LEFT hand stays on the floor holding its end of the dowel while he rolls his chest open onto his left side and raises the RIGHT hand with the dowel straight up toward the ceiling until the dowel is vertical; eyes on the top hand',
   'back face down, then the mirror: RIGHT hand stays on the floor, he rolls open onto his right side and the LEFT hand lifts the dowel to vertical; eyes on the top hand'],
  ['one hand stays on the floor', 'dowel ends vertical', 'chest rotates open', 'frames 2 and 3 mirror'],
  ['both hands lifted', 'lying on the back at the start'], 'mid back (thoracic rotation)', single=True)
X('s_banana', 'camera directly above him looking straight down (top-down view), his head at the top of the image', MAT,
  ['lying on his back, body straight along the mat, arms overhead holding one wrist, legs straight together',
   'both feet walked over to the RIGHT side of the mat while the upper body stays in place, body starting to curve',
   'feet still to the right and BOTH hands walked to the right as well, so the whole body forms a banana / crescent shape curved to the right, back flat on the mat, the left side of the body long and stretched'],
  ['seen from above', 'body ends in a crescent curved to one side', 'back stays flat on the mat'],
  ['lying on the side', 'twisting the hips', 'knees bent'], 'left side of the torso and hip')
X('s_child_wide', 'elevated three-quarter view from in front of him and to one side', MAT,
  ['kneeling upright sitting on his heels, knees spread WIDER than the hips and big toes touching behind him, hands on the thighs',
   'leaning forward with arms reaching forward on the mat, hips staying on the heels, chest moving down between the wide knees',
   'chest fully sunk down BETWEEN the wide knees, forehead on the mat, arms stretched far forward, buttocks on the heels'],
  ['knees wide, big toes together', 'chest goes between the knees', 'arms long forward'], ['knees together (normal child pose)', 'hips lifted'], 'inner thighs and lower back')
X('m_band_ext_rot', 'front view facing the man', 'a resistance band anchored at elbow height to a post on his LEFT side',
  ['standing side-on to the anchor, RIGHT elbow tucked against his side bent 90 degrees, the right forearm across his belly holding the band (band coming from the post on his left)',
   'right forearm rotating outward to point straight forward, elbow still pinned to his side',
   'right forearm rotated out to the RIGHT side as far as comfortable, band stretched across the body, elbow still pinned to the side'],
  ['elbow stays glued to the side', 'only the forearm rotates outward', 'band comes from the opposite side'],
  ['elbow lifting away from the body', 'pulling the band like a row', 'band anchored on the same side'], 'right rotator cuff')
X('m_ball_shoulder', 'side three-quarter view from his right side so the wall, the ball and his shoulder blade are visible', 'a plain dark grey wall behind him and a small yellow tennis ball',
  ['standing with his back against the wall, feet a step away from it, knees soft, a tennis ball pinned between his RIGHT shoulder blade and the wall',
   'knees bent more so his body lowers and the ball rolls higher up along the inner edge of the right shoulder blade, back still against the wall',
   'pressing into the ball while the right arm moves straight across his chest toward the left shoulder'],
  ['back against the wall', 'ball between the shoulder blade and the wall', 'knees control the pressure'],
  ['ball held in the hand', 'facing the wall', 'ball on the chest'], 'right upper back')
X('s_levator', 'front three-quarter view from his right side', 'a simple chair',
  ['sitting tall on the chair, right hand holding the edge of the seat beside his right thigh, head neutral',
   'head turned 45 degrees to the LEFT and the chin dropped, nose pointing toward his left pocket, right hand still holding the seat',
   'left hand placed on the back of his head gently pulling it further down toward the left pocket, right shoulder down, stretch on the back right side of the neck'],
  ['right hand anchors the seat', 'head turned 45 degrees and down toward the left pocket', 'gentle pull by the left hand'],
  ['head tilted sideways only', 'looking up'], 'right side of the neck (levator scapulae)')
X('s_cross_fold', 'side three-quarter view from in front of him and slightly above', MAT,
  ['sitting tall on the mat with legs crossed (shins crossed in front), hands on the knees',
   'walking both hands forward on the mat, torso folding forward from the hips',
   'folded fully forward over the crossed legs, forearms resting on the mat far in front, head relaxed down, back gently rounded'],
  ['legs stay crossed', 'three phases: tall, folding, folded', 'hands walk forward on the mat'], ['legs straight', 'standing'], 'hips and lower back')
X('cable_rev_fly', 'rear three-quarter view from behind him and slightly to one side, showing his back and both cable towers', TOWERS + ' with both pulleys at SHOULDER height, a D-handle or cable end on each',
  ['standing centered between the towers, arms crossed in front at shoulder height: his RIGHT hand holds the cable from the LEFT tower and his LEFT hand holds the cable from the RIGHT tower',
   'opening the arms out and back: hands in front of the shoulders, slight elbow bend',
   'arms fully opened out to the sides in a T at shoulder height, slight elbow bend, shoulder blades squeezed together'],
  ['cables crossed at the start', 'arms open to a T at shoulder height', 'rear shoulders visible'],
  ['facing the cables pulling like a row', 'pulleys at the bottom', 'front fly motion'], 'rear shoulders and upper back')

# ---- left/right exercises: 2 panels (start + one side) with a CENTERED symmetric camera;
#      the other side is the horizontal mirror of panel 2 (valid because the camera is centered on the body axis)
TOP = 'camera directly above him looking straight down (top-down view), centered on his body, his body lying horizontally across the image with his head on the LEFT and his feet on the RIGHT'
M = {}
def Y(i, view, equip, start, side, check, avoid, glow):
    M[i] = dict(name=_name(i), view=view, equip=equip, frames=[start, side], check=check, avoid=avoid, glow=glow)
Y('dead_bug', TOP, MAT,
  'lying on his back, both arms pointing straight up at the ceiling (seen from above they are foreshortened above the shoulders), hips and knees bent 90 degrees with the shins parallel to the floor (tabletop legs)',
  'his RIGHT arm lowered straight back overhead to just above the floor beside his head, while his LEFT leg is straightened out long just above the floor; his LEFT arm still points straight up and his RIGHT leg stays bent in tabletop',
  ['opposite arm and leg extended', 'the other arm up and the other leg bent'], ['both arms down', 'both legs straight'], 'deep abdominals')
Y('m_prone_irer', TOP, MAT,
  'lying face down, both upper arms straight out to the sides at shoulder level, elbows bent 90 degrees, BOTH forearms resting on the mat pointing toward his head (goal-post / W arms)',
  'upper arms still out at shoulder level; his LEFT forearm still points toward his head, while his RIGHT forearm has rotated around to point toward his feet, the right hand resting beside the right hip, palm up',
  ['upper arms stay out at shoulder level', 'one forearm points to the head, the other to the hip'], ['arms straight overhead', 'lying on the back', 'both forearms the same'], 'shoulders (rotator cuff)')
Y('m_stick_prone_tilt', TOP, MAT + ' and a long wooden dowel',
  'lying face down holding the dowel horizontally with a wide overhand grip, arms reaching overhead in a Y, the dowel level and above his head',
  'his RIGHT elbow pulled down and back toward his ribs so the right hand is beside his head at shoulder level, while his LEFT arm stays straight reaching overhead, so the dowel is tilted diagonally',
  ['face down', 'one arm pulls, the other stays straight', 'dowel tilted diagonally'], ['both elbows pulling', 'dowel level in the second panel'], 'lats and mid back')
Y('m_stick_prone_rot', 'camera low beyond the top of his head, centered, looking down along his body toward his feet', MAT + ' and a long wooden dowel',
  'lying face down holding the dowel with a very wide grip, both arms straight overhead in a wide Y resting on the floor, dowel horizontal on the floor',
  'his LEFT hand (right side of the image) stays on the floor holding its end of the dowel, while he rolls his chest open to the left side of the image and lifts his RIGHT hand with the other end of the dowel straight up so the dowel stands vertical; his eyes look up at the top hand',
  ['one hand stays on the floor', 'dowel ends vertical', 'chest rotated open'], ['both hands lifted', 'lying on the back'], 'mid back (thoracic rotation)')
Y('bicycle', 'camera centered beyond his feet, elevated, looking along his body toward his head', MAT,
  'lying on his back in shorts, hands lightly behind his head, shoulders slightly lifted off the mat, both knees bent 90 degrees in the air (tabletop), knees together',
  'his LEFT elbow (right side of the image) twisting across toward his RIGHT knee (left side of the image), which is pulled in toward his chest, while his LEFT leg (right side of the image) extends long and straight just above the floor',
  ['opposite elbow to knee', 'one leg long, the other knee in', 'shorts'], ['no shorts', 'both legs bent in the second panel'], 'abdominals and obliques')
