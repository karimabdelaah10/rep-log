# Precise exercise specs (2026-11-08) — used for image prompts (Figma stacked panels / Gemini) and the in-app guide.
# id: dict(view, equip, frames=[pose0, pose1, (pose2)], check=[...], avoid=[...], glow, a=[3 ar], e=[3 en], ta, te)
S = {}

S['m_9090_breathing'] = dict(
  view='pure side profile view', equip='a plain dark grey wall at the right edge and a thin dark grey mat',
  frames=['lying on his back, hips and knees bent exactly 90 degrees, both heels resting on the wall, thighs vertical, shins horizontal, arms by his sides, ribcage lifted (chest expanded with a big inhale), a small gap under the lower back',
          'same 90/90 position with the heels pressing lightly into the wall, ribs pulled down, belly drawn in after a full exhale, lower back pressed flat into the mat with no gap'],
  check=['hips and knees at 90 degrees', 'heels on the wall, not the toes', 'head and shoulders relaxed on the mat'],
  avoid=['legs straight up the wall', 'hips lifted off the mat'],
  glow='abdominals and diaphragm',
  a=['نام على ضهرك وحط كعوبك على الحيطة بحيث الحوض والركبة مثنيين 90 درجة بالظبط: الفخذ عمودي والساق أفقية.',
     'اضغط بكعوبك على الحيطة ضغط خفيف لحد ما أسفل ضهرك يلزق في الأرض ومايبقاش فيه فراغ تحته.',
     'خد نفس من مناخيرك 4 ثواني وطلّعه كله من بقك في 6–8 ثواني لحد ما الضلوع تنزل لتحت. 6 أنفاس.'],
  e=['Lie on your back with your heels on a wall so hips and knees are at exactly 90°: thighs vertical, shins horizontal.',
     'Press the heels lightly into the wall until your lower back flattens to the floor with no gap.',
     'Inhale through the nose for 4 s, exhale fully through the mouth for 6–8 s until the ribs drop. 6 breaths.'],
  ta='الحوض يفضل على الأرض؛ الضغط بالكعب مش بأطراف الصوابع.', te='Hips stay on the floor; press with the heels, not the toes.')

S['m_9090_er_lift'] = dict(
  view='front view', equip='a thin dark grey mat',
  frames=['sitting on the floor in a 90/90 hip position: the right shin lies across in front of him parallel to the front of the mat with the right knee bent 90 degrees, the left shin lies to his left side pointing backward with the left knee bent 90 degrees; torso tall and vertical, fingertips lightly on the floor beside the hips, the whole right shin and foot resting on the mat',
          'same 90/90 and tall torso; the whole right shin and foot lifted clearly off the mat (about 10 cm) by rotating the hip, the right knee still touching the mat'],
  check=['both knees bent 90 degrees', 'torso stays vertical', 'front knee stays down while the shin lifts'],
  avoid=['leaning back on the hands', 'lifting the knee instead of the shin'],
  glow='right outer hip',
  a=['اقعد 90/90: الساق اليمين قدامك بالعرض والركبة مثنية 90، والساق الشمال على جنبك لورا والركبة مثنية 90، وضهرك مفرود وعمودي وأطراف صوابعك جنب الحوض.',
     'ارفع الساق والقدم اليمين كلهم سنتيمترات عن الأرض بلف الحوض لبرّه، والركبة تفضل لازقة في الأرض.',
     'اثبت ثانيتين ونزّل ببطء. 8 مرات لكل جنب.'],
  e=['Sit in 90/90: right shin across in front with the knee at 90°, left shin to your side pointing back with the knee at 90°; torso tall, fingertips by your hips.',
     'Lift the whole right shin and foot a few centimeters off the floor by rotating the hip outward; the knee stays on the floor.',
     'Hold 2 s and lower slowly. 8 reps per side.'],
  ta='ما ترجعش لورا على إيديك؛ الضهر عمودي طول الوقت.', te='Don\'t lean back on your hands; keep the torso upright.')

