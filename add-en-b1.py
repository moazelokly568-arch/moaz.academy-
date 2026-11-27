import json

PATH = 'src/lib/content.json'
c = json.load(open(PATH))
lang = [a for a in c['academies'] if a['id'] == 'acad-lang'][0]
en = [co for co in lang['courses'] if co['id'] == 'course-en-basics'][0]

lessons = [
 dict(id='les-en-b1-present-perfect', sort=1, minutes=13,
      title='Present Perfect: اللي لسه مأثر لدلوقتي',
      summary='الفرق بينه وبين الماضي البسيط، والكلمات اللي بتكشفه زي just وalready وyet.',
      content='''## إيه الـ Present Perfect؟
زمن بيربط الماضي بالحاضر: حاجة حصلت بس أثرها لسه موجود دلوقتي.
التكوين: have/has + التصريف التالت (past participle).
- I have finished the report. = خلصت التقرير (وهو جاهز دلوقتي).
- She has visited Luxor twice. = زارت الأقصر مرتين (في حياتها، مش وقت محدد).

## الفرق المهم بينه وبين الماضي البسيط
الماضي البسيط: وقت محدد وخلصان (yesterday, in 2019, last week).
Present Perfect: وقت مش محدد أو لسه شغال (ever, never, just, already, yet, since, for).
- I saw the manager yesterday. = شفت المدير المبارح. (وقت محدد)
- I have just seen the manager. = لسه شايف المدير حالاً. (أثره دلوقتي)
- غلط: I have seen him yesterday. الوقت المحدد بيفرض الماضي البسيط.

## التصريف التالت
المنتظم زي الماضي بـ ed: work, worked, worked.
الشاذة المشهورة: go/went/gone ، see/saw/seen ، eat/ate/eaten ، take/took/taken ، write/wrote/written ، be/was-were/been ، have/had/had.

## الكلمات الكاشفة
- just = للسه: I have just arrived.
- already = خلاص: We have already sent it.
- yet = لسه؟ في السؤال والنفي: Have you finished yet? / I haven't finished yet.
- ever/never = في حياتك: Have you ever been to England?
- since = من ساعة نقطة بداية: since Monday. / for = لمدة: for three years.

## النفي والسؤال
النفي: haven't/hasn't + تصريف تالت. السؤال: Have you ...؟ / Has she ...؟

> القاعدة الذهبية: لو عرفت تقول «إمتى بالظبط»، استخدم الماضي البسيط. لو الوقت مش محدد أو الأثر لسه موجود، استخدم Present Perfect.'''),

 dict(id='les-en-b1-conditionals', sort=2, minutes=14,
      title='الجمل الشرطية: صفر وواحد واتنين',
      summary='لو حصل كذا هيحصل إيه: من الحقائق العلمية لحد الأحلام المستحيلة.',
      content='''## Conditional 0: الحقائق
حاجة دايمًا صح: if + مضارع بسيط ، مضارع بسيط.
- If you heat water to 100 degrees, it boils. = لو سخنت المية لـ 100 بتغلي.
- If the point is north, the surveyor aligns there.

## Conditional 1: الممكن يحصل
احتمال حقيقي في المستقبل: if + مضارع بسيط ، will + مصدر.
- If it rains tomorrow, we will stay home. = لو الجهاز مطر بكرة هنقعد في البيت.
- If you study every day, you will pass the exam.
- غلط: If it will rain ... ممنوع will بعد if هنا.

## Conditional 2: التخيل
حاجة مش حقيقية دلوقتي، تخيل أو نصيحة: if + ماضي بسيط ، would + مصدر.
- If I had more time, I would learn German. = لو كان عندي وقت كنت اتعلمت ألماني. (معنديش)
- If she were here, she would help us.
- ملحوظة: مع were بنقول If I were مش was في اللغة الرسمية: If I were you, I would practice daily.

## ترتيب الجملة
ممكن تبدأ بالشرط أو بالنتيجة:
- If you work hard, you will succeed.
- You will succeed if you work hard.
لو البداية بـ if بتحط فاصلة بعد جملة الشرط.

## نصيحة (advice) بـ If I were you
- If I were you, I would take the B1 course first.

> أشهر غلطتين: will بعد if في الشرط الأول، ونسيان إن التاني خيالي فلازم would مش will.'''),

 dict(id='les-en-b1-passive', sort=3, minutes=13,
      title='المبني للمجهول (Passive Voice)',
      summary='لما يكون المهم الفعل مش الفاعل: The bridge was built.',
      content='''## إمتى نستخدمه؟
لما المفعول أهم من الفاعل، أو الفاعل مجهول، أو في الكلام الرسمي والعلمي.
- The bridge was built in 1960. = الكوبري اتبنى سنة 1960. (مش مهم مين بناه)
- Mistakes were made. = حصلت أخطاء.

## التكوين
فاعل (المفعول الأصلي) + verb to be في الزمن المناسب + التصريف التالت.
- المضارع: is/are + participle — English is spoken here.
- الماضي: was/were + participle — The project was finished.
- Present perfect: has/have been + participle — The files have been uploaded.
- المستقبل: will be + participle — The results will be announced.
- مع الأفعال الناقصة: must be done ، can be used ، should be checked.

## لو عايز تقول مين عمل: by
- The map was drawn by the survey team. = الخريطة رسمها فريق المساحة.

## الأمثلة على كل زمن جنب بعض
- Active: The engineer checks the points. Passive: The points are checked.
- Active: They built the road. Passive: The road was built.
- Active: Someone has deleted the file. Passive: The file has been deleted.

## النفي والسؤال
النفي: to be فيها النفي — was not built. السؤال: Was the road built? / Are the points checked?

> الغلطة الشهيرة: كتابة الفعل التالت غلط (built مش builded). راجع جدول الأفعال الشاذة من درس الـ Present Perfect.'''),

 dict(id='les-en-b1-reported', sort=4, minutes=14,
      title='الكلام المنقول (Reported Speech)',
      summary='إزاي تحكي اللي حد قاله: تغيير الأزمنة والضمائر وكلمات الوقت.',
      content='''## إيه الفكرة؟
بدل ما تنقل كلام حد حرفي بعلامات تنصيص، بتحكيه بأسلوبك، وده بيغير الأزمنة والضمائر وكلمات الزمان.
- قال: "I am busy." = He said (that) he was busy.

## تغيير الأزمنة (تراجع خطوة للورا)
- مضارع بسيط ← ماضي بسيط: "I work" ← he said he worked.
- مضارع مستمر ← ماضي مستمر: "I am working" ← he was working.
- ماضي بسيط ← ماضي تام: "I worked" ← he had worked.
- Present perfect ← Past perfect: "I have finished" ← she had finished.
- will ← would: "I will call" ← he would call.
- can ← could: "I can help" ← she could help.
- must ← had to: "You must go" ← I had to go.

## كلمات الزمان بتتغير
- now ← then ، today ← that day ، yesterday ← the day before ، tomorrow ← the next day ، here ← there ، this ← that.

## الأسئلة المنقولة
بتبقى جملة عادية مش صيغة سؤال، ومن غير did:
- "Where do you live?" ← He asked where I lived. (مش where did I live)
- السؤال بـ yes/no بياخد if/whether: "Do you like tea?" ← She asked if I liked tea.

## الطلبات والأوامر
- "Close the door" ← He told me to close the door.
- "Don't be late" ← She asked me not to be late.

> said vs told: said to me، و told me. ممنوع said me و ممنوع told to me.'''),

 dict(id='les-en-b1-relative', sort=5, minutes=12,
      title='جمل الوصل (Relative Clauses): who, which, that, where',
      summary='بتوصل جملتين في جملة واحدة وتخلي كلامك متصل وطبيعي.',
      content='''## إيه المشكلة اللي بتحلها؟
بدل جملتين: I met a man. The man is a surveyor.
تبقى جملة: I met a man who is a surveyor. = قابلت راجل مساح.

## أدوات الوصل
- who = للناس: The engineer who designed the map.
- which = للحاجات: The book which explains GIS.
- that = تصلح للناس والحاجات في الكلام اليومي: The course that I like.
- where = للأماكن: The office where I work.
- whose = للملكية: The student whose project won.

## النوعان: تعريفية ووصفية
التعريفية (من غير فواصل): بتحدد مين أو إيه بالظبط، ولو شلتها المعنى يضيع.
- The course that teaches GIS is this one.
الوصفية (بين فاصلتين): معلومة زيادة عن حاجة معروفة أصلاً، وبتاخد which/who بس مش that:
- My brother, who lives in Cairo, is a surveyor.

## حذف الأداة
لو الأداة مفعول مش فاعل، ممكن تتحذف:
- The book (which) I bought is useful.
- لكن الفاعل ميتحذفش: The man who designed it. (مينفعش من غير who)

## أمثلة للممارسة
- The program that we use is free. = البرنامج اللي بنستخدمه مجاني.
- The city where I was born is Zagazig. = المدينة اللي اتولدت فيها الزقازيق.
- The students who passed celebrated. = الطلبة اللي نجحوا احتفلوا.

> افتكر: that مش دايمًا معناها «ده». هنا هي وصلة بس، ومعناها بالعربي بيتحس في الترجمة مش بكلمة واحدة.'''),

 dict(id='les-en-b1-linkers-email', sort=6, minutes=13,
      title='أدوات الربط وكتابة الإيميل الرسمي',
      summary='because وalthough وhowever، وبنية إيميل شغل محترم من السلام للخاتمة.',
      content='''## أدوات الربط الأساسية
- because = لأن (سبب): I stayed home because I was sick.
- so = عشان كده (نتيجة): I was sick, so I stayed home.
- but = لكن (تعارض بسيط): It was hard, but I finished.
- although/even though = رغم إن: Although it was hard, I finished. = رغم إنه كان صعب، خلصت.
- however = لكن/ومع ذلك (فاصلة أقوى بين جملتين): It was hard. However, I finished.
- therefore = لذلك (رسمي): The data was wrong. Therefore, we repeated the survey.
- in addition / moreover = بالإضافة لكده.
- for example / such as = مثلاً.

## غلطة شهيرة
although مش بتتجمع مع but في نفس الجملة:
- غلط: Although it was hard, but I finished.
- صح: Although it was hard, I finished. أو It was hard, but I finished.

## بنية الإيميل الرسمي
1. الافتتاحية: Dear Mr. Ahmed / Dear Sir or Madam (لو مش عارف الاسم).
2. سطر افتتاحي: I am writing to ask about the GIS course. = بكتبلك عشان أسأل عن كورس GIS.
3. الجسم: جمل قصيرة وواضحة، معلومة في كل سطر.
4. الطلب: Could you please send me the schedule? = ممكن لو سمحت تبعتلي الجدول؟
5. الخاتمة: I look forward to your reply.
6. التوقيع: Best regards / Kind regards + اسمك.

## مثال كامل
Dear Mr. Hassan,
I am writing to apply for the surveyor position. I have three years of experience with Total Station and AutoCAD. In addition, I have completed a GIS diploma. Could we arrange an interview next week? I look forward to your reply.
Kind regards,
Moaz Elokly

> نبرة الإيميل الرسمي: جمل قصيرة، من غير slang، والطلب بـ Could you please مش Give me.'''),
]

