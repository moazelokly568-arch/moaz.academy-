import json

PATH = 'src/lib/content.json'
c = json.load(open(PATH))
lang = [a for a in c['academies'] if a['id'] == 'acad-lang'][0]
en = [co for co in lang['courses'] if co['id'] == 'course-en-basics'][0]

lessons = [
 dict(id='les-en-c1-inversion', sort=1, minutes=14,
      title='القلب للتأكيد (Inversion): Never have I seen',
      summary='لما الجملة تبدأ بكلمة نفي، الفاعل والفعل بيتقلبوا زي السؤال، وده أسلوب رسمي قوي.',
      content='''## إيه القلب؟
في الإنجليزي الرسمي، لو بدأنا الجملة بتعبير نفي أو تقييد، بنقلب الفعل المساعد قبل الفاعل (زي السؤال):
- Never have I seen such accuracy. = عمري ما شفت دقة زي دي.
- Rarely does he make mistakes. = نادرًا ما بيغلط.

## التعبيرات اللي بتعمل قلب
- Never / Rarely / Seldom: Never have I been so tired.
- Hardly ... when: Hardly had I arrived when the phone rang. = بالكاد وصلت لما التليفون رن.
- Scarcely ... when: نفس الفكرة.
- No sooner ... than: No sooner had I sat down than the meeting started.
- Not only ... but also: Not only did he finish early, but he also helped others.
- Under no circumstances: Under no circumstances should you delete the files. = ممنوع نهائي تمسح الملفات.
- Not until: Not until I saw the results did I believe it.
- Only after / Only when: Only after checking the data did we submit the report.

## القاعدة
التعبير + الفعل المساعد + الفاعل + باقي الجملة.
- لو مفيش فعل مساعد، بنعمل do/does/did: Rarely does he come late.
- في الماضي: Hardly had I finished.

## التأكيد بـ so/such
- So difficult was the exam that half the students failed. = كان الامتحان صعب لدرجة إن نص الطلبة سقطوا.
- Such was his anger that nobody spoke.

> المستوى ده بيفرق جدًا في الامتحانات الرسمية (IELTS, Cambridge) وفي الخطابات الرسمية: القلب علامة مستوى متقدم.'''),

 dict(id='les-en-c1-cleft', sort=2, minutes=13,
      title='جمل التقسيم (Cleft Sentences): التركيز على جزء واحد',
      summary='It was John who fixed it / What I need is time: إزاي تركّز الضوء على حاجة واحدة في الجملة.',
      content='''## إيه الجملة المقسومة؟
بنقسم الجملة عشان نركّز على عنصر واحد فيها. الجملة العادية: John fixed the device yesterday.
عايزين نركّز على مين؟ على إيه؟ على إمتى؟

## It-cleft
It + be + العنصر المركّز + who/that + الباقي:
- It was John who fixed the device. = جون هو اللي صلح الجهاز (مش حد تاني).
- It is the accuracy that matters. = الدقة هي المهمة.
- It was yesterday that he fixed it. = المبارح هو وقت ما صلحه.

## Wh-cleft (بـ what)
What + جملة + be + المركّز:
- What I need is more time. = اللي محتاجه هو وقت أكتر.
- What impressed me was his honesty. = اللي أعجبني كان صدقه.
- What we did was (to) recalibrate the instrument.

## All/the thing + that
- All I want is a fair chance. = كل اللي عايزه فرصة عادلة.
- The thing that annoys me is the noise.

## The reason why / The place where / The day when
- The reason why I called is the error in the report.
- The place where we met is now a café.

## ليه بنستخدمها؟
الجملة العادية بتوزع الانتباه، والمقسومة بتحطه في نقطة واحدة. في الكلام والكتابة الرسمية بتدي أسلوب أقوى وأدق.

> فرق الإحساس: John fixed it = خبر عادي. It was John who fixed it = تصحيح أو تأكيد (مش أنا، جون!).'''),

 dict(id='les-en-c1-advanced-cond', sort=3, minutes=13,
      title='تراكيب شرطية متقدمة: but for, were it not, supposing',
      summary='بدائل if الرسمية والمتقدمة اللي بتلاقيها في الامتحانات والنصوص الأدبية.',
      content='''## but for = لولا
- But for your help, I would have failed. = لولا مساعدتك كنت رسبت.
- But for the GPS, we would still be lost.

## were it not for / had it not been for = لولا (أرقى)
- Were it not for your support, I would quit. = لولا دعمك كنت هسيب (حاضر).
- Had it not been for the rain, we would have finished. = لولا المطر كنا خلصنا (ماضي).

## should في الشرط (رسمي جدًا)
بدل if في الرسميات، بقلب should:
- Should you need any help, call me. = لو احتجت أي مساعدة، كلميني.
- Should the device fail, we have a backup.

## supposing / supposing that = افترض إن
- Supposing you won the lottery, what would you do?
- Supposing that the data is wrong, how do we fix it?

## provided/providing (that) وas long as وon condition that
- You may use the lab provided that you book in advance.
- I will lend you the device on condition that you return it Friday.

## even if vs if only
- Even if it rains, we will work. = حتى لو مطرت هنشتغل.
- I will finish if only to prove I can. = هخلص ولو بس عشان أثبت إني أقدر.

## otherwise وor = وإلا
- Hurry up, otherwise we will miss the train.

> الحفظ هنا مش في القاعدة، في التركيبة كاملة: had it not been for = لولا (ماضي)، وwere it not for = لولا (حاضر).'''),

 dict(id='les-en-c1-idioms', sort=4, minutes=13,
      title='التعبيرات الاصطلاحية والتراكيب الثابتة (Idioms & Collocations)',
      summary='الفرق بين إنك تعرف الكلمة وإنك تعرف إزاي بتتستخدم: 15 تركيب ثابت من الشغل والحياة.',
      content='''## ليه التراكيب الثابتة مهمة؟
الإنجليزي الطبيعي مبنيش كلمة كلمة، بيتبني بقطع ثابتة: make a decision مش do a decision. دي اسمها collocations.

## تراكيب مع make وdo
- make: a decision, a mistake, an effort, progress, a suggestion, money
- do: homework, business, research, your best, a favor, the dishes

## تراكيب مع الأفعال الحسية
- take: a break, a risk, a chance, notes, place (يحصل)
- have: a look, a word with someone, an impact
- give: a presentation, a hand (يساعد), advice

## تراكيب في الشغل
- meet a deadline = يلحق التسليم
- run a project = يدير مشروع
- heavy workload = شغل كتير
- job satisfaction = الرضا الوظيفي
- career prospects = فرص الترقي

## Idioms مشهورة
- a piece of cake = سهل جدًا: The exam was a piece of cake.
- hit the books = يذاكر بجد: I have to hit the books tonight.
- break the ice = يكسر حاجز الإحراج.
- the ball is in your court = القرار قرارك دلوقتي.
- burn the midnight oil = يسهر يشتغل/يذاكر.
- get the hang of it = يمسكها/يتقنها: You'll get the hang of it.

## كلمات صحبة كلمات (adjective + noun)
- strong coffee (مش powerful) ، fast car (مش quick) ، heavy rain (مش strong).

> طريقة الحفظ: متكتبش الكلمة لوحدها في دفترك، اكتبها في تركيبتها: not «decision» but «make a decision».'''),

 dict(id='les-en-c1-hedging', sort=5, minutes=12,
      title='لغة التحفظ (Hedging): الكتابة الأكاديمية المتوازنة',
      summary='الفرق بين الجزم المتكبر والرأي العلمي: It would appear that, tends to, arguably.',
      content='''## إيه الـ Hedging؟
في الكتابة الأكاديمية والعلمية، الجزم المطلق علامة ضعف مش قوة. الكاتب المحترف بيظهر ثقة مدروسة:
- ضعيف: This proves that technology is bad.
- أقوى: This suggests that technology may have negative effects.

## أدوات التحفظ
- الأفعال الناقصة: may, might, could — The results may indicate a trend.
- seem/appear: It seems that the data is incomplete.
- suggest/indicate: The figures suggest a decline. (مش prove)
- tend to: Older devices tend to fail more. = الأجهزة القديمة بتميل للعطل أكتر.
- It would appear that = يبدو أن (رسمي).
- arguably = يمكن القول إن: This is arguably the best method.
- generally/usually/often بدل always.
- to some extent / to a certain degree = لحد ما.

## إعادة صياغة جمل متكبرة
- متكبر: All students hate exams.
- متوازن: Many students tend to dislike exams.
- متكبر: Online learning will replace schools.
- متوازن: Online learning may gradually reduce the need for traditional schools.

## التحفظ في إعطاء رأيك
- It could be argued that = ممكن يتقال إن.
- One possible explanation is that = تفسير محتمل هو.
- The evidence points to = الأدلة بتشير لـ.

## ليه ده مهم؟
في البحث العلمي والتقارير الفنية، الجزم الخاطئ بيكلفك مصداقيتك. Hedging مش ضعف، ده احتراف.

> القاعدة: كل ما الادعاء كبر، كل ما محتاج دليل أكبر أو لغة أتحفظ. prove مبتتستخدمش غير للرياضيات.'''),

 dict(id='les-en-c1-formal-writing', sort=6, minutes=15,
      title='الكتابة الرسمية والتقارير: الأسلوب الاسمي',
      summary='سر الكتابة الرسمية: حوّل الأفعال لأسماء، واقطع الضمائر الشخصية.',
      content='''## الأسلوب الاسمي (Nominalization)
الكتابة الرسمية بتحول الأفعال لأسماء، وده بيدي نبرة موضوعية:
- عادي: We analyzed the data and found errors.
- رسمي: The analysis of the data revealed errors. = تحليل البيانات كشف أخطاء.

## تحويلات شهيرة
- decide → decision: They decided ← They made a decision
- investigate → investigation: We investigated ← An investigation was conducted
- increase → increase: Sales increased ← There was an increase in sales
- apply → application ، develop → development ، measure → measurement

## بنية التقرير الرسمي
1. Introduction: الغرض — This report aims to evaluate the new software. = التقرير ده هدفه تقييم البرنامج الجديد.
2. Findings: النتايج — It was found that 30% of the entries were incorrect.
3. Conclusion: الخلاصة — In conclusion, the software meets most requirements.
4. Recommendations: التوصيات — It is recommended that training be provided.

## عبارات ربط رسمية
- Furthermore / Moreover = علاوة على ذلك.
- Nevertheless / Nonetheless = ومع ذلك (رسمي جدًا).
- Consequently / As a consequence = وكنتيجة.
- With regard to / Concerning = فيما يخص.
- In terms of = من حيث.

## حاجات ممنوعة في الرسمي
- الاختصارات: don't ← do not ، can't ← cannot.
- الكلام العامي: a lot of ← a significant number of ، big ← substantial.
- الضمائر الزيادة: I think ← It appears / It could be argued.

## مثال
غير رسمي: We tried the new GPS and it worked great and everybody loved it.
رسمي: The new GPS device was tested over a two-week period. Performance was found to be satisfactory, and user feedback was overwhelmingly positive.

> الاختبار السريع: لو الجملة تصلح تتقال في قهوة، هي مش رسمية. الرسمي بيتقال في اجتماع مجلس إدارة.'''),
]