S['m_adductor_rock'] = dict(
  view='pure side profile view', equip='a thin dark grey mat',
  frames=['on hands and knees, hands under the shoulders, the left knee under the hip, the right leg extended straight out to the side with the right foot flat on the mat and toes forward, back flat',
          'hands and feet in place, hips rocked far back toward the left heel, the right leg still straight to the side, back still flat and long'],
  check=['side leg fully straight with the foot flat', 'back stays flat', 'hands stay where they are'],
  avoid=['rounding the lower back', 'bending the side knee'],
  glow='right inner thigh',
  a=['انزل على إيديك وركبتك الشمال (الإيد تحت الكتف والركبة تحت الحوض)، ومدّ رجلك اليمين مفرودة للجنب والقدم كلها على الأرض والصوابع لقدام.',
     'ارجع بالحوض لورا ناحية كعبك الشمال لحد ما تحس بشد في الفخذ الداخلي، والضهر مفرود والرجل الجانبية مفرودة.',
     'ارجع لقدام. 10 مرات لكل جنب.'],
  e=['On all fours (hands under shoulders, left knee under hip), extend the right leg straight out to the side with the foot flat and toes forward.',
     'Rock the hips back toward the left heel until you feel the inner thigh, back flat and side leg straight.',
     'Rock forward. 10 reps per side.'],
  ta='الضهر ما يتقوسش وانت راجع؛ وقف قبل ما الحوض يلف لتحت.', te='Don\'t let the back round as you rock back; stop before the pelvis tucks.')

S['m_ankle_alphabet'] = dict(
  view='front three-quarter view', equip='a simple dark grey stool',
  frames=['sitting tall on the stool, the right leg straight out in front with the heel just off the floor, foot relaxed, toes pointing up',
          'same position, the right foot pointed down and turned in (tracing a letter with the big toe), the movement coming only from the ankle'],
  check=['knee and thigh stay still', 'big circles with the toes'],
  avoid=['moving the whole leg'],
  glow='right ankle',
  a=['اقعد على كرسي وضهرك مفرود، ومدّ رجل قدامك والكعب مرفوع سنتيمترات عن الأرض.',
     'اكتب الحروف (A لحد Z) في الهوا بصباع رجلك الكبير، والحركة كلها من الكاحل والرجل ثابتة.',
     'بدّل الرجل.'],
  e=['Sit tall on a chair and extend one leg with the heel just off the floor.',
     'Trace the alphabet (A to Z) in the air with your big toe, moving only the ankle while the leg stays still.',
     'Switch feet.'],
  ta='الحروف كبيرة لآخر المدى، والفخذ ما يتحركش.', te='Make the letters as big as possible; the thigh stays still.')

S['m_ankle_cars'] = dict(
  view='pure side profile view', equip='a simple dark grey stool',
  frames=['sitting tall, the right foot lifted off the floor, ankle pulled up fully (toes pointing up toward the shin)',
          'same position, the ankle pointed fully down (toes pointing at the floor) at the bottom of a big slow circle'],
  check=['only the ankle moves', 'maximum circle'],
  avoid=['the knee drifting'],
  glow='right ankle',
  a=['اقعد وضهرك مفرود وارفع رجل عن الأرض، وامسك تحت الفخذ لو محتاج.',
     'ارسم بالقدم أكبر دايرة ممكنة ببطء: شدّ الصوابع لفوق، لبرّه، لتحت لآخرها، ولجوه.',
     'اعكس الاتجاه. 8 دواير في كل اتجاه لكل رجل.'],
  e=['Sit tall and lift one foot off the floor; hold under the thigh if needed.',
     'Draw the biggest possible slow circle with the foot: toes up, out, fully down, and in.',
     'Reverse. 8 circles each way per foot.'],
  ta='الحركة من الكاحل بس، والركبة ثابتة.', te='Move only the ankle; the knee stays still.')

S['m_arm_swings'] = dict(
  view='front view', equip='no equipment',
  frames=['standing tall, feet hip-width, both straight arms opened wide out to the sides at shoulder height, chest open',
          'both straight arms swung across in front of the chest at shoulder height, crossing each other (right arm over left), hands reaching past the opposite shoulder'],
  check=['arms straight at shoulder height', 'torso faces forward'],
  avoid=['twisting the torso'],
  glow='chest and upper back',
  a=['اقف وضهرك مفرود والرجلين بعرض الحوض، وافتح دراعيك مفرودين للجنب في مستوى الكتف.',
     'هات الدراعين قدام صدرك لحد ما يتقاطعوا (مرة اليمين فوق ومرة الشمال)، وبعدين افتحهم لورا لآخرهم.',
     'استمر بإيقاع مريح. 15 مرة.'],
  e=['Stand tall, feet hip-width, arms straight out to the sides at shoulder height.',
     'Swing them across in front of your chest until they cross (alternate which is on top), then swing them open as far as they go.',
     'Keep a smooth rhythm. 15 reps.'],
  ta='الجذع ثابت وباصص لقدام؛ الحركة من الكتف.', te='Torso stays facing forward; the motion comes from the shoulders.')

