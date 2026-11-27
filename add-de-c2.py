import json

PATH = 'src/lib/content.json'
c = json.load(open(PATH))
lang = [a for a in c['academies'] if a['id'] == 'acad-lang'][0]
de = [co for co in lang['courses'] if co['id'] == 'course-de-basics'][0]

lessons = [
 dict(id='les-de-c2-modalpartikeln', sort=1, minutes=15,
      title='كلمات النبرة (Modalpartikeln): روح اللغة الألمانية',
      summary='doch وja وmal وeben وhalt وschon وwohl: الكلمات الصغيرة اللي بتفرّق الأجنبي عن الألماني.',
      content='''## إيه الـ Modalpartikeln؟
كلمات صغيرة مبتتترجمش حرفي، بس بتدي الجملة نبرتها: تعجب، تسليم بالأمر الواقع، تهوين، توكيد. من غيرها كلامك صح بس «آلي».

## doch
- للإلحاح: Komm doch mit! = تعالى معانا بقى!
- للاعتراض الناعم: Das ist doch klar! = ده واضح أصلًا!
- جواب على نفي: "Kommst du nicht?" — "Doch!" = «مش جاي؟» — «لا جاي!»

## ja
- لتأكيد معلومة معروفة للطرفين: Das ist ja klar. = ده معروف طبعًا.
- للتحذير المهذب: Sei ja vorsichtig! = خلي بالك بقى!

## mal
- لتهوين الطلب: Komm mal her! = تعالى هنا كده.
- Schau mal! = بص كده!
- بيخلي الأمر ودود مش جاف.

## eben / halt
- التسليم بالأمر الواقع: Das ist eben so. = كده هو كده، مفيش حل.
- Da kann man halt nichts machen. = مفيش حاجة في إيدنا نعملها.

## schon
- للطمأنة: Das wird schon klappen. = هتمشي متقلقش.
- للإجابة على شك: Das schaffst du schon! = هتقدر عليها متشكش في نفسك!

## wohl
- للتخمين: Er wird wohl krank sein. = غالبًا تعبان.
- Ironie: Du bist wohl verrückt? = انت مجنون ولا إيه؟

## denn في السؤال
- بتخلي السؤال فضولي مش تحقيقي: Was ist denn los? = إيه اللي حاصل يعني؟
- Wie geht es dir denn? = عامل إيه بقى؟

## أمثلة مركبة
- Das ist ja doch nicht so schlimm! = الموضوع مش وحش قوي أصلًا!
- Halt einfach mal kurz an! = وقّف كده لحظة بس!

> دي بتتحفظ بالسماع مش بالقواعد. اسمع بودكاست ألماني وركّز على الكلمات دي؛ هتبدأ تحس بالنبرة قبل ما تفهم القاعدة.'''),

 dict(id='les-de-c2-idiomatik', sort=2, minutes=13,
      title='التعبيرات الاصطلاحية والأمثال الألمانية',
      summary='Da steppt der Bär وTomaten auf den Augen: الأمثال اللي بتلاقيها في الشغل والشارع.',
      content='''## أمثال مشهورة
- Da steppt der Bär! = الدب بيرقص: حفلة/موقف جامد جدًا.
- Ich verstehe nur Bahnhof. = بفهم «محطة» بس: مفهمتش ولا كلمة.
- Tomaten auf den Augen haben = عنده طماطم على عينيه: مش شايف الحاجة الواضحة.
- Die Katze im Sack kaufen = يشتري قطة في شنطة: يشتري حاجة من غير ما يشوفها.
- Jemandem die Daumen drücken = يضغط إصابعه لحد: يدعيله بالتوفيق.
- Alles in Butter = كل حاجة في زبدة: كل حاجة تمام.
- Schwein haben = عنده خنزير: محظوظ.
- Ins kalte Wasser springen = ينط في المية الساقعة: يدخل تحدي جديد من غير تجهيز.
- Auf dem Schlauch stehen = واقف على الخرطوم: مخه واقف، مش فاهم دلوقتي.
- Etwas durch die Blume sagen = يقول حاجة من خلال الوردة: يقولها غير مباشر.
- Die Nase voll haben = مناخيره مليانة: زهق خلاص.
- Um den heißen Brei herumreden = يلف حوالين العصيدة السخنة: يلف ويدور من غير ما يوصل للموضوع.

## تراكيب ثابتة رسمية
- aus dem Stegreif = ارتجالًا (من غير تحضير): eine Rede aus dem Stegreif halten.
- im Großen und Ganzen = بشكل عام.
- mit der Zeit = مع الوقت.
- auf lange Sicht = على المدى الطويل.

## أمثال حكمية
- Übung macht den Meister. = التمرين بيعمل الأستاذ (الممارسة بتصنع الإتقان).
- Aller Anfang ist schwer. = كل بداية صعبة.
- Ohne Fleiß kein Preis. = من غير اجتهاد مفيش جايزة.
- Reden ist Silber, Schweigen ist Gold. = الكلام فضة والسكوت دهب.

> في النقاش، مثل واحد في مكانه الصح بيعمل إبهار أكتر من صفحة قواعد. Übung macht den Meister دي بتتقال كتير جدًا لما حد يشتكي إن الألماني صعب.'''),

 dict(id='les-de-c2-feinheiten', sort=3, minutes=14,
      title='دقائق القواعد: es والماضي المضاعف والضمائر المركبة',
      summary='آخر تلات تلال في القواعد الألمانية: التراكيب اللي حتى المتقدمين بيتلخبطوا فيها.',
      content='''## التراكيب بـ es
- es + فعل للعموميات: Es wird viel diskutiert. = فيه نقاش كتير (مجهول عام).
- es gibt + Akkusativ للوجود: Es gibt viele Gründe dafür. = فيه أسباب كتير لده.
- es als موضوع شكلي: Es freut mich, Sie kennenzulernen. = يسعدني أتعرف بحضرتك.
- es mit المفعول: Ich habe es eilig. = أنا مستعجل.

## الماضي المضاعف (Doppeltes Perfekt)
للتأكيد على إن حاجة خلصت خالص قبل حاجة تانية:
- Ich habe das gesagt gehabt, bevor er ging. = كنت قلت ده قبل ما يمشي.
- Nachdem er gegessen hatte, ging er. / Nachdem er gegessen gehabt hatte...
- ملحوظة: Plusquamperfekt العادي (hatte gegessen) هو الرسمي، والمضاعف أسلوب تداولي بيظهر في الكلام.

## الضمائر المركبة (Pronominaladverbien)
بدل حرف جر + ضمير للحاجات:
- darauf = على كده/عليه: Ich warte darauf. = مستني ده.
- damit = بكده/معاه: Was machst du damit? = بتعمل إيه بالحاجة دي؟
- davon = منه: Ich habe genug davon. = كفاية كده.
- daran = عليه/فيه: Er arbeitet daran. = شغال عليه.
- في السؤال بـ wo(r): Worauf wartest du? = مستني إيه؟ / Womit schreibst du? = بتكتب بإيه؟

## Genitiv النهارده
- في الكتابة: des Vaters ، die Meinung des Chefs.
- في الكلام: von + Dativ بيسود: das Auto von meinem Bruder (بدل das Auto meines Bruders).
- لكن بعد trotz/wegen/während الرسمي لسه Genitiv: wegen des Wetters.

> القاعدة العملية: اكتب Genitiv في الرسمي، اتكلم von + Dativ في الشارع، واحفظ darauf/damit/davon ككلمات مستقلة.'''),

 dict(id='les-de-c2-rhetorik', sort=4, minutes=14,
      title='البلاغة والحجة: المناظرة على مستوى C2',
      summary='zugeben وeinwenden وentgegnen: إزاي تكسب نقاش بالألماني من غير ما تخسر الاحترام.',
      content='''## فن الاعتراف التكتيكي (Konzessiv)
اعترف بنقطة الخصم قبل ما ترد، ده بيقوّي موقفك:
- Zugegeben, die Kosten sind hoch. Dennoch lohnt sich die Investition. = معترف إن التكاليف عالية، بس الاستثمار يستاهل.
- Es ist wahr, dass ... Es ist aber auch wahr, dass ... = صحيح إن... بس صحيح برضه إن...
- Mag sein, dass ... Doch ... = ممكن يكون صح إن... بس...

## الاعتراض الراقي (Einwand)
- Dagegen lässt sich einwenden, dass ... = ممكن يتعترض على ده بإن...
- Dieser Argumentation ist entgegenzuhalten, dass ... = لازم يرد على الحجة دي بإن...
- Hier wird übersehen, dass ... = هنا بيتم تجاهل إن...

## الرد المباشر (Entgegnung)
- Darauf möchte ich Folgendes entgegnen: ... = عايز أرد على ده بالآتي
- Das greift zu kurz. = ده تبسيط مخل.
- Hier vermischen sich zwei Dinge. = هنا فيه خلط بين حاجتين.

## التصعيد البلاغي
- Nicht nur ..., sondern vor allem ... = مش بس... لكن بالذات...
- Es geht nicht um ..., sondern um ... = الموضوع مش... الموضوع هو...
- Erst ..., dann ..., und schließlich ... = أول... ثم... وأخيرًا...

## التحفظ الذكي
- Soweit ich das beurteilen kann, ... = على قد ما أقدر أقيّم
- Unter der Voraussetzung, dass ..., stimme ich zu. = بشرط إن... أوافق.
- Ich würde das differenzierter sehen. = أنا شايف الموضوع بتفاصيل أكتر.

## الختام الإقناعي
- Unterm Strich bleibt festzuhalten: ... = في المحصلة الأخيرة...
- Wer ... will, muss auch ... in Kauf nehmen. = اللي عايز كذا لازم يستحمل كذا.

> الحجة القوية في الثقافة الألمانية = منطق مرتب + أدلة + اعتراف بالنقاط الصح للطرف التاني. الصوت العالي بيضعف موقفك مش بيقويه.'''),

 dict(id='les-de-c2-literatur', sort=5, minutes=13,
      title='قراءة النصوص الراقية والأدبية',
      summary='استراتيجيات قراءة النصوص الصعبة: اللغة الأدبية والصحفية العالية زي Die Zeit.',
      content='''## اللي بيخلي النص الأدبي صعب
- جمل طويلة متشابكة (Schachtelsätze) ممكن توصل 5 أسطر.
- مفردات راقية نادرة (gehobener Wortschatz).
- زمن Präteritum هو الأساسي (زمن السرد).
- Konjunktiv I للكلام المنقول.
- تشبيهات وصور لغوية.

## استراتيجية تفكيك الجملة الطويلة
1. دور على الفعل المصرف الأول (دايمًا تاني عنصر في الرئيسية).
2. حدد بدايات الجمل التابعة بعلاماتها: dass, weil, die/der/das, obwohl.
3. افصل كل جملة تابعة وافهمها لوحدها.
4. ارجع اربطهم ببعض.

## مثال تفكيك
«Der Mann, der, obwohl er müde war, weil er die ganze Nacht gearbeitet hatte, trotzdem pünktlich kam, wurde gelobt.»
- الرئيسية: Der Mann ... wurde gelobt. (الراجل اتمدح)
- واصف: der ... pünktlich kam (اللي جاي في معاده)
- متداخلتين: obwohl er müde war (رغم إنه كان تعبان) + weil er ... gearbeitet hatte (لأنه اشتغل طول الليل)

## مفردات راقية شائعة في الصحافة
- die Herausforderung = التحدي ، der Aufschwung = الازدهار ، die Eindämmung = الاحتواء ، das Vorhaben = المشروع/النيّة ، gewährleisten = يضمن ، beeinträchtigen = يعيق/يضر ، nachhaltig = مستدام ، umstritten = مثير للجدل.

## أين تتدرب؟
صحف راقية مجانية أونلاين: Deutsche Welle (Langsam gesprochene Nachrichten للبداية)، بعدين Die Zeit وFAZ للمقالات الرأي.

> متترددش تقرا الجملة مرتين. حتى الألمان نفسهم بيعيدوا قراية الجمل المتشابكة. السر في التفكيك مش في سرعة القراءة.'''),

 dict(id='les-de-c2-meisterschaft', sort=6, minutes=14,
      title='الإتقان الكامل: التفاوض الحر وخطة الاستمرار',
      summary='آخر درس: إزاي تفاوض وتقدّم بحرية كاملة، وإزاي تحافظ على مستواك بعد ما تخلص.',
      content='''## التفاوض الحر (Verhandlung)
- الافتتاح الاستراتيجي: Wir haben uns einige Gedanken gemacht und möchten folgenden Vorschlag unterbreiten. = جهزنا اقتراح وعايزين نعرضه.
- العرض المشروط: Wir wären bereit, ..., wenn Sie ... = هنكون مستعدين... لو حضرتكم...
- المرونة المحسوبة: Da können wir Ihnen entgegenkommen. = ممكن نلاقيك في النقطة دي.
- الرفض اللي بيفتح باب: In dieser Form können wir das leider nicht akzeptieren, aber wir könnten über ... sprechen. = بالشكل ده مش هنقدر نوافق، بس ممكن نتكلم في...
- التثبيت: Fassen wir zusammen: ... = نلخص: ...

## الرد على الضغط
- Das muss ich intern abstimmen. = لازم أراجع ده جوه الفريق الأول.
- Zu diesem Preis kann ich heute keine Entscheidung treffen.
- Lassen Sie uns bei den Fakten bleiben. = نفضل في إطار الحقائق.

## عرض بدون ورقة (freies Sprechen)
- نقاط رئيسية على كارت مش نص كامل.
- جمل ربط محفوظة للتنقل: Kommen wir nun zum zweiten Punkt. / Damit bin ich beim nächsten Thema.
- لو نسيت: Wie soll ich es ausdrücken ... (وقت للتفكير مش فشل).

## خطة الاستمرار بعد الكورس
المستوى بيضيع لو وقفت. القاعدة: ساعة تعرض يومي على الأقل:
- قراءة: مقال رأي واحد في Die Zeit أو FAZ أسبوعيًا بالتفكيك اللي اتعلمناه.
- سماع: بودكاست ألماني يومي (langsam أولًا، بعدين سرعة طبيعية).
- كتابة: يوميات 5 جمل بالألماني، وركز على تركيب جديد كل يوم.
- كلام: شريك محادثة أونلاين (تطبيقات التبادل اللغوي) مرة أسبوعيًا على الأقل.

## علامات إنك وصلت C2 فعلًا
- بتفكر بالألماني من غير ترجمة.
- بتفهم المزح والسخرية مش بس المعنى الحرفي.
- بتعرف تغيّر سجلك حسب الموقف من غير تفكير.
- بتفكك أي جملة مهما طولت.

> مشروع المستوى ده هو الاختبار الحقيقي: 5 دقايق عرض مسجل. لو قدرت، يبقى رحلة A1 لـ C2 خلصت فعلًا.'''),
]

