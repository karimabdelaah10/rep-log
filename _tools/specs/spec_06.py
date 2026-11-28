S = {}
MAT = 'a thin dark grey mat'

S['bear_hold'] = dict(view='pure side profile view', equip=MAT,
  frames=['on all fours: hands under the shoulders, knees under the hips resting on the mat, back flat',
          'the knees lifted 2–3 cm off the mat, back flat like a table, hips level with the shoulders, eyes down'],
  check=['knees just off the floor', 'flat back'], avoid=['hips piking up'], glow='core',
  a=['انزل على إيديك وركبك: الإيد تحت الكتف والركبة تحت الحوض.',
     'ارفع ركبك 2–3 سم بس عن الأرض والضهر مفرود زي الترابيزة.',
     'اثبت 20–45 ثانية وانت بتتنفس.'],
  e=['Get on all fours: hands under shoulders, knees under hips.',
     'Lift your knees just 2–3 cm off the floor with a table-flat back.',
     'Hold 20–45 s, breathing.'], ta='الحوض ما يطلعش لفوق.', te='Don\'t let the hips rise.')

S['copenhagen'] = dict(view='front view', equip='a dark grey flat bench',
  frames=['lying on his left side beside the bench, propped on the left forearm, the top (right) leg resting on the bench from the knee down, the bottom leg on the floor',
          'hips lifted so the body forms one straight line from head to the right foot on the bench, the bottom (left) leg lifted up to touch the underside of the bench'],
  check=['elbow under the shoulder', 'straight body line'], avoid=['hips sagging'], glow='inner thighs and obliques',
  a=['نام على جنبك جنب بنش وحط الرجل اللي فوق عليه (من الركبة لتحت للأسهل).',
     'اطلع على ساعدك وارفع الحوض والرجل اللي تحت لحد ما الجسم يبقى خط مستقيم.',
     'اثبت 15–30 ثانية لكل جنب.'],
  e=['Lie on your side by a bench with the top leg on it (from the knee for an easier version).',
     'Rise onto your forearm, lifting the hips and bottom leg until your body is a straight line.',
     'Hold 15–30 s each side.'], ta='', te='')

S['hanging_oblique'] = dict(view='front three-quarter view', equip='a black pull-up bar',
  frames=['hanging from the bar with straight arms, legs straight down',
          'knees bent and raised up and to the right side toward the right elbow, hips tilted, arms still straight'],
  check=['arms straight', 'knees to the side'], avoid=['swinging'], glow='obliques',
  a=['اتعلق في البار والدراعين مفرودين.',
     'ارفع ركبك لفوق ولجنب واحد.',
     'نزّل بتحكم وبدّل الجنب. 8 لكل جنب.'],
  e=['Hang from a bar.',
     'Raise your knees up and to one side.',
     'Lower with control and switch sides. 8 each side.'], ta='من غير مرجحة.', te='No swinging.')

S['k_kegel_breath'] = dict(view='pure side profile view', equip=MAT,
  frames=['lying on his back, knees bent, feet flat, one hand on the belly, belly expanded with a deep inhale',
          'same position after a full exhale: belly drawn in, ribs down'],
  check=['relaxed shoulders'], avoid=[], glow='pelvic floor and lower belly',
  a=['نام على ضهرك والركب مثنية وإيد على بطنك.',
     'خد نفس في بطنك وسيب عضلات قاع الحوض ترتخي.',
     'وانت بتطلّع النفس ارفع قاع الحوض بهدوء ودخّل بطنك. 10 أنفاس.'],
  e=['Lie on your back, knees bent, one hand on your belly.',
     'Breathe into your belly and let the pelvic floor relax.',
     'As you exhale, gently lift the pelvic floor and draw the belly in. 10 breaths.'], ta='', te='')

