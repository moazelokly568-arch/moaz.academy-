import json

PATH = 'src/lib/content.json'
c = json.load(open(PATH))
lang = [a for a in c['academies'] if a['id'] == 'acad-lang'][0]
en = [co for co in lang['courses'] if co['id'] == 'course-en-basics'][0]

lessons = [
 dict(id='les-en-c2-modality-nuance', sort=1, minutes=14,
      title='دقائق الأفعال الناقصة: الفروق الخفية بين would وcould وmight',
      summary='مستوى الاحتراف: نفس الفعل بمعنى مختلف حسب النبرة والسياق، والأفعال الهامشية dare وneed.',
      content='''## الفروق الخفية في الاحتمال
- must = أكيد جدًا (95%): He must be the manager.
- should/ought to = متوقع منطقيًا: He should arrive by 6. = المفروض يوصل الساعة 6.
- could = ممكن نظريًا: It could rain. (مفيش دليل قوي)
- might/may = احتمال حقيقي 50%: It might rain; take an umbrella.
- الفرق بين could وmight: could احتمال عام، might احتمال محسوب من المتكلم.

## would في المواقف المهذبة والفرضية
- Would you mind closing the window? = ممكن لو سمحت تقفل الشباك؟ (أرقى طلب)
- I would imagine he is tired. = أتخيل إنه تعبان (تخمين مهذب).
- He would say that! = طبيعي يقول كده! (سخرية خفيفة)

## الأفعال الهامشية (marginal modals)
- dare = يجرؤ: How dare you speak to me like that? / I dare not ask. (rare, رسمي)
- needn't = مش محتاج: You needn't have come. = ماكانش لازم تيجي (وجيت).
- used to vs would للماضي المعتاد: used to للحالات والأفعال (I used to live there)، would للأفعال المتكررة بس (We would play every Friday)، ومينفعش would مع حالة مستمرة.

## be to = ترتيب رسمي/قدر
- The president is to visit Cairo. = الرئيس هيزور القاهرة (رسمي، مجدول).
- You are not to leave the room. = ممنوع تسيب الأوضة (أمر رسمي).

## shall في القانوني
- The tenant shall pay rent monthly. = على المستأجر دفع الإيجار شهريًا (نص قانوني ملزم).

> في المستوى ده مش بتحفظ ترجمة الفعل، بتحفظ النبرة: could you طلب عادي، would you أرقى، might I suggest اقتراح دبلوماسي جدًا.'''),

 dict(id='les-en-c2-phrasal', sort=2, minutes=15,
      title='الأفعال المركبة (Phrasal Verbs): إتقان حقيقي',
      summary='السر اللي بيفرق الطالب من المتحدث الطبيعي: الأفعال اللي معناها بيتغير بحرف واحد.',
      content='''## القواعد الأساسية
الفعل المركب = فعل + حرف جر (particle)، والمعنى الجديد غالبًا مش متوقع:
- look after = يعتني بـ ، look for = يدور على ، look up = يبحث في قاموس ، look forward to = يستنى بشوق.

## القابل للفصل وغير القابل
- separable: turn the light on / turn it on (الضمير لازم في النص: turn on it غلط).
- inseparable: look after the kids / look after them (مينفعش look them after).
- القاعدة: الضمير دايمًا في النص لو الفعل قابل للفصل.

## مجموعة الشغل والدراسة
- carry out = ينفذ: We carried out the survey.
- figure out = يفهم/يحل: I can't figure out this error.
- put off = يأجل: Don't put off your studies.
- come up with = يجيب فكرة: She came up with a great solution.
- deal with = يتعامل مع: I deal with clients daily.
- run out of = يخلص منه: We ran out of time.
- catch up with = يلحق بـ: I need to catch up with my readings.
- fall behind = يتأخر عن: Don't fall behind in the course.
- go over = يراجع: Let's go over the report.
- point out = يوضح/ينبّه: He pointed out the mistake.

## مجموعة الحياة
- bring up = يربي (أطفال) أو يفتح (موضوع)
- get along with = يتوافق مع
- put up with = يتحمل
- look down on = يستصغر ، look up to = يحترم

## أفعال بأكتر من معنى
- take off: الطائرة أقلعت / خلع الهدوم / نجح فجأة.
- pick up: يلقط / يتعلم بالصدفة (pick up a language) / ياخد حد بعربيته.

> طريقة المذاكرة: احفظ كل فعل مركب في جملة من حياتك. «I'll figure out the GPS settings» أحسن من ترجمة معزولة.'''),

 dict(id='les-en-c2-word-formation', sort=3, minutes=13,
      title='بناء الكلمات: البادئات واللواحق والتحويل',
      summary='إزاي كلمة واحدة تديك عشر كلمات: happy, unhappy, happiness, happily, happier...',
      content='''## اللواحق الأساسية
- اسم من فعل: -tion/-sion (decide→decision, discuss→discussion), -ment (develop→development), -al (arrive→arrival), -ance/-ence (perform→performance, exist→existence).
- صفة من اسم: -ful (care→careful), -less (care→careless), -ous (danger→dangerous), -ive (create→creative), -ic (science→scientific), -able (read→readable).
- صفة من فعل: -ing/-ed (boring/bored, interesting/interested).
- حال من صفة: -ly (quick→quickly, careful→carefully).
- فعل من صفة/اسم: -ize (modern→modernize), -ify (simple→simplify), -en (wide→widen).

## البادئات للنفي
- un- (unhappy, unable) ، in-/im-/il-/ir- (incorrect, impossible, illegal, irregular) ، dis- (disagree, dishonest) ، non- (non-profit) ، mis- (misunderstand) ، anti- (antisocial) ، over- (overestimate) ، under- (underestimate) ، pre- (preview) ، re- (rewrite).

## التحويل (conversion): نفس الكلمة وظيفتين
- email: اسم وفعل — Send me an email / Email me.
- Google: اسم وفعل — Google it.
- access, impact, research كلها اسم وفعل.

## الكلمات المركبة
- noun + noun: web developer ، data analysis
- adjective + noun: open-source ، full-time
- noun + verb: troubleshooting

## تمرين عائلة كلمة
produce: production (اسم) ، productive (صفة) ، productively (حال) ، reproduce (فعل ببادئة) ، productivity (اسم تاني).

> في الامتحانات المتقدمة (C2) بتلاقي فقرة ناقصها كلمات وتتطلب تحويل الكلمة المعطاة للصيغة الصح: قواعد + إحساس بالموقع في الجملة.'''),

 dict(id='les-en-c2-register', sort=4, minutes=13,
      title='تغيير السجل اللغوي (Register): من العامية للرسمي',
      summary='نفس المعنى بثلاث درجات: مع صاحبك، في الشغل، في تقرير رسمي.',
      content='''## تلات درجات للسجل
1. عايز مساعدتك (مع صاحبك): Hey, can you give me a hand with this stuff?
2. طلب شغل (زميل/مدير): Could you please help me with this task?
3. رسمي جدًا (خطاب): I would be grateful if you could assist me with this matter.

## تحويلات شهيرة عامي ← رسمي
- ask for ← request ، get ← obtain/receive ، need ← require ، help ← assist ، buy ← purchase ، start ← commence ، end ← terminate ، show ← demonstrate ، tell ← inform ، think about ← consider ، make sure ← ensure ، deal with ← address/handle ، find out ← ascertain ، put off ← postpone.

## التخفيف الدبلوماسي (softening)
بدل الأمر المباشر:
- غلط مهني: Send me the file.
- دبلوماسي: Could you send me the file when you have a moment?
- أرقى: I would appreciate it if you could send me the file at your earliest convenience.

## التلطيف (euphemism) والتقليل (understatement)
- He was let go. = اتفصل (بدل fired).
- The results were not entirely satisfactory. = النتايج وحشة (بأسلوب مهذب).
- I am not entirely convinced. = أنا مش مقتنع (بأدب).

## اختيار السجل
السجل بيتحدد بمين اللي قدامك: صديق، مدير، عميل، لجنة امتحان. الخطأ في السجل أسوأ من خطأ القواعد: قواعد غلط بتسمع زي أجنبي، سجل غلط بتسمع وقح أو طفولي.

## تمرين
حوّل للرسمي: «The boss wants the report ASAP because the client is really mad.»
- The manager has requested the report urgently, as the client is extremely dissatisfied.

> قاعدة C2 الذهبية: مفيش كلمة غلط في ذاتها، في كلمة غلط في السياق ده.'''),

 dict(id='les-en-c2-implied', sort=5, minutes=13,
      title='المعنى الضمني والنبرة: اللي مش بيتقال',
      summary='القراءة بين السطور: السخرية والتلميح والمعنى المخفي في الكلام والنصوص.',
      content='''## اللي بيتقال مش دايمًا اللي بيتقصد
- "That's an interesting idea." بنبرة هابطة = مش معجب بالفكرة.
- "Well, I suppose you tried." = أداءك كان ضعيف (تلميح).
- "How nice of you to finally join us." = اتأخرت (سخرية).

## إشارات المعنى الضمني
- التهوين: quite good ممكن معناها "مش عظيم" في الإنجليزي البريطاني.
- التهويل المقصود: "It was the worst day of my life" عن زحمة عادية = مزاح.
- السؤال البلاغي: "Do you think I have time for this?" = معنديش وقت.

## فعل الكلام غير المباشر
- I wonder if you could... = طلب (مش فضول).
- You might want to check the data again. = فيه غلطة (تنبيه مهذب).
- I'm not sure that's correct. = ده غلط.

## في النصوص المكتوبة
- صيغة المجهول بتواري المسؤولية: Mistakes were made. (مين عملها؟)
- الصفات المحايدة بتخبي رأي: The policy was described as "ambitious". (الكاتب مش متأكد)
- علامات التنصيص للتشكيك: The "expert" gave his opinion. = مش مقتنع إنه خبير.

## إزاي تتدرب
لما تقرأ أو تسمع، اسأل نفسك تلات أسئلة: مين المتكلم؟ بيكلم مين؟ عايز يحقق إيه بالجملة دي بالظبط؟ الإجابة التالتة هي المعنى الضمني.

## تحذير ثقافي
الإنجليزي (خصوصًا البريطاني) بيستخدم التلطيف أكتر من العربي: "That's not bad" ممكن مديح حقيقي، و"very good" ممكن مجرد أدب. اسمع النبرة مش الكلمات.

> في امتحانات C2 أسئلة كتير بتسأل: What does the speaker imply? مش What does he say.'''),

 dict(id='les-en-c2-rhetoric', sort=6, minutes=15,
      title='البلاغة والإقناع: المناظرة والعرض والتفاوض',
      summary='آخر مستوى: إزاي تدافع عن رأي، تعرض فكرة، وتفاوض بالإنجليزي بثقة محترف.',
      content='''## أدوات البلاغة
- التكرار الثلاثي: We came, we saw, we conquered. التكرار بيثبت في الذاكرة.
- السؤال البلاغي: Do we want to fail? Of course not.
- المقابلة (contrast): Ask not what your country can do for you; ask what you can do for your country.
- التصعيد: good, better, best / first in quality, first in service, first in trust.

## المناظرة (debate)
- عرض موقفك: The way I see it, / It is my firm belief that...
- الاعتراف بالطرف التاني: I take your point about cost. However,...
- الهجوم المهذب: I see it differently. / With respect, that overlooks...
- الرد على المقاطعة: If I may finish my point...
- التلخيص: To sum up, the evidence is clear.

## العرض التقديمي (presentation)
- الافتتاح: Good morning. Today I will talk about three things: cost, time, and quality.
- التنقل بين الأجزاء: Moving on to the second point... / This brings me to...
- الإشارة للشرائح: As you can see from this chart...
- التعامل مع الأسئلة: That's a fair question. / I'll come back to that at the end.
- الختام: To conclude, / Thank you for your attention.

## التفاوض (negotiation)
- البداية بموقف ناعم: We were hoping for a lower price.
- الشرط: We could accept that if you include training.
- الرفض المهذب: I'm afraid that's beyond our budget. / That would be difficult for us.
- الوسط: Let's meet halfway. / How about we split the difference?
- التثبيت: So, to confirm: delivery in March, training included, and a 5% discount.

## جملة المستوى الأعلى
كل الجمل دي بتشتغل لأنها مهذبة وواضحة في نفس الوقت. الإقناع مش صوت عالي؛ الإقناع = منطق + ثقة + احترام للطرف التاني.

> مشروع المستوى ده عملي: هتسجل نفسك بتعرض أو بتفاوض، لأن البلاغة بتتقاس بالصوت مش بالورقة.'''),
]