quizzes = [
 ('quiz-de-c2-modalpart', 'les-de-c2-modalpartikeln', 'اختبر نفسك: كلمات النبرة', [
   ('Komm mal her! كلمة mal هنا بتعمل إيه؟', ['بتهوّن الطلب وتخليه ودود', 'بتغير المعنى', 'بتوضح الزمن', 'مفيش ليها دور'], 0),
   ('Das ist eben so معناها:', ['كده هو كده (تسليم بالواقع)', 'ده صح تمامًا', 'ده غلط', 'ده مؤقت'], 0),
   ('"Kommst du nicht?" — "___!" (لا، أنا جاي)', ['Doch', 'Ja', 'Nein', 'Mal'], 0),
   ('Das wird schon klappen معناها:', ['هتمشي متقلقش (طمأنة)', 'خلاص فشلت', 'لازم تفشل', 'سؤال'], 0)]),
 ('quiz-de-c2-idiom', 'les-de-c2-idiomatik', 'اختبر نفسك: الأمثال', [
   ('Ich verstehe nur Bahnhof معناها:', ['مفهمتش ولا كلمة', 'أنا في المحطة', 'أنا مسافر', 'أنا تائه'], 0),
   ('Die Daumen drücken معناها:', ['يدعي بالتوفيق', 'يضغط على حد', 'يعاقب', 'يساعد بالشغل'], 0),
   ('Übung macht den Meister معناها:', ['الممارسة بتصنع الإتقان', 'المعلم بيتمرن', 'التمرين صعب', 'الأستاذ بيعمل تمرين'], 0),
   ('Um den heißen Brei herumreden معناها:', ['يلف ويدور من غير ما يوصل للموضوع', 'يتكلم عن الأكل', 'يتكلم بسرعة', 'يسكت'], 0)]),
 ('quiz-de-c2-fein', 'les-de-c2-feinheiten', 'اختبر نفسك: دقائق القواعد', [
   ('Ich warte darauf معناها:', ['مستني ده/كده', 'مستني عليه', 'مستني فيه', 'مستني بيه'], 0),
   ('Worauf wartest du? معناها:', ['مستني إيه؟', 'فين بتستنى؟', 'ليه بتستنى؟', 'مين بيستنى؟'], 0),
   ('في الكلام اليومي بدل Genitiv:', ['von + Dativ', 'mit + Akkusativ', 'für + Genitiv', 'ohne + Dativ'], 0),
   ('Es gibt بتاخد:', ['Akkusativ', 'Dativ', 'Genitiv', 'Nominativ'], 0)]),
 ('quiz-de-c2-rhetorik', 'les-de-c2-rhetorik', 'اختبر نفسك: البلاغة', [
   ('Zugegeben, die Kosten sind hoch. Dennoch... أسلوبه:', ['اعتراف تكتيكي قبل الرد', 'رفض كامل', 'اتفاق كامل', 'سؤال'], 0),
   ('Das greift zu kurz معناها:', ['ده تبسيط مخل', 'ده قصير', 'ده طويل', 'ده صح'], 0),
   ('Hier wird übersehen, dass ... معناها:', ['هنا بيتم تجاهل إن', 'هنا بيتم تأكيد إن', 'هنا شفنا', 'هنا سمعنا'], 0),
   ('في الثقافة الألمانية الحجة القوية =', ['منطق + أدلة + اعتراف بنقاط الخصم الصح', 'صوت عالي', 'كلام كتير', 'مقاطعة'], 0)]),
 ('quiz-de-c2-literatur', 'les-de-c2-literatur', 'اختبر نفسك: قراءة النصوص الصعبة', [
   ('أول خطوة في تفكيك جملة طويلة:', ['دور على الفعل المصرف في الرئيسية', 'ترجم كل كلمة', 'اقرأ من الآخر', 'عد الكلمات'], 0),
   ('زمن السرد الأدبي الأساسي:', ['Präteritum', 'Perfekt', 'Futur', 'Konjunktiv II'], 0),
   ('die Herausforderung معناها:', ['التحدي', 'الفرصة', 'المشكلة بس', 'الحل'], 0),
   ('نصيحة قراءة النصوص الأدبية:', ['التفكيك أهم من السرعة', 'اقرأ مرة واحدة بسرعة', 'تجاهل الجمل التابعة', 'احفظ القاموس'], 0)]),
 ('quiz-de-c2-meister', 'les-de-c2-meisterschaft', 'اختبر نفسك: الإتقان', [
   ('Das muss ich intern abstimmen بتستخدم لـ:', ['كسب وقت للمراجعة', 'الموافقة الفورية', 'الرفض النهائي', 'إنهاء الاجتماع'], 0),
   ('Da können wir Ihnen entgegenkommen معناها:', ['ممكن نلاقيك في النقطة دي', 'مش هنلاقيك', 'هنروح لبيتك', 'هنرفض'], 0),
   ('خطة الحفاظ على المستوى:', ['ساعة تعرض يومي: قراءة وسماع وكتابة وكلام', 'مذاكرة في الامتحانات بس', 'مفيش حاجة بعد C2', 'قراءة القواعد بس'], 0),
   ('علامة الوصول الفعلي لـ C2:', ['بتفكر بالألماني من غير ترجمة', 'حفظت القاموس', 'بتقرأ بسرعة بس', 'بتعرف الأبجدية'], 0)]),
]