S['k_kegel_bridge'] = dict(view='pure side profile view', equip=MAT,
  frames=['lying on his back, knees bent, feet flat hip-width, arms by his sides, hips on the mat',
          'hips lifted so the body forms a straight line from the knees to the shoulders, arms flat on the mat'],
  check=['straight line knees to shoulders'], avoid=['over-arching the back'], glow='pelvic floor and glutes',
  a=['نام على ضهرك والركب مثنية والرجلين على الأرض.',
     'شد قاع الحوض الأول، وبعدين ارفع الحوض واثبت 5 ثواني.',
     'نزّل وسيب قاع الحوض. 10 مرات.'],
  e=['Lie on your back, knees bent, feet flat.',
     'Engage the pelvic floor first, then lift your hips and hold 5 s.',
     'Lower and release the pelvic floor. 10 reps.'], ta='', te='')

for k, en in [('k_kegel_elevator', 'Elevator Kegels'), ('k_kegel_hold', 'Kegel Holds'), ('k_kegel_quick', 'Quick Kegels'), ('k_reverse_kegel', 'Reverse Kegel')]:
    S[k] = dict(view='pure side profile view', equip=MAT,
      frames=['lying relaxed on his back, knees bent, feet flat, arms by his sides, eyes closed',
              'same calm position, a gentle highlighted glow at the pelvic floor area, body otherwise relaxed (no abs or glute tension)'],
      check=['body relaxed'], avoid=['visible straining'], glow='pelvic floor', a=None, e=None)

S['k_kegel_standing'] = dict(view='front three-quarter view', equip='no equipment',
  frames=['standing relaxed, feet hip-width', 'same standing posture, a gentle highlighted glow at the pelvic floor area, shoulders relaxed'],
  check=['relaxed posture'], avoid=[], glow='pelvic floor', a=None, e=None)

S['low_high_chop'] = dict(view='front three-quarter view', equip='a cable machine with the pulley set low on his right',
  frames=['standing side-on to the machine, feet wide, both hands holding the handle low beside the right knee, arms straight, torso turned toward the pulley',
          'the handle pulled diagonally up and across the body to above the left shoulder with straight arms, torso rotated to the left, hips facing mostly forward'],
  check=['arms straight', 'diagonal path'], avoid=['bending the arms'], glow='obliques',
  a=['خلي الكابل تحت وامسكه بإيديك الاتنين جنب ركبتك.',
     'اسحب لفوق وبالعرض ناحية الكتف التاني والدراعين مفرودين.',
     'ارجع بتحكم. 10 لكل جنب.'],
  e=['Set the cable low and hold it with both hands beside your knee.',
     'Pull up and across your body to the opposite shoulder, arms straight.',
     'Return with control. 10 each side.'], ta='', te='')

S['plank_hip_dip'] = dict(view='front three-quarter view', equip=MAT,
  frames=['forearm plank, body straight from head to heels', 'still on the forearms, hips rotated and dipped down toward the floor on his right side, feet stacked onto their sides'],
  check=['forearms stay planted'], avoid=[], glow='obliques',
  a=['اعمل بلانك على ساعديك.',
     'لف الحوض وانزل بيه ناحية الأرض يمين.',
     'بدّل شمال. 10 لكل جنب.'],
  e=['Get into a forearm plank.',
     'Rotate and dip your hips toward the floor on the right.',
     'Switch to the left. 10 each side.'], ta='', te='')

S['plank_jack'] = dict(view='front three-quarter view', equip=MAT,
  frames=['high plank with straight arms, feet together', 'same high plank, feet jumped out wide apart'],
  check=['hips level'], avoid=['hips piking up'], glow='core',
  a=['اعمل بلانك عالي.',
     'نط برجليك وافتحهم واسع.',
     'نط ورجّعهم. 20 مرة.'],
  e=['Get into a high plank.',
     'Jump your feet out wide.',
     'Jump them back in. 20 reps.'], ta='', te='')