S['m_atg_split'] = dict(
  view='pure side profile view', equip='no equipment',
  frames=['in a long split stance, right foot forward and flat, left foot behind on the ball of the foot, both knees almost straight, torso upright',
          'sunk all the way down: the right knee travels far forward past the right toes, the back of the right thigh pressed onto the right calf, right heel still flat, the left knee just above the floor, torso upright'],
  check=['front heel flat', 'front knee far past the toes', 'hamstring touching calf'],
  avoid=['a regular lunge with the shin vertical', 'front heel lifting'],
  glow='right quads and left hip flexor',
  a=['خد خطوة طويلة، القدم الأمامية كلها على الأرض والخلفية على مشط الرجل، والجذع عمودي.',
     'انزل لقدام لحد ما الركبة الأمامية تعدّي الصوابع بكتير والفخذ يلمس السمانة، والكعب الأمامي لازق في الأرض والركبة الخلفية قريبة من الأرض.',
     'اطلع ببطء. 8 مرات لكل رجل.'],
  e=['Take a long stride: front foot flat, back foot on the ball, torso upright.',
     'Sink forward until the front knee travels well past the toes and the thigh meets the calf, front heel down, back knee near the floor.',
     'Rise slowly. 8 reps per leg.'],
  ta='ابدأ بمدى صغير وزوّد تدريجي؛ الكعب الأمامي ما يتشالش.', te='Build depth gradually; the front heel never lifts.')

S['m_backward_walk'] = dict(
  view='pure side profile view, he faces to the right of the frame', equip='plain floor',
  frames=['standing tall facing right, feet together, knees slightly bent, on the balls of the feet',
          'still facing right, the left leg reaching far BEHIND him (toward the left of the frame) and landing on the toes, the right knee slightly bent, arms swinging naturally, torso upright'],
  check=['he faces forward while stepping backward', 'lands on the toes first'],
  avoid=['looking like forward walking'],
  glow='quads and calves',
  a=['اقف في مكان فاضي أو على مشاية بطيئة، والركب مثنية سنة.',
     'امشي لورا: الرجل اللي ورا تنزل على مشط الرجل الأول وبعدين الكعب، والجذع عمودي.',
     '20–30 خطوة.'],
  e=['Stand in open space or on a slow treadmill, knees slightly bent.',
     'Walk backward: each foot lands on the ball first, then the heel, torso upright.',
     '20–30 steps.'],
  ta='بص على مكانك قبل ما تبدأ؛ الخطوات قصيرة ومتحكم فيها.', te='Check your path first; keep steps short and controlled.')

S['m_balance_sl'] = dict(
  view='front view', equip='no equipment',
  frames=['standing tall on both feet, arms by his sides',
          'standing on the left leg with a soft knee, the right foot lifted beside the left shin, hips level, arms slightly out to the sides for balance, eyes forward'],
  check=['hips level', 'standing knee soft, not locked'],
  avoid=['the hip of the standing leg sticking out'],
  glow='left ankle and hip stabilizers',
  a=['اقف على رجل واحدة والركبة مثنية سنة صغيرة، وارفع القدم التانية جنب الساق.',
     'الحوض مستوي والعين على نقطة قدامك.',
     '30 ثانية لكل رجل؛ لما يسهل غمّض عينيك.'],
  e=['Stand on one leg with a soft knee and lift the other foot beside the shin.',
     'Keep the hips level and your eyes on a point ahead.',
     '30 s per leg; close your eyes when it gets easy.'],
  ta='الحوض ما يميلش للجنب.', te='Don\'t let the hip drop or shift sideways.')