quizzes = [
 ('quiz-en-b1-present-perfect', 'les-en-b1-present-perfect', 'اختبر نفسك: Present Perfect', [
   ('الجملة الصح: «شفت المدير المبارح»', ['I saw the manager yesterday', 'I have seen the manager yesterday', 'I see the manager yesterday', 'I had see the manager yesterday'], 0),
   ('كلمة بتكشف إن الجملة Present Perfect:', ['just', 'yesterday', 'last year', 'in 2019'], 0),
   ('التصريف التالت من go هو:', ['gone', 'went', 'goed', 'going'], 0),
   ('النفي الصح:', ["I haven't finished yet", "I haven't finish yet", "I don't have finished", "I not have finished"], 0)]),
 ('quiz-en-b1-conditionals', 'les-en-b1-conditionals', 'اختبر نفسك: الجمل الشرطية', [
   ('If it rains tomorrow, we ___ stay home.', ['will', 'would', 'are', 'did'], 0),
   ('If I ___ you, I would practice daily.', ['were', 'am', 'will be', 'be'], 0),
   ('الجملة الصح:', ['If you heat water, it boils', 'If you will heat water, it boils', 'If you heated water, it will boil', 'If you would heat water, it boils'], 0),
   ('Conditional 2 بنستخدمه لـ:', ['موقف تخيلي مش حقيقي دلوقتي', 'حقيقة علمية دايمة', 'حدث أكيد بكرة', 'أمر مباشر'], 0)]),
 ('quiz-en-b1-passive', 'les-en-b1-passive', 'اختبر نفسك: المبني للمجهول', [
   ('The bridge ___ in 1960.', ['was built', 'is built', 'has built', 'was build'], 0),
   ('المبني للمجهول في المضارع من «The engineer checks the points»:', ['The points are checked', 'The points were checked', 'The points have checked', 'The points check'], 0),
   ('بنستخدم by عشان:', ['نقول مين عمل الفعل', 'نقول إمتى حصل الفعل', 'ننفي الجملة', 'نسأل سؤال'], 0),
   ('الصح:', ['The file has been deleted', 'The file has been delete', 'The file been deleted', 'The file is been deleted'], 0)]),
 ('quiz-en-b1-reported', 'les-en-b1-reported', 'اختبر نفسك: الكلام المنقول', [
   ('"I am busy" ← He said he ___ busy.', ['was', 'is', 'will be', 'be'], 0),
   ('"I will call" ← She said she ___ call.', ['would', 'will', 'can', 'is'], 0),
   ('"Where do you live?" ← He asked where I ___.', ['lived', 'did live', 'live', 'am living'], 0),
   ('"Don\'t be late" ← She asked me ___.', ['not to be late', 'to not be late', 'don\'t be late', 'not be late'], 0)]),
 ('quiz-en-b1-relative', 'les-en-b1-relative', 'اختبر نفسك: جمل الوصل', [
   ('The engineer ___ designed the map.', ['who', 'where', 'whose', 'which place'], 0),
   ('The office ___ I work is small.', ['where', 'who', 'whose', 'whom'], 0),
   ('الجملة الوصفية بتتحط:', ['بين فاصلتين ومش بتاخد that', 'من غير فواصل', 'بـ that دايمًا', 'في أول الجملة فقط'], 0),
   ('الصح:', ['The book which I bought is useful', 'The book which I bought it is useful', 'The book which I bought him is useful', 'The book which bought is useful'], 0)]),
 ('quiz-en-b1-linkers', 'les-en-b1-linkers-email', 'اختبر نفسك: الربط والإيميل الرسمي', [
   ('___ it was hard, I finished.', ['Although', 'But', 'So', 'Because'], 0),
   ('الغلط في:', ['Although it was hard, but I finished', 'It was hard, but I finished', 'Although it was hard, I finished', 'It was hard. However, I finished.'], 0),
   ('خاتمة إيميل رسمي مناسبة:', ['Best regards', 'Bye bye', 'See ya', 'Yo'], 0),
   ('الطلب المهذب:', ['Could you please send me the schedule?', 'Give me the schedule now', 'Send schedule', 'I want schedule'], 0)]),
]