S['plank_updown'] = dict(view='pure side profile view', equip=MAT,
  frames=['forearm plank, body straight', 'high plank on straight arms, hands under the shoulders, body straight'],
  check=['hips steady'], avoid=['hips swaying'], glow='core and triceps',
  a=['ابدأ في بلانك على ساعديك.',
     'اطلع على إيد وبعدين التانية لبلانك عالي.',
     'انزل تاني. 10 مرات.'],
  e=['Start in a forearm plank.',
     'Push up onto one hand then the other into a high plank.',
     'Lower back down. 10 reps.'], ta='', te='')

S['prone_flutter'] = dict(view='pure side profile view', equip=MAT,
  frames=['lying face down, hands under the chin, legs straight on the mat', 'both straight legs lifted slightly off the mat, the right leg higher and the left lower (fluttering)'],
  check=['legs straight'], avoid=['bending the knees'], glow='glutes and lower back',
  a=['نام على بطنك والإيدين تحت دقنك.',
     'ارفع رجليك سنة عن الأرض.',
     'رفرف بيهم لفوق ولتحت. 20 مرة.'],
  e=['Lie face down with hands under your chin.',
     'Lift your legs slightly off the floor.',
     'Flutter them up and down. 20 reps.'], ta='', te='')

S['scissor_kicks'] = dict(view='front three-quarter view', equip=MAT,
  frames=['lying on his back, hands under the hips, both straight legs lifted about 20 cm, the right leg crossed over the left', 'same position, the left leg crossed over the right'],
  check=['lower back on the mat'], avoid=[], glow='lower abs',
  a=['نام على ضهرك وارفع رجليك سنة.',
     'عدّي رجل فوق التانية زي المقص.',
     '20 مرة.'],
  e=['Lie on your back with legs slightly lifted.',
     'Cross one leg over the other like scissors.',
     '20 reps.'], ta='', te='')

S['side_plank_dip'] = dict(view='front view', equip=MAT,
  frames=['forearm side plank on the left forearm (elbow under the shoulder, forearm flat), body straight, hips high', 'same side plank, the hips lowered toward the mat'],
  check=['forearm flat, elbow under shoulder'], avoid=['a straight-arm side plank'], glow='obliques',
  a=['اعمل بلانك جانبي على ساعدك.',
     'نزّل الحوض ناحية الأرض.',
     'ارفعه تاني. 12 لكل جنب.'],
  e=['Get into a forearm side plank.',
     'Lower your hip toward the floor.',
     'Lift it back up. 12 each side.'], ta='', te='')

S['side_plank_knee'] = dict(view='front view', equip=MAT,
  frames=['lying on his left side, knees bent 90 degrees, propped on the left forearm, hips on the mat', 'hips lifted so the body is a straight line from the knees to the head, supported on the forearm and knee'],
  check=['elbow under the shoulder'], avoid=[], glow='obliques',
  a=['نام على جنبك والركب مثنية.',
     'ارفع حوضك على ساعدك وركبتك.',
     'اثبت 20–40 ثانية لكل جنب.'],
  e=['Lie on your side with knees bent.',
     'Lift your hips onto your forearm and knee.',
     'Hold 20–40 s each side.'], ta='', te='')

S['side_plank_thread'] = dict(view='front three-quarter view', equip=MAT,
  frames=['ELBOW side plank: propped on the left elbow with the whole left forearm lying flat on the mat pointing forward (the left hand is open and flat, NOT a fist, the left arm is NOT straight), body in one straight line from head to stacked feet, right arm reaching straight up to the ceiling',
          'still on the left elbow and flat forearm with the hips high, the chest rotated toward the mat and the right arm threaded under the body toward the left'],
  check=['left forearm flat on the mat', 'hips high'], avoid=['a straight-arm side plank', 'a fist on the floor'], glow='obliques and mid back',
  a=['اعمل بلانك جانبي على ساعدك: الكوع تحت الكتف بالظبط والساعد كله على الأرض، والجسم خط مستقيم، والإيد اللي فوق لفوق ناحية السقف.',
     'لف صدرك ناحية الأرض ودخّل الإيد اللي فوق من تحت جسمك لآخرها، والحوض ثابت مرفوع.',
     'افتح تاني لفوق وبص على إيدك. 8 مرات لكل جنب.'],
  e=['Get into a forearm side plank, elbow right under the shoulder, body in a straight line, top arm reaching to the ceiling.',
     'Rotate the chest toward the floor and thread the top arm under your body as far as it goes, hips staying high.',
     'Open back up and follow the hand with your eyes. 8 reps per side.'], ta='الحوض ما ينزلش وانت بتلف؛ اللف من منتصف الضهر.', te='Don\'t let the hips drop as you rotate; the turn comes from the mid back.')