S['m_ball_foot'] = dict(
  view='close front three-quarter view of his lower body, sitting on a stool', equip='a small yellow tennis ball and a simple dark grey stool',
  frames=['sitting tall, the right foot resting on the tennis ball under the heel',
          'same position, the ball now under the arch and ball of the right foot, the foot pressing down on it'],
  check=['ball clearly under the foot'],
  avoid=['standing on the ball with full weight'],
  glow='sole of the right foot',
  a=['اقعد (أو اقف ساند) وحط كورة تنس تحت القدم.',
     'دحرجها من الكعب للصوابع ولفّ بيها دواير بضغط مريح، ووقّف على أي نقطة مشدودة.',
     'دقيقة لكل رجل.'],
  e=['Sit (or stand with support) with a tennis ball under one foot.',
     'Roll it from heel to toes and in circles with comfortable pressure, pausing on tight spots.',
     '1 min per foot.'],
  ta='الضغط مريح مش موجع.', te='Comfortable pressure, never painful.')

S['m_ball_glute'] = dict(
  view='front three-quarter view', equip='a small yellow tennis ball and a thin dark grey mat',
  frames=['sitting on the mat, hands behind him on the floor, both knees bent and feet flat, the tennis ball under the outer right buttock',
          'the right ankle crossed over the left knee (figure 4), body leaning toward the right onto the ball, hands still behind'],
  check=['ball under the side of the buttock', 'figure-4 in the end pose'],
  avoid=['ball under the lower back'],
  glow='right glute',
  a=['اقعد على كورة تنس تحت جنب المؤخرة، والإيدين ورا على الأرض.',
     'حط كاحل الرجل دي على ركبة الرجل التانية (شكل 4) ومِل ناحية الكورة ودحرج ببطء.',
     'وقّف 20–30 ثانية على أي نقطة مشدودة. دقيقة لكل جنب.'],
  e=['Sit on a tennis ball under the side of your glute, hands behind you on the floor.',
     'Cross that ankle over the other knee (figure 4), lean onto the ball and roll slowly.',
     'Pause 20–30 s on tight spots. 1 min per side.'],
  ta='ما تحطش الكورة على العضمة أو على أسفل الضهر.', te='Keep the ball off the bones and the lower back.')

S['m_ball_pec'] = dict(
  view='side three-quarter view', equip='a plain dark grey wall and a small yellow tennis ball',
  frames=['standing facing the wall, the tennis ball pinned between the wall and his right upper chest just below the collarbone near the shoulder, right arm down by his side',
          'same position leaning into the ball, the right arm raised straight up overhead along the wall'],
  check=['ball under the collarbone near the shoulder'],
  avoid=['ball on the breastbone'],
  glow='right chest',
  a=['اقف قصاد الحيطة وحط كورة تنس بين الحيطة وصدرك تحت الترقوة قريب من الكتف.',
     'ميل على الكورة ودحرج ببطء؛ على أي نقطة مشدودة طلّع دراعك لفوق ونزلها.',
     'دقيقة لكل جنب.'],
  e=['Face a wall with a tennis ball between it and your chest, below the collarbone near the shoulder.',
     'Lean in and roll slowly; on a tight spot raise and lower your arm.',
     '1 min per side.'],
  ta='الكورة على العضلة مش على عضمة القص.', te='Keep the ball on the muscle, not the breastbone.')

S['m_band_pullapart'] = dict(
  view='front three-quarter view', equip='a light-blue resistance band held in both hands',
  frames=['standing tall, straight arms in front at shoulder height holding the band shoulder-width apart, band slightly taut',
          'straight arms pulled out wide to the sides at shoulder height so the stretched band touches the chest, shoulder blades squeezed together'],
  check=['arms straight at shoulder height', 'shoulders down'],
  avoid=['shrugging', 'bending the elbows'],
  glow='rear shoulders and upper back',
  a=['اقف وامسك الأستك قدامك في مستوى الكتف والدراعين مفرودين والمسافة بين الإيدين بعرض الكتف.',
     'افتح الدراعين مفرودين للجنب لحد ما الأستك يلمس صدرك وانت ضامم لوحي الكتف.',
     'ارجع ببطء. 15 مرة.'],
  e=['Stand holding the band in front at shoulder height, arms straight, hands shoulder-width.',
     'Pull it apart to the sides with straight arms until it touches your chest, squeezing the shoulder blades.',
     'Return slowly. 15 reps.'],
  ta='ما ترفعش كتافك، والكوع مفرود طول الوقت.', te='Don\'t shrug; elbows stay straight.')