quizzes = [
 ('quiz-en-c1-inversion', 'les-en-c1-inversion', 'اختبر نفسك: القلب', [
   ('Never ___ such accuracy.', ['have I seen', 'I have seen', 'I saw never', 'did I never see'], 0),
   ('Hardly had I arrived ___ the phone rang.', ['when', 'than', 'then', 'that'], 0),
   ('No sooner had I sat down ___ the meeting started.', ['than', 'when', 'then', 'as'], 0),
   ('Under no circumstances ___ you delete the files.', ['should', 'you should', 'you will', 'do'], 0)]),
 ('quiz-en-c1-cleft', 'les-en-c1-cleft', 'اختبر نفسك: جمل التقسيم', [
   ('___ was John who fixed the device.', ['It', 'What', 'He', 'That'], 0),
   ('What I need ___ more time.', ['is', 'are', 'was been', 'be'], 0),
   ('All I want ___ a fair chance.', ['is', 'are', 'were', 'be'], 0),
   ('الجملة المقسومة بتستخدم عشان:', ['نركّز على عنصر واحد', 'نطوّل الجملة', 'ننفي الكلام', 'نسأل'], 0)]),
 ('quiz-en-c1-advcond', 'les-en-c1-advanced-cond', 'اختبر نفسك: الشرط المتقدم', [
   ('___ your help, I would have failed.', ['But for', 'If', 'Unless', 'Even'], 0),
   ('Had it not been for the rain معناها:', ['لولا المطر (ماضي)', 'لولا المطر (حاضر)', 'بسبب المطر الجاي', 'حتى لو مطرت'], 0),
   ('Should you need help =', ['لو احتجت مساعدة (رسمي)', 'لازم تطلب مساعدة', 'ممنوع المساعدة', 'إن شاء الله تساعد'], 0),
   ('provided that معناها:', ['بشرط إن', 'رغم إن', 'بدون', 'قبل'], 0)]),
 ('quiz-en-c1-idioms', 'les-en-c1-idioms', 'اختبر نفسك: التراكيب', [
   ('التركيب الصح:', ['make a decision', 'do a decision', 'take a decision work', 'make homework'], 0),
   ('meet a deadline معناها:', ['يلحق موعد التسليم', 'يقابل شخص', 'يأجل الشغل', 'يلغي المشروع'], 0),
   ('a piece of cake معناها:', ['سهل جدًا', 'حتة كيك', 'صعب جدًا', 'غالي'], 0),
   ('القهوة الثقيلة بالإنجليزي:', ['strong coffee', 'heavy coffee', 'powerful coffee', 'hard coffee'], 0)]),
 ('quiz-en-c1-hedging', 'les-en-c1-hedging', 'اختبر نفسك: لغة التحفظ', [
   ('الأسلوب الأكاديمي الأفضل:', ['The results may indicate a trend', 'The results prove everything', 'The results are always perfect', 'This is 100% true'], 0),
   ('tend to معناها:', ['بتميل لـ / غالبًا', 'دايمًا', 'أبدًا', 'نادرًا'], 0),
   ('كلمة تحفظ مشهورة:', ['arguably', 'definitely always', '100% sure', 'everybody knows'], 0),
   ('prove بتتستخدم صح في:', ['الرياضيات', 'الرأي', 'الإحصاء العام', 'الكلام اليومي'], 0)]),
 ('quiz-en-c1-formal', 'les-en-c1-formal-writing', 'اختبر نفسك: الكتابة الرسمية', [
   ('الأسلوب الاسمي يعني:', ['تحويل الأفعال لأسماء', 'كتابة أسماء الناس', 'استخدام ضمائر كتير', 'جمل قصيرة جدًا'], 0),
   ('الصيغة الرسمية من «We analyzed the data»:', ['The analysis of the data was conducted', 'We did analyze', 'Analyzing we did', 'Data we analyzed'], 0),
   ('ممنوع في الرسمي:', ["don't و a lot of", 'however', 'furthermore', 'consequently'], 0),
   ('عبارة فتح تقرير مناسبة:', ['This report aims to evaluate...', 'Hey, look at this...', 'I wanna talk about...', 'Guess what...'], 0)]),
]