project = dict(id='proj-en-b1', course_id='course-en-basics', sort=2,
               title='إيميل رسمي + قصة بثلاث أزمنة',
               description='مهمتان: (1) اكتب إيميل رسمي كامل بالإنجليزي تطلب فيه معلومات عن كورس أو وظيفة، بالبنية اللي اتعلمتها: افتتاحية وجسم وطلب مهذب وخاتمة. (2) اكتب قصة قصيرة (8-10 جمل) عن موقف حصلك، واستخدم فيها الماضي البسيط وPresent Perfect وجملة شرطية واحدة على الأقل. سلّمهم في ملف نصي.')

module = dict(id='mod-en-b1', sort=3, title='مستوى B1: تفاصيل وترابط',
              lessons=[{k: l[k] for k in ('id','title','summary','minutes','sort','content')} for l in lessons])

en['modules'].append(module)
en['title'] = 'الإنجليزية من الصفر لحد الاحتراف'
en['description'] = 'مسار كامل من A1 لـ C2: قواعد ومحادثة وكتابة رسمية، بأمثلة من الشغل والحياة.'

for qid, lid, title, qs in quizzes:
    c['quizzes'].append(dict(id=qid, lesson_id=lid, title=title, questions=[
        dict(id=qid + '-' + str(i+1), question=t, options=o, correct_index=ci, sort=i+1)
        for i, (t, o, ci) in enumerate(qs)]))
c['projects'].append(project)

json.dump(c, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('B1 added. EN modules:', [(m['id'], len(m['lessons'])) for m in en['modules']])
print('totals: lessons', sum(len(m['lessons']) for a in c['academies'] for co in a['courses'] for m in co['modules']),
      'quizzes', len(c['quizzes']), 'projects', len(c['projects']))