S['m_band_w'] = dict(
  view='front view', equip='a light-blue resistance band held in both hands',
  frames=['standing tall, elbows bent 90 degrees and tucked against the sides, forearms pointing straight forward, palms up, band between the hands',
          'elbows still tucked at the sides, forearms rotated out to the sides stretching the band, hands wide apart, shoulder blades squeezed, arms forming a W'],
  check=['elbows stay against the ribs', 'forearms rotate outward'],
  avoid=['elbows flaring away from the body'],
  glow='rotator cuff and mid back',
  a=['اقف وامسك الأستك والكيعان مثنية 90 درجة ولازقة في جنبك، والكفوف لفوق.',
     'لف الساعدين لبرّه وافرد الأستك وانت ضامم لوحي الكتف لحد ما الدراعين يعملوا حرف W.',
     'ارجع ببطء. 15 مرة.'],
  e=['Hold the band with elbows bent 90° and pinned to your sides, palms up.',
     'Rotate the forearms outward to stretch the band while squeezing the shoulder blades, forming a W.',
     'Return slowly. 15 reps.'],
  ta='الكوع ما يسيبش جنبك.', te='The elbows never leave your sides.')

S['m_bear_squat'] = dict(
  view='pure side profile view', equip='no equipment',
  frames=['bear position: both hands and both feet flat on the floor, knees bent 90 degrees and hovering a few centimeters above the floor, back flat like a table',
          'deep squat: hips sunk below the knees, both heels flat, chest up, hands together in front of the chest'],
  check=['back flat in the bear', 'heels flat in the squat'],
  avoid=['two people in one image'],
  glow='hips and ankles',
  a=['ابدأ في وضع الدب: الإيدين والقدمين على الأرض، والركب مثنية 90 ومرفوعة سنتيمترات عن الأرض والضهر مفرود.',
     'ارجع بإيديك ناحية رجليك وانزل في سكوات عميق: الحوض تحت الركب والكعوب على الأرض والصدر لفوق.',
     'ارجع لوضع الدب. 8 مرات.'],
  e=['Start in a bear: hands and feet on the floor, knees bent 90° and hovering, back flat.',
     'Walk your hands back and sink into a deep squat: hips below knees, heels down, chest up.',
     'Return to the bear. 8 reps.'],
  ta='الكعوب ما تتشالش في السكوات.', te='Keep the heels down in the squat.')

S['m_bench_tspine'] = dict(
  view='pure side profile view', equip='a dark grey flat bench and a light wooden dowel',
  frames=['kneeling upright in front of the bench, both elbows resting on the bench, hands holding the dowel vertically behind his head',
          'elbows still on the bench, hips sat back over the knees and the chest sunk down toward the floor between the arms, upper back arched, head between the arms'],
  check=['elbows stay on the bench', 'the arch is in the upper back'],
  avoid=['arching the lower back'],
  glow='mid back and lats',
  a=['اركع قدام البنش وحط كيعانك عليه، والإيدين ماسكين عصاية ورا راسك أو ملمومين.',
     'ارجع بالحوض لورا ونزّل صدرك لتحت بين دراعيك لحد ما تحس بفرد في منتصف الضهر.',
     'اثبت 3 ثواني واطلع. 10 مرات.'],
  e=['Kneel in front of a bench with your elbows on it, hands together or holding a stick behind your head.',
     'Sit the hips back and sink your chest down between your arms until you feel the mid back open.',
     'Hold 3 s and come up. 10 reps.'],
  ta='شد بطنك عشان الفرد يكون من فوق مش من أسفل الضهر.', te='Brace the abs so the arch comes from the upper back, not the low back.')