quizzes = [
 ('quiz-en-c2-modality', 'les-en-c2-modality-nuance', 'اختبر نفسك: دقائق الناقصة', [
   ('You needn\'t have come معناها:', ['ماكانش لازم تيجي (وجيت)', 'ممنوع تيجي', 'لازم تيجي', 'هتيجي بكرة'], 0),
   ('الأرقى للطلب:', ['Would you mind closing the window?', 'Close the window', 'You must close window', 'Closing window now'], 0),
   ('The president is to visit Cairo معناها:', ['زيارة رسمية مجدولة', 'عايز يزور', 'زار', 'ممكن يزور'], 0),
   ('used to vs would للماضي:', ['would للأفعال المتكررة بس مش للحالات', 'would للحالات بس', 'مفيش فرق', 'used to للمستقبل'], 0)]),
 ('quiz-en-c2-phrasal', 'les-en-c2-phrasal', 'اختبر نفسك: الأفعال المركبة', [
   ('carry out معناها:', ['ينفذ', 'يحمل برا', 'يأجل', 'يلغي'], 0),
   ('put off معناها:', ['يأجل', 'يطفي', 'يلبس', 'يكمل'], 0),
   ('الضمير في الفعل القابل للفصل:', ['في النص: turn it on', 'في الآخر: turn on it', 'ممنوع', 'قبل الفعل'], 0),
   ('come up with معناها:', ['يجيب فكرة/حل', 'يطلع فوق', 'ييجي مع', 'يستلم'], 0)]),
 ('quiz-en-c2-wordform', 'les-en-c2-word-formation', 'اختبر نفسك: بناء الكلمات', [
   ('الاسم من decide هو:', ['decision', 'decisive', 'deciding', 'decidement'], 0),
   ('بادئة النفي قبل possible:', ['im-', 'un-', 'dis-', 'non-'], 0),
   ('الحال من careful هو:', ['carefully', 'carefulness', 'carefuler', 'carefuled'], 0),
   ('conversion يعني:', ['نفس الكلمة اسم وفعل', 'ترجمة الكلمة', 'حذف حرف', 'جمع الكلمة'], 0)]),
 ('quiz-en-c2-register', 'les-en-c2-register', 'اختبر نفسك: السجل اللغوي', [
   ('الرسمي من get هو:', ['obtain', 'take', 'catch', 'grab'], 0),
   ('الرد الدبلوماسي على طلب:', ['Could you send me the file when you have a moment?', 'Send file now', 'Give me', 'You send file'], 0),
   ('He was let go معناها:', ['اتفصل (تلطيف)', 'سابوه يمشي', 'اخد أجازة', 'ترقى'], 0),
   ('الخطأ الأسوأ في الكلام الرسمي:', ['السجل الغلط', 'غلطة إملائية', 'جملة قصيرة', 'فاصلة زيادة'], 0)]),
 ('quiz-en-c2-implied', 'les-en-c2-implied', 'اختبر نفسك: المعنى الضمني', [
   ('"How nice of you to finally join us" غالبًا معناها:', ['اتأخرت (سخرية)', 'مديح صادق', 'ترحيب رسمي', 'سؤال'], 0),
   ('You might want to check the data again معناها الضمني:', ['فيه غلطة محتملة', 'اقتراح ترفيهي', 'أمر عسكري', 'ممنوع المراجعة'], 0),
   ('علامات التنصيص حوالين "expert" بتدل على:', ['تشكيك', 'تأكيد', 'مديح', 'سؤال'], 0),
   ('سر فهم الضمني:', ['مين بيكلم مين وليه', 'ترجمة كل كلمة', 'عدد الكلمات', 'نوع الخط'], 0)]),
 ('quiz-en-c2-rhetoric', 'les-en-c2-rhetoric', 'اختبر نفسك: البلاغة والتفاوض', [
   ('التكرار الثلاثي مثاله:', ['We came, we saw, we conquered', 'Hello, hi, hey', 'Run fast now', 'Yes yes yes'], 0),
   ('الاعتراف بالطرف التاني في المناظرة:', ['I take your point about cost. However...', 'You are wrong', 'Shut up', 'No no no'], 0),
   ('الرفض المهذب في التفاوض:', ["I'm afraid that's beyond our budget", 'No way', 'Too expensive, bye', 'Never'], 0),
   ('عرض انتقالي في presentation:', ['Moving on to the second point...', 'Bye', 'Whatever', 'Stop'], 0)]),
]