project = dict(id='proj-en-c1', course_id='course-en-basics', sort=4,
               title='تقرير رسمي 300 كلمة',
               description='اكتب تقرير رسمي بالإنجليزي (حوالي 300 كلمة) عن موضوع تقني أو دراسي تختاره، مثلاً تقييم برنامج بتستخدمه أو تجربة تعلم أونلاين. التزم ببنية التقرير: Introduction بـ This report aims to، فقرة Findings، خاتمة، وتوصيات. استخدم 4 على الأقل من أدوات التحفظ (may, suggest, tend to, arguably) و3 تحويلات اسمية (decision, analysis, development...).')

module = dict(id='mod-en-c1', sort=5, title='مستوى C1: أسلوب المتقدمين',
              lessons=[{k: l[k] for k in ('id','title','summary','minutes','sort','content')} for l in lessons])

en['modules'].append(module)

for qid, lid, title, qs in quizzes:
    c['quizzes'].append(dict(id=qid, lesson_id=lid, title=title, questions=[
        dict(id=qid + '-' + str(i+1), question=t, options=o, correct_index=ci, sort=i+1)
        for i, (t, o, ci) in enumerate(qs)]))
c['projects'].append(project)

json.dump(c, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('C1 added. EN modules:', [(m['id'], len(m['lessons'])) for m in en['modules']])
print('totals: lessons', sum(len(m['lessons']) for a in c['academies'] for co in a['courses'] for m in co['modules']),
      'quizzes', len(c['quizzes']), 'projects', len(c['projects']))