S['m_bretzel'] = dict(
  view='view from above at an angle', equip='a thin dark grey mat',
  frames=['lying on his left side, the right (top) knee pulled forward and resting on the floor at hip height held down by the left hand; the right hand holding the left foot behind him (left knee bent back); shoulders stacked',
          'same leg hold, the upper back and right shoulder rotated back so the right shoulder blade lies flat on the floor, chest facing the ceiling, head turned to the right'],
  check=['top knee stays on the floor', 'bottom foot held behind'],
  avoid=['the top knee lifting'],
  glow='mid back and front of the left thigh',
  a=['نام على جنبك الشمال، وهات الركبة اللي فوق لقدام على الأرض وامسكها بإيدك الشمال.',
     'بإيدك اليمين امسك قدم الرجل اللي تحت وراك (الركبة مثنية لورا).',
     'لف كتافك لورا ناحية الأرض وانت بتطلّع النفس. 30–45 ثانية لكل جنب.'],
  e=['Lie on your left side, bring the top knee forward to the floor and hold it with the left hand.',
     'With the right hand grab the bottom foot behind you (knee bent back).',
     'Rotate your shoulders back toward the floor as you exhale. 30–45 s per side.'],
  ta='الركبة اللي قدام ما تتشالش من الأرض.', te='The front knee stays pinned to the floor.')

S['m_chin_tuck'] = dict(
  view='pure side profile view, close enough that the head and neck are large and clear', equip='a simple dark grey stool',
  frames=['sitting tall on the stool with a FORWARD HEAD: the head clearly poked forward so the ear is well in front of the shoulder, chin jutting out',
          'chin drawn straight back (a double chin) so the ear is directly above the shoulder, head level, eyes forward'],
  check=['big visible difference between head forward and head back', 'eyes stay level'],
  avoid=['tilting the head down'],
  glow='front of the neck',
  a=['اقعد وضهرك مفرود وبص قدامك.',
     'رجّع دقنك لورا في خط مستقيم كأنك بتعمل دبل تشين، من غير ما توطّي راسك، لحد ما ودنك تبقى فوق كتفك.',
     'اثبت ثانيتين وسيب. 10 مرات.'],
  e=['Sit tall and look straight ahead.',
     'Glide the chin straight back as if making a double chin, without looking down, until the ear is over the shoulder.',
     'Hold 2 s and release. 10 reps.'],
  ta='الراس بتتحرك لورا مش لتحت.', te='The head moves back, not down.')

S['m_cossack'] = dict(
  view='front view', equip='no equipment',
  frames=['standing tall with a very wide stance, toes slightly out, hands clasped in front of the chest',
          'squatted down deep over the right leg (right knee fully bent, right heel flat), the left leg straight out to the side with the left heel on the floor and toes pointing up, chest up'],
  check=['bent-side heel flat', 'straight leg toes up'],
  avoid=['the straight-leg foot flat with toes forward'],
  glow='left inner thigh and right hip',
  a=['اقف ورجليك مفتوحين واسع جدًا والصوابع لبرّه شوية، والإيدين ملمومين قدام صدرك.',
     'انزل سكوات على رجل واحدة لآخرها والكعب على الأرض، والرجل التانية مفرودة والصوابع لفوق.',
     'اتنقل للجنب التاني من تحت. 6 مرات لكل جنب.'],
  e=['Stand with a very wide stance, toes slightly out, hands clasped in front of the chest.',
     'Squat down over one leg as deep as you can with the heel down, the other leg straight with toes up.',
     'Shift low to the other side. 6 reps each side.'],
  ta='الصدر لفوق والكعب ما يتشالش.', te='Chest up; keep the heel down.')

S['m_deep_neck_flexor'] = dict(
  view='close pure side profile view of his upper body and head', equip='a thin dark grey mat',
  frames=['lying on his back, knees bent, the back of the head resting on the mat, chin level',
          'chin tucked toward the throat first, then the head lifted clearly off the mat (about 5 cm gap under the back of the head), shoulders still on the mat'],
  check=['chin tucked before lifting', 'shoulders stay down'],
  avoid=['a full crunch'],
  glow='front of the neck',
  a=['نام على ضهرك والركب مثنية.',
     'دخّل دقنك ناحية رقبتك الأول، وبعدين ارفع راسك 2–5 سم بس عن الأرض والكتاف لازقة.',
     'اثبت 5–10 ثواني ونزّل. 8 مرات.'],
  e=['Lie on your back, knees bent.',
     'Tuck your chin first, then lift your head just 2–5 cm off the floor, shoulders down.',
     'Hold 5–10 s and lower. 8 reps.'],
  ta='الدقن تفضل داخلة طول الوقت.', te='Keep the chin tucked throughout.')

