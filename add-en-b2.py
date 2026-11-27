import json

PATH = 'src/lib/content.json'
c = json.load(open(PATH))
lang = [a for a in c['academies'] if a['id'] == 'acad-lang'][0]
en = [co for co in lang['courses'] if co['id'] == 'course-en-basics'][0]

lessons = [
 dict(id='les-en-b2-conditionals3', sort=1, minutes=14,
      title='الشرط الثالث والمختلط: لو كان الزمن رجع',
      summary='ندم على الماضي وربط الماضي بالحاضر: If I had studied, I would have passed.',
      content='''## Conditional 3: ندم على الماضي
حاجة ماحصلتش في الماضي وبنتخيل نتيجتها: if + past perfect ، would have + تصريف تالت.
- If I had studied, I would have passed. = لو كنت ذاكرت، كنت نجحت. (مذاكرتش ورسبت)
- If she had left earlier, she would have caught the train.
- If we had checked the data, we wouldn't have made that mistake.

## Conditional المختلط (Mixed)
ماضي غيرل حاجة في الحاضر: if + past perfect ، would + مصدر.
- If I had learned English earlier, I would have a better job now. = لو كنت اتعلمت إنجليزي بدري، كان عندي شغل أحسن دلوقتي.
- If she had saved money, she wouldn't be in debt now.

## ملخص الأربعة
- صفر: حقيقة (if + مضارع ، مضارع).
- واحد: ممكن يحصل (if + مضارع ، will).
- اتنين: خيال حاضر (if + ماضي ، would).
- تلاتة: ندم ماضي (if + past perfect ، would have).

## بدائل if في المستوى ده
- unless = إلا لو: Unless you hurry, you'll be late. = لو مش مستعجل هتتأخر.
- provided (that) / as long as = بشرط إن: You can go as long as you come back early.
- in case = تحسبًا: Take an umbrella in case it rains.

## التخيل في الكلام اليومي
- Had I known, I would have helped. = لو كنت أعرف كنت ساعدت. (صيغة رسمية بالقلب: Had I known بدل If I had known)

> الغلطة الشهيرة: "If I would have studied". ممنوع would في شق الشرط؛ الشرط دايمًا past perfect هنا.'''),

 dict(id='les-en-b2-wish', sort=2, minutes=12,
      title='wish وif only: التمني والشكوى',
      summary='بتقول "يا ريت" بثلاث طرق حسب الزمن: حاضر أو ماضي أو شكوى من حد.',
      content='''## التمني عن الحاضر: wish + ماضي بسيط
حاجة مش حقيقية دلوقتي ونتمنى غيرها:
- I wish I had a car. = يا ريت كان عندي عربية. (معنديش)
- I wish I lived near work.
- I wish I were taller. (were مش was في الرسمي)

## التمني عن الماضي: wish + past perfect
ندم على حاجة حصلت أو ماحصلتش:
- I wish I had studied harder. = يا ريتني ذاكرت أحسن.
- She wishes she hadn't sold the land.

## الشكوى من حد: wish + would
لما حاجة بتضايقنا وعايزينها تتغير:
- I wish you would listen to me. = يا ريتك تسمعني.
- I wish it would stop raining.
- ملحوظة: ممنوع would مع نفس الفاعل: مينفعش I wish I would (هنا استخدم could: I wish I could swim).

## if only = نفس المعنى بس أقوى
- If only I had more time! = يا ريت بس كان عندي وقت!
- If only I had listened to your advice.

## الفرق بين wish وhope
- hope لحاجة ممكنة في المستقبل: I hope you pass. (ممكن)
- wish لحاجة مستحيلة أو ندم: I wish I could fly.

> قاعدة سريعة: حاضر = ماضي بسيط، ماضي = past perfect، شكوى من تصرف حد = would.'''),

 dict(id='les-en-b2-passive-adv', sort=3, minutes=13,
      title='المبني للمجهول المتقدم وhave/get something done',
      summary='The car was repaired vs I had the car repaired: مين عمل ومين طلب.',
      content='''## have/get something done
لما أنت مش اللي بتعمل الحاجة، بس بتدبّر إنها تتعمل:
- I had my car repaired. = خليت عربيتي تتصلح (ميكانيكي صلحها).
- She is getting her hair cut. = بتقص شعرها عند الكوافير.
- We had the office painted last month.
التكوين: have/get + المفعول + التصريف التالت.
- في أي زمن: I will have the documents translated. / I am having my laptop fixed.

## المجهول مع الأفعال الناقصة
- The work must be finished today. = الشغل لازم يخلص النهارده.
- The report can be sent by email.
- This form should be signed.

## It is said that... / He is said to...
للشائعات والكلام المتداول:
- It is said that he is a genius. = بيقولوا إنه عبقري.
- He is said to be a genius.
- It is believed that the project will finish early.

## المجهول المستمر
- The road is being repaired now. = الطريق بيتصلح دلوقتي.
- The bridge was being built when I visited.

## متى الأفضل الفاعل؟
الكتابة العلمية والتقارير بتحب المجهول: The samples were collected and analyzed.
لكن لو الفاعل مهم، سيبها active.

> فرق مهم: I repaired my car = أنا اللي صلحتها. I had my car repaired = حد تاني صلحها وأنا دفعت.'''),

 dict(id='les-en-b2-deduction', sort=4, minutes=12,
      title='الاستنتاج بالأفعال الناقصة: must have وcan\'t have',
      summary='أكيد حصل كذا، مستحيل يكون كذا: الاستنتاج المنطقي عن الحاضر والماضي.',
      content='''## الاستنتاج عن الحاضر
- must = أكيد: He must be tired. = أكيد تعبان (دليل: شغال من الصبح).
- can't = مستحيل: He can't be tired. = مستحيل يكون تعبان (نايم 12 ساعة).
- might/may/could = ممكن: She might be in a meeting.

## الاستنتاج عن الماضي
must have / can't have / might have + تصريف تالت:
- He must have forgotten the meeting. = أكيد نسي الاجتماع (مجاش).
- She can't have seen the email. = مستحيل تكون شافت الإيميل (لسه مرسلته).
- They might have missed the train.

## ملحوظات مهمة
- عكس mustn't هنا هو can't مش mustn't: He can't be Egyptian. = مستحيل يكون مصري (mustn't معناها ممنوع).
- السؤال بـ could/might: Where could he have gone? = ممكن يكون راح فين؟

## أمثلة من الشغل
- The GPS signal is weak; the antenna must be damaged. = الإشارة ضعيفة، يبقى أكيد الهوائي بايظ.
- The total station is off by 10cm; someone must have moved the tripod.
- He can't have calibrated it; the error is huge.

## ترتيب القوة
must have (أكيد 95%) ← might have (ممكن 50%) ← can't have (مستحيل 5%).

> الفكرة كلها إنك بتستنتج مش بتجزم: must have معناها "كل الأدلة بتقول كده" مش "أنا شفته بعيني".'''),

 dict(id='les-en-b2-reporting-verbs', sort=5, minutes=13,
      title='أفعال النقل المتقدمة: suggest, accuse, promise...',
      summary='بدل said بس: 10 أفعال نقل بتركيباتها الصح، لأن كل فعل ليه شكل.',
      content='''## الفكرة
Reported speech البسيطة بتستخدم said/told، بس اللغة الطبيعية بتستخدم فعل بيعبّر عن نوع الكلام: وعد أو اقتراح أو تحذير. كل فعل ليه تركيب ثابت لازم يتحفظ.

## verb + to-infinitive (الوعود والطلبات)
- promise: He promised to send the files. = وعد إنه هيبعت الملفات.
- offer: She offered to help me.
- refuse: He refused to answer.
- agree: They agreed to meet on Monday.
- threaten: He threatened to resign.

## verb + object + to-infinitive (النصائح والأوامر)
- advise: He advised me to rest. = نصحني أرتاح.
- warn: She warned me not to be late.
- remind: He reminded me to bring the device.
- invite: They invited us to attend.

## verb + -ing (الاعترافات والاقتراحات)
- suggest: He suggested using a new program. = اقترح إننا نستخدم برنامج جديد.
- admit: She admitted making a mistake.
- deny: He denied taking the money.
- recommend: I recommend reading this book.

## verb + that
- claim: He claimed that he was innocent.
- explain: She explained that the project was late.
- complain: He complained that the room was cold.

## accuse/apologize
- accuse + of + -ing: He accused me of breaking the device.
- apologize + for + -ing: She apologized for being late.

> احفظ الفعل مع تركيبه كوحدة واحدة: advise me TO rest, suggest USING, promise TO send. الفعل من غير تركيبه الصح بيطلع غلط.'''),

 dict(id='les-en-b2-essay', sort=6, minutes=15,
      title='كتابة المقال الرأي (Opinion Essay)',
      summary='بنية المقال من المقدمة للخاتمة، أدوات الربط المتقدمة، وإزاي تعبّر عن رأيك بثقة.',
      content='''## بنية المقال (4 فقرات)
1. Introduction: تعرض الموضوع ورأيك في جملة أخيرة واضحة (thesis).
2. Body 1: أقوى سبب لرأيك + مثال.
3. Body 2: سبب تاني، أو الرأي المخالف وردك عليه.
4. Conclusion: تلخيص وتأكيد رأيك بصيغة مختلفة.

## التعبير عن الرأي
- In my opinion / In my view = في رأيي.
- I strongly believe that = أنا مقتنع جدًا إن.
- It seems to me that = يبدو لي إن.
- From my perspective = من وجهة نظري.

## عرض الرأي المخالف والرد
- Some people argue that = ناس بتقول إن.
- It is often claimed that = بيتقال إن.
- However, this argument ignores the fact that = بس الكلام ده بيتجاهل إن.
- While it is true that ..., it is also important to remember that ...

## أدوات ربط متقدمة
- Firstly / Secondly / Finally = أولاً، ثانيًا، أخيرًا.
- On the one hand / On the other hand = من ناحية ومن ناحية تانية.
- As a result / Consequently = وكنتيجة لده.
- Not only ... but also: Technology not only saves time but also reduces errors.

## جملة افتتاحية للمقدمة
Nowadays, technology plays a major role in education. = في العصر الحالي التكنولوجيا ليها دور كبير في التعليم.

## نموذج مصغر
In my opinion, learning English online is better than in classrooms. Firstly, online courses allow students to learn at their own pace. For example, a worker can study after midnight. Secondly, online learning is cheaper, as there are no transport costs. On the other hand, some people argue that classrooms offer direct contact. However, video calls have reduced this gap. In conclusion, while classrooms have benefits, online learning is more practical for busy adults.

> قاعدة الكتابة: جملة واحدة = فكرة واحدة. الجملة الطويلة الملخبطة بتضيع الفكرة، والمقال الكويس بيقنع بالترتيب مش بالصوت العالي.'''),
]