S['spiderman_plank'] = dict(view='view from above at an angle', equip=MAT,
  frames=['high plank with straight arms, body straight', 'same plank, the right knee brought out to the side and forward to touch the right elbow, hips level'],
  check=['hips level'], avoid=[], glow='obliques',
  a=['اعمل بلانك عالي.',
     'هات ركبتك من الجنب لحد كوع نفس الناحية.',
     'ارجع وبدّل. 10 لكل جنب.'],
  e=['Get into a high plank.',
     'Bring your knee out to the same-side elbow.',
     'Return and switch. 10 each side.'], ta='', te='')

S['standing_oblique'] = dict(view='front view', equip='no equipment',
  frames=['standing tall, hands behind the head, elbows wide', 'the right knee lifted out to the side and the torso crunched sideways so the right elbow meets the right knee'],
  check=['side crunch, not forward'], avoid=[], glow='right obliques',
  a=['اقف والإيدين ورا راسك.',
     'ارفع ركبتك للجنب واثني جنبك عشان الكوع يقابلها.',
     '15 لكل جنب.'],
  e=['Stand with hands behind your head.',
     'Lift your knee to the side and crunch the same-side elbow to it.',
     '15 each side.'], ta='', te='')

S['turkish_getup'] = dict(view='front three-quarter view', equip='one black kettlebell',
  frames=['lying on his back, the right arm pressing the kettlebell straight up, right knee bent, left arm and leg out at 45 degrees',
          'mid get-up: sitting up propped on the left hand, the kettlebell still locked overhead in the right hand, eyes on the bell',
          'standing tall with the kettlebell locked overhead in the straight right arm'],
  check=['arm locked overhead the whole time'], avoid=[], glow='core and right shoulder',
  a=['نام على ضهرك وادفع الكيتل بيل لفوق بدراع واحدة.',
     'اطلع خطوة بخطوة لحد ما تقف والدراع مقفول فوق.',
     'انزل بنفس الخطوات بالعكس. 3 لكل جنب.'],
  e=['Lie down pressing a kettlebell up with one arm.',
     'Rise step by step to standing, arm locked overhead.',
     'Reverse the steps down. 3 each side.'], ta='عينك على الكيتل بيل طول الوقت.', te='Keep your eyes on the bell.')

S['vacuum'] = dict(view='pure side profile view', equip='no equipment',
  frames=['standing tall, belly relaxed', 'after a full exhale, the belly pulled in and up under the ribs (a clearly hollow stomach), chest tall'],
  check=['clear hollow belly'], avoid=[], glow='deep abs',
  a=['اقف أو اقعد وطلّع النفس كله.',
     'اسحب بطنك لجوه ولفوق لآخرها.',
     'اثبت 15–20 ثانية بنفس خفيف. 5 مرات.'],
  e=['Stand or sit and exhale fully.',
     'Pull your belly in and up as far as you can.',
     'Hold 15–20 s breathing lightly. 5 reps.'], ta='', te='')

# keep existing guide text where a/e is None (kegels: the text is already precise)
for k in list(S):
    if S[k].get('a') is None:
        S[k].pop('a'); S[k].pop('e')