project = dict(id='proj-en-c2', course_id='course-en-basics', sort=5,
               title='عرض تقديمي مسجل 5 دقايق + نص بثلاثة سجلات',
               description='مهمتان ختاميتان للمستوى C2: (1) سجّل صوتك أو فيديو 5 دقايق بتعرض فيه موضوع تقني أو فكرة مشروع بالإنجليزي: افتتاحية واضحة، تنقلات بين الأجزاء، ختام. اسمع التسجيل وقيّم نفسك: هل النبرة واثقة؟ هل الجمل واضحة؟ سجّل مرة تانية بعد التحسين. (2) خد فقرة قصيرة من كتابتك القديمة واكتبها بثلاثة سجلات: رسالة لصديق، إيميل لمدير، وفقرة تقرير رسمي. لاحظ الفرق في اختيار الكلمات والجمل.')

module = dict(id='mod-en-c2', sort=6, title='مستوى C2: الاحتراف الكامل',
              lessons=[{k: l[k] for k in ('id','title','summary','minutes','sort','content')} for l in lessons])

en['modules'].append(module)
en['level'] = 'A1 - C2'

for qid, lid, title, qs in quizzes:
    c['quizzes'].append(dict(id=qid, lesson_id=lid, title=title, questions=[
        dict(id=qid + '-' + str(i+1), question=t, options=o, correct_index=ci, sort=i+1)
        for i, (t, o, ci) in enumerate(qs)]))
c['projects'].append(project)

json.dump(c, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('C2 added. EN modules:', [(m['id'], len(m['lessons'])) for m in en['modules']])
print('EN lessons:', sum(len(m['lessons']) for m in en['modules']))
print('totals: lessons', sum(len(m['lessons']) for a in c['academies'] for co in a['courses'] for m in co['modules']),
      'quizzes', len(c['quizzes']), 'projects', len(c['projects']))