S['m_deep_squat'] = dict(
  view='front view', equip='no equipment',
  frames=['standing tall, feet slightly wider than shoulders, toes turned out a little, hands together',
          'the deepest squat: hips far below the knees, both heels flat, chest up, palms together in front of the chest with the elbows pressing the knees outward'],
  check=['heels flat', 'hips well below the knees'],
  avoid=['a half squat'],
  glow='hips and ankles',
  a=['اقف والرجلين أوسع من الكتف شوية والصوابع لبرّه سنة.',
     'انزل لأعمق سكوات تقدر عليه والكعوب على الأرض والصدر لفوق.',
     'افتح ركبك بكيعانك واتنفس. 30–60 ثانية.'],
  e=['Stand slightly wider than shoulders, toes out a little.',
     'Sink into the deepest squat you can with heels down and chest up.',
     'Push the knees out with your elbows and breathe. 30–60 s.'],
  ta='لو الكعب بيتشال حط تحته حاجة رفيعة.', te='If the heels lift, put something thin under them.')

S['m_er_9090'] = dict(
  view='pure side profile view', equip='a light-blue resistance band anchored at chest height to a post in front of him',
  frames=['standing, right upper arm raised out at shoulder height, elbow bent 90 degrees, forearm pointing straight forward horizontally holding the band',
          'forearm rotated up to point straight at the ceiling, the elbow still at shoulder height in exactly the same place'],
  check=['elbow height never changes', 'forearm goes from horizontal to vertical'],
  avoid=['the elbow dropping'],
  glow='rotator cuff',
  a=['اربط أستك قدامك في مستوى الصدر، وارفع دراعك والكوع في مستوى الكتف ومثني 90 والساعد لقدام ماسك الأستك.',
     'لف الساعد لفوق لحد ما يبقى عمودي والكوع ثابت مكانه.',
     'ارجع ببطء. 12 مرة لكل دراع.'],
  e=['Anchor a band in front at chest height; hold it with the elbow at shoulder height, bent 90°, forearm forward.',
     'Rotate the forearm up until vertical while the elbow stays put.',
     'Return slowly. 12 reps per arm.'],
  ta='الكوع ما ينزلش.', te='Don\'t let the elbow drop.')

S['m_fire_hydrant'] = dict(
  view='view from behind him at an angle', equip='a thin dark grey mat',
  frames=['on hands and knees, hands under the shoulders, knees under the hips, back flat',
          'the right knee, still bent 90 degrees, lifted out to the side until the right thigh is level with the floor, pelvis level, back flat'],
  check=['knee stays bent 90', 'pelvis stays level'],
  avoid=['leaning the whole body to the left'],
  glow='right glute',
  a=['انزل على إيديك وركبك (الإيد تحت الكتف والركبة تحت الحوض) والضهر مفرود.',
     'ارفع ركبة للجنب وهي مثنية لحد ما الفخذ يبقى موازي للأرض، والحوض ما يميلش.',
     'نزّل ببطء. 12 مرة لكل رجل.'],
  e=['Get on all fours (hands under shoulders, knees under hips), back flat.',
     'Lift one bent knee out to the side until the thigh is level with the floor without tilting the pelvis.',
     'Lower slowly. 12 per leg.'],
  ta='الجسم ما يميلش على الجنب التاني.', te='Don\'t shift your weight to the other side.')

S['m_foam_adductors'] = dict(
  view='view from above at an angle', equip='a black foam roller and a thin dark grey mat',
  frames=['lying face down propped on both forearms, the right leg bent out to the side with the inner right thigh resting on the foam roller (roller parallel to his body) just above the knee',
          'body shifted to the right so the roller is now high under the inner right thigh near the groin, forearms still supporting'],
  check=['roller parallel to the body under the inner thigh'],
  avoid=['roller under the front of the thigh'],
  glow='right inner thigh',
  a=['نام على بطنك ساند على ساعديك، وافتح رجل للجنب والركبة مثنية وحط الرولر تحت الفخذ الداخلي (موازي لجسمك).',
     'اتحرك يمين وشمال عشان الرولر يمشي من الركبة لحد قريب من الحوض.',
     'دقيقة لكل رجل.'],
  e=['Lie face down on your forearms, one leg out to the side with the knee bent and the roller under the inner thigh, parallel to your body.',
     'Shift side to side so the roller travels from the knee toward the groin.',
     '1 min per leg.'],
  ta='وقّف على النقط المشدودة واتنفس.', te='Pause and breathe on tight spots.')