quizzes = [
 ('quiz-en-b2-cond3', 'les-en-b2-conditionals3', 'اختبر نفسك: الشرط الثالث', [
   ('If I ___ studied, I would have passed.', ['had', 'have', 'would have', 'did'], 0),
   ('If she had left earlier, she ___ the train.', ['would have caught', 'will catch', 'would catch', 'catches'], 0),
   ('unless معناها:', ['إلا لو', 'بسبب', 'بالرغم من', 'بعد'], 0),
   ('المختلط الصح (ماضي أثر في الحاضر):', ['If I had learned English earlier, I would have a better job now', 'If I learned English earlier, I would have a better job', 'If I had learned English earlier, I would have had a better job now', 'If I learn English, I would have better job'], 0)]),
 ('quiz-en-b2-wish', 'les-en-b2-wish', 'اختبر نفسك: wish وif only', [
   ('يا ريت كان عندي عربية (دلوقتي):', ['I wish I had a car', 'I wish I have a car', 'I wish I would have a car', 'I hope I had a car'], 0),
   ('ندم على الماضي:', ['I wish I had studied harder', 'I wish I studied harder', 'I wish I would study harder', 'I wish I study harder'], 0),
   ('شكوى من تصرف حد:', ['I wish you would listen', 'I wish you listened', 'I wish you listen', 'I wish you had listened'], 0),
   ('الفرق بين hope وwish:', ['hope لممكن وwish لمستحيل أو ندم', 'hope للماضي وwish للمستقبل', 'مفيش فرق', 'wish لممكن وhope لمستحيل'], 0)]),
 ('quiz-en-b2-passive-adv', 'les-en-b2-passive-adv', 'اختبر نفسك: المجهول المتقدم', [
   ('I had my car repaired معناها:', ['حد تاني صلح عربيتي', 'أنا صلحت عربيتي', 'عربيتي اتكسرت', 'أنا هصلح عربيتي'], 0),
   ('التكوين الصح:', ['have/get + المفعول + التصريف التالت', 'have + المصدر', 'get + الماضي البسيط', 'have + to + مصدر'], 0),
   ('The work ___ finished today.', ['must be', 'must been', 'must have', 'must is'], 0),
   ('It is said that he is a genius معناها:', ['بيقولوا إنه عبقري', 'هو قال إنه عبقري', 'أكيد إنه عبقري', 'مستحيل يكون عبقري'], 0)]),
 ('quiz-en-b2-deduction', 'les-en-b2-deduction', 'اختبر نفسك: الاستنتاج', [
   ('أكيد نسي الاجتماع:', ['He must have forgotten the meeting', 'He must forget the meeting', 'He can\'t have forgotten the meeting', 'He might forget'], 0),
   ('مستحيل تكون شافت الإيميل:', ["She can't have seen the email", "She mustn't have seen the email", "She couldn't saw the email", "She can't saw"], 0),
   ('الاستنتاج عن الماضي بياخد:', ['have + تصريف تالت', 'المصدر', 'المضارع المستمر', 'ed بس'], 0),
   ('عكس must في الاستنتاج هو:', ["can't", "mustn't", "don't have to", "needn't"], 0)]),
 ('quiz-en-b2-reporting', 'les-en-b2-reporting-verbs', 'اختبر نفسك: أفعال النقل', [
   ('He advised me ___ rest.', ['to', 'for', 'on', 'that'], 0),
   ('He suggested ___ a new program.', ['using', 'to use', 'use', 'used'], 0),
   ('She apologized ___ being late.', ['for', 'about', 'of', 'to'], 0),
   ('He accused me ___ breaking the device.', ['of', 'for', 'to', 'with'], 0)]),
 ('quiz-en-b2-essay', 'les-en-b2-essay', 'اختبر نفسك: المقال الرأي', [
   ('ترتيب المقال الصح:', ['مقدمة، سببين، خاتمة', 'خاتمة، مقدمة، سبب', 'سبب، سبب، سبب', 'مقدمة بس'], 0),
   ('للتعبير عن رأي المخالفين:', ['Some people argue that', 'I strongly believe', 'In my opinion', 'Finally'], 0),
   ('On the one hand ... بتكمل بـ:', ['on the other hand', 'on the second hand', 'in the other side', 'another hand'], 0),
   ('قاعدة الكتابة الكويسة:', ['جملة واحدة = فكرة واحدة', 'جمل طويلة معقدة دايمًا', 'كلمات صعبة كتير', 'بدون فقرات'], 0)]),
]