project = dict(id='proj-de-c2', course_id='course-de-basics', sort=5,
               title='عرض ألماني مسجل 5 دقايق + نص بثلاثة سجلات',
               description='مهمتا الختام: (1) سجّل صوتك أو فيديو 5 دقايق بتقدّم فيه موضوع بالألماني من غير قراءة من ورقة: افتتاحية (Mein Vortrag gliedert sich in drei Teile)، تنقلات، وختام (Abschließend möchte ich betonen). اسمع التسجيل وقيّم: النبرة، كلمات الربط، ثقة الصوت. سجّل مرة تانية. (2) اكتب نفس الفقرة القصيرة بثلاثة سجلات: رسالة لصديق (mit mal/doch/halt)، إيميل عمل معياري، وفقرة رسمية عالية (gehoben) بالتراكيب الوظيفية. قارن التلاتة واكتب سطرين عن الفروق.')

module = dict(id='mod-de-c2', sort=6, title='مستوى C2: الإتقان الكامل',
              lessons=[{k: l[k] for k in ('id','title','summary','minutes','sort','content')} for l in lessons])

de['modules'].append(module)
de['level'] = 'A1 - C2'

for qid, lid, title, qs in quizzes:
    c['quizzes'].append(dict(id=qid, lesson_id=lid, title=title, questions=[
        dict(id=qid + '-' + str(i+1), question=t, options=o, correct_index=ci, sort=i+1)
        for i, (t, o, ci) in enumerate(qs)]))
c['projects'].append(project)

json.dump(c, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('DE C2 added. DE modules:', [(m['id'], len(m['lessons'])) for m in de['modules']])
print('DE lessons:', sum(len(m['lessons']) for m in de['modules']))
print('totals: lessons', sum(len(m['lessons']) for a in c['academies'] for co in a['courses'] for m in co['modules']),
      'quizzes', len(c['quizzes']), 'projects', len(c['projects']))