project = dict(id='proj-en-b2', course_id='course-en-basics', sort=3,
               title='مقال رأي 150-200 كلمة',
               description='اكتب مقال رأي بالإنجليزي (150-200 كلمة) عن موضوع تختاره: التعليم أونلاين أو العمل من البيت أو أهمية تعلم لغة تانية. التزم بالبنية: مقدمة فيها رأيك بوضوح، فقرتين أسباب مع مثال، فقرة تعرض الرأي المخالف وترد عليه، وخاتمة. استخدم 5 على الأقل من أدوات الربط اللي اتعلمتها. بعد ما تخلص اقرأ المقال بصوت عالي وسجّل نفسك.')

module = dict(id='mod-en-b2', sort=4, title='مستوى B2: دقة وإقناع',
              lessons=[{k: l[k] for k in ('id','title','summary','minutes','sort','content')} for l in lessons])

en['modules'].append(module)

for qid, lid, title, qs in quizzes:
    c['quizzes'].append(dict(id=qid, lesson_id=lid, title=title, questions=[
        dict(id=qid + '-' + str(i+1), question=t, options=o, correct_index=ci, sort=i+1)
        for i, (t, o, ci) in enumerate(qs)]))
c['projects'].append(project)

json.dump(c, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('B2 added. EN modules:', [(m['id'], len(m['lessons'])) for m in en['modules']])
print('totals: lessons', sum(len(m['lessons']) for a in c['academies'] for co in a['courses'] for m in co['modules']),
      'quizzes', len(c['quizzes']), 'projects', len(c['projects']))
