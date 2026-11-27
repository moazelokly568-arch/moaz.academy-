import json

PATH = 'src/lib/content.json'
c = json.load(open(PATH))
lang = [a for a in c['academies'] if a['id'] == 'acad-lang'][0]
de = [co for co in lang['courses'] if co['id'] == 'course-de-basics'][0]

lessons = [
 dict(id='les-de-b1-praeteritum', sort=1, minutes=14,
      title='الماضي الرسمي Präteritum: war و hatte',
      summary='زمن الكتابة والقصص: تصريف sein وhaben والأفعال الناقصة في الماضي.',
      content='''## إمتى نستخدم Präteritum؟
في الكتابة والقصص والتقارير، وفي الكلام اليومي مع sein وhaben والأفعال الناقصة (لأنها أسهل من Perfekt).
- Ich war gestern im Büro. = كنت في المكتب المبارح.
- Er hatte keine Zeit. = مكانش عنده وقت.

## sein في الماضي
ich war ، du warst ، er/sie/es war ، wir waren ، ihr wart ، sie/Sie waren.

## haben في الماضي
ich hatte ، du hattest ، er hatte ، wir hatten ، ihr hattet ، sie hatten.

## الأفعال الناقصة في الماضي
- können → konnte: Ich konnte nicht kommen. = مقدرتش أجي.
- müssen → musste: Er musste arbeiten. = كان لازم يشتغل.
- dürfen → durfte ، sollen → sollte ، wollen → wollte ، mögen → mochte.
- ملحوظة: بتفضل في آخر الجملة تاني، والفعل الرئيسي مصدر في الآخر: Ich musste gestern lange arbeiten.

## الأفعال العادية
بنضيف -te للجذع: machen → machte ، arbeiten → arbeitete (مع e زيادة للنطق) ، lernen → lernte.
- ich machte ، du machtest ، er machte ، wir machten ، ihr machtet ، sie machten.

## الشاذة المهمة
gehen → ging ، kommen → kam ، sehen → sah ، geben → gab ، sprechen → sprach ، finden → fand.

## Perfekt vs Präteritum
الكلام اليومي: Perfekt. الكتابة والقصص: Präteritum. sein/haben/modals: Präteritum حتى في الكلام.
- كلام: Ich habe ihn gestern gesehen. / كتابة: Ich sah ihn gestern.

> ابدأ بحفظ war وhatte وkonnte وmusste؛ دول بيغطوا 80% من استخدام الزمن ده في الحقيقة.'''),

 dict(id='les-de-b1-dativ', sort=2, minutes=15,
      title='حالة Dativ: أصعب جزء في الألماني',
      summary='متى der تبقى dem وdie تبقى der: حالة المفعول غير المباشر كاملة.',
      content='''## إيه الـ Dativ؟
حالة المفعول غير المباشر: اللي بيتعمله الحاجة أو بيتقاله الكلام.
- Ich gebe dem Mann das Buch. = بدّي الراجل الكتاب. (الكتاب Akkusativ، الراجل Dativ)

## تغيير الأدوات
- der → dem ، die → der ، das → dem ، الجمع → den + n على الاسم: den Kindern.
- ein → einem (مذكر/محايد) ، einer (مؤنث).
- mein → meinem/meiner بنفس النظام.

## أفعال بتاخد Dativ دايمًا
- helfen (يساعد): Ich helfe dir.
- danken (يشكر): Ich danke Ihnen.
- gefallen (يعجب): Der Film gefällt mir. = الفيلم عجبني.
- gehören (يخص): Das gehört meinem Bruder.
- antworten (يرد على شخص): Er antwortet mir nicht.
- gratulieren (يهنئ) ، schmecken (يطعمه حلو) ، passen (يناسب).

## حروف الجر Dativ دايمًا
aus, bei, mit, nach, seit, von, zu, gegenüber.
- Ich komme aus Ägypten. = أنا من مصر.
- Er arbeitet bei Siemens. = بيشتغل في سيمنس.
- Nach der Arbeit gehe ich nach Hause. = بعد الشغل بروح البيت.
- Seit einem Jahr lerne ich Deutsch. = بذاكر ألماني من سنة.

## حروف الجر الثنائية (Wechselpräpositionen)
in, an, auf, über, unter, vor, hinter, neben, zwischen:
- مكان ثابت (wo?) = Dativ: Das Buch liegt auf dem Tisch.
- حركة لمكان (wohin?) = Akkusativ: Ich lege das Buch auf den Tisch.

> الاختبار السريع: اسأل وين؟ (wo) = Dativ. اسأل لفين؟ (wohin) = Akkusativ.'''),

 dict(id='les-de-b1-nebensaetze', sort=3, minutes=14,
      title='الجمل التابعة: weil وdass وwenn',
      summary='القاعدة الذهبية: الفعل بينزل آخر الجملة. أهم مهارة في المستوى المتوسط كله.',
      content='''## القاعدة الذهبية
في الجملة التابعة (Nebensatz) الفعل المصرف بينزل آخر الجملة خالص:
- رئيسية: Ich lerne Deutsch. (الفعل تاني)
- تابعة: ..., weil ich Deutsch lerne. (الفعل في الآخر)

## weil = لأن
- Ich bleibe zu Hause, weil ich krank bin. = قاعد في البيت لأني تعبان.
- Weil das Wetter schlecht war, sind wir zu Hause geblieben.
- لو الجملة التابعة الأول، الفعل الرئيسي بييجي بعدها مباشرة (الفعل تاني في الجملة كلها).

## dass = إن
- Ich weiß, dass du müde bist. = عارف إنك تعبان.
- Er sagt, dass er morgen kommt.
- Ich hoffe, dass du die Prüfung bestehst. = أتمنى إنك تنجح في الامتحان.

## wenn = لو/لما
- للمستقبل والشرط: Wenn ich Zeit habe, besuche ich dich. = لو عندي وقت هزورك.
- للعادة في الماضي: Wenn ich krank war, blieb ich im Bett. = لما كنت أتعب كنت أفضل في السرير.
- als للماضي المرة الواحدة: Als ich ein Kind war, wohnten wir in Kairo.

## ob = هل (سؤال غير مباشر)
- Ich weiß nicht, ob er kommt. = مش عارف هل هو جاي ولا لأ.
- Kannst du mir sagen, ob der Kurs heute ist?

## أمثلة للتدريب
حوّل: «Ich lerne Deutsch. Ich will in Deutschland arbeiten.»
- Ich lerne Deutsch, weil ich in Deutschland arbeiten will.
- لاحظ: will راحت الآخر.

> أشهر غلطة للمبتدئين: نسيان نقل الفعل للآخر. اكتب الجملة، وقبل ما تسلمها اسأل: فين الفعل في الجزء التاني؟'''),

 dict(id='les-de-b1-relativ', sort=4, minutes=13,
      title='جمل الوصل Relativsätze',
      summary='Der Mann, der... / Das Buch, das...: إزاي توصف اسم بجملة كاملة.',
      content='''## الفكرة
زي who/which في الإنجليزي، بس هنا الأداة بتتبع جنس الاسم وحالته، والفعل بينزل الآخر.
- Der Mann, der dort arbeitet, ist Ingenieur. = الراجل اللي بيشتغل هناك مهندس.
- Das Buch, das ich lese, ist spannend. = الكتاب اللي بقراه شيق.

## الأدوات حسب الجنس والحالة
- Nominativ: der (مذكر)، die (مؤنث/جمع)، das (محايد).
- Akkusativ: den (مذكر)، die (مؤنث/جمع)، das (محايد).
- Dativ: dem (مذكر/محايد)، der (مؤنث)، denen (جمع).

## أمثلة بالحالات
- Nominativ: Die Frau, die nebenan wohnt, ist Ärztin.
- Akkusativ: Der Kurs, den ich besuche, ist teuer. = الكورس اللي بحضره غالي.
- Dativ: Der Freund, mit dem ich lerne, kommt aus Syrien. = الصديق اللي بذاكر معاه من سوريا.
- مع حرف جر: Das Haus, in dem ich wohne, ist alt.

## الجمع
- Die Bücher, die ich gekauft habe, waren billig.
- Dativ جمع: Die Leute, mit denen ich arbeite, sind nett.

## القاعدة الثابتة
1. الجملة الوصفية بين فاصلتين. 2. الفعل في الآخر. 3. الأداة بتتبع جنس الاسم الموصوف وحالته جوه الجملة الوصفية.

## تمرين
«Das ist der Kurs. Ich besuche den Kurs.» ← Das ist der Kurs, den ich besuche.

> اختار الأداة بسؤالين: الاسم اللي قبليها جنسه إيه؟ ودورها جوه جملة الوصل إيه (فاعل/مفعول/Dativ)؟'''),

 dict(id='les-de-b1-konjunktiv2', sort=5, minutes=14,
      title='Konjunktiv II: عالم "لو" و"يا ريت"',
      summary='التمني والنصيحة والطلب المهذب جدًا: würde, hätte, wäre, könnte.',
      content='''## الاستخدام الأساسي: würde + مصدر
للتخيل والتمني: لو حصل كذا، كان حصل كذا.
- Ich würde gern nach Deutschland reisen. = ودّي أسافر ألمانيا.
- Wenn ich Zeit hätte, würde ich mehr lernen. = لو كان عندي وقت، كنت هذاكر أكتر.

## hätte وwäre
- hätte = كان يكون عند: Wenn ich Geld hätte, würde ich ein Auto kaufen.
- wäre = كان يكون: Wenn ich du wäre, würde ich mehr üben. = لو كنت مكانك، كنت هتمرن أكتر.
- Wäre ich reich, wäre ich glücklich.

## النصيحة بـ solltest/sollte
- Du solltest mehr schlafen. = الأفضل تنام أكتر.
- An deiner Stelle würde ich den Kurs wiederholen. = لو كنت مكانك كنت هعيد الكورس.

## الطلب المهذب جدًا
- Könnten Sie mir bitte helfen? = ممكن لو سمحت تساعدني؟
- Ich hätte gern einen Termin. = عايز ميعاد لو سمحت.
- Würden Sie bitte das Fenster öffnen?
- Dürfte ich Sie etwas fragen?

## في الماضي: hätte + participle
- Ich hätte das gewusst! = كان المفروض أعرف ده!
- Wenn du früher gekommen wärst, hätten wir alles geschafft. = لو كنت جيت بدري كنا خلصنا كل حاجة.

## الأفعال الناقصة في Konjunktiv II
könnte (كان يقدر)، müsste (كان لازم)، dürfte (كان يجوز)، sollte (يفترض).
- Ich müsste eigentlich lernen. = المفروض أذاكر بصراحة.

> Könnten Sie bitte...؟ احفظها كقالب واحد؛ دي أهم جملة مهذبة هتحتاجها في ألمانيا كل يوم.'''),

 dict(id='les-de-b1-passiv', sort=6, minutes=13,
      title='المبني للمجهول Passiv',
      summary='Das Haus wird gebaut: الفعل بيتعمل، مش مهم مين بيعمله.',
      content='''## التكوين
werden + التصريف التالت (Partizip II) في آخر الجملة.
- Das Haus wird gebaut. = البيت بيتبني.
- Die Straße wird repariert. = الشارع بيتصلح.
- Deutsch wird hier gesprochen. = الألماني بيتتكلم هنا.

## تصريف werden في الحاضر
ich werde ، du wirst ، er wird ، wir werden ، ihr werdet ، sie werden.
- Das Formular wird ausgefüllt. = الاستمارة بتتمتلئ.

## في الماضي
- Präteritum: wurde/wurden + participle: Das Haus wurde 1990 gebaut. = البيت اتبنى سنة 1990.
- Perfekt: ist/sind + participle + worden: Das Haus ist gebaut worden.

## مع الأفعال الناقصة
الفعل الناقص في مكانه + participle + werden في الآخر:
- Das muss gemacht werden. = ده لازم يتعمل.
- Das kann nicht geändert werden. = ده مينفعش يتغير.
- Die Arbeit soll bis Freitag beendet werden.

## مين عمل؟ von + Dativ
- Der Brief wurde von dem Chef unterschrieben. = الخطاب وقّعه المدير.
- Die Brücke wird von einer deutschen Firma gebaut.

## Passiv بدون فاعل واضح
- Hier wird gearbeitet. = هنا شغالين (حرفيًا: هنا بيتشتغل).
- Es wird viel gelacht. = فيه ضحك كتير.

## الفرق عن الإنجليزي
نفس الفكرة بالظبط (to be + participle = werden + participle)، بس werden بيتصرف والـ participle ثابت في الآخر.

> افتكر: werden للمجهول معناها "بيتعمل" مش "هيكون". Das wird gemacht = ده بيتعمل (دلوقتي).'''),
]

quizzes = [
 ('quiz-de-b1-praeteritum', 'les-de-b1-praeteritum', 'اختبر نفسك: Präteritum', [
   ('«كنت في المكتب المبارح» بالألماني:', ['Ich war gestern im Büro', 'Ich bin gestern im Büro', 'Ich hatte gestern im Büro', 'Ich werde gestern im Büro'], 0),
   ('الماضي من können هو:', ['konnte', 'könnte', 'gekonnt', 'kann'], 0),
   ('ich ___ keine Zeit (ماضي haben):', ['hatte', 'habe', 'hatte gehabt', 'hattest'], 0),
   ('Präteritum بيتستخدم أكتر في:', ['الكتابة والقصص ومع sein/haben', 'الكلام اليومي بس', 'المستقبل', 'الأوامر'], 0)]),
 ('quiz-de-b1-dativ', 'les-de-b1-dativ', 'اختبر نفسك: Dativ', [
   ('Ich gebe ___ Mann das Buch.', ['dem', 'der', 'den', 'das'], 0),
   ('Der Film gefällt ___', ['mir', 'mich', 'ich', 'mein'], 0),
   ('حروف الجر Dativ دايمًا:', ['aus, bei, mit, nach, seit, von, zu', 'durch, für, gegen, ohne', 'in, an, auf بس', 'weil, dass, wenn'], 0),
   ('Das Buch liegt auf ___ Tisch. (مكان ثابت)', ['dem', 'den', 'der', 'die'], 0)]),
 ('quiz-de-b1-nebensaetze', 'les-de-b1-nebensaetze', 'اختبر نفسك: الجمل التابعة', [
   ('القاعدة الذهبية في الجملة التابعة:', ['الفعل في آخر الجملة', 'الفعل تاني', 'الفعل أول', 'مفيش فعل'], 0),
   ('Ich bleibe zu Hause, weil ich krank ___.', ['bin', 'ist', 'war', 'sein'], 0),
   ('Ich weiß nicht, ___ er kommt.', ['ob', 'dass', 'weil', 'als'], 0),
   ('للماضي المرة الواحدة بنستخدم:', ['als', 'wenn', 'ob', 'dass'], 0)]),
 ('quiz-de-b1-relativ', 'les-de-b1-relativ', 'اختبر نفسك: Relativsätze', [
   ('Der Mann, ___ dort arbeitet, ist Ingenieur.', ['der', 'die', 'das', 'den'], 0),
   ('Der Kurs, ___ ich besuche, ist teuer.', ['den', 'der', 'dem', 'das'], 0),
   ('Der Freund, mit ___ ich lerne, kommt aus Syrien.', ['dem', 'den', 'der', 'das'], 0),
   ('في الجملة الوصفية الفعل بيكون:', ['في الآخر', 'تاني', 'أول', 'قبل الاسم'], 0)]),
 ('quiz-de-b1-konjunktiv2', 'les-de-b1-konjunktiv2', 'اختبر نفسك: Konjunktiv II', [
   ('Wenn ich Zeit ___, würde ich mehr lernen.', ['hätte', 'habe', 'hatte gehabt', 'bin'], 0),
   ('أمهذب طلب:', ['Könnten Sie mir bitte helfen?', 'Hilf mir!', 'Du hilfst mir', 'Helfen jetzt'], 0),
   ('Ich hätte gern einen Termin معناها:', ['عايز ميعاد لو سمحت', 'كان عندي ميعاد', 'الميعاد اتلغى', 'بكره المواعيد'], 0),
   ('Konjunktiv II في الماضي:', ['hätte/wäre + participle', 'würde + مصدر', 'war + participle', 'hatte + مصدر'], 0)]),
 ('quiz-de-b1-passiv', 'les-de-b1-passiv', 'اختبر نفسك: Passiv', [
   ('Das Haus ___ gebaut.', ['wird', 'ist', 'hat', 'kann'], 0),
   ('المبني للمجهول في الألماني:', ['werden + participle', 'sein + مصدر', 'haben + participle', 'würde + participle'], 0),
   ('Das muss gemacht ___.', ['werden', 'sein', 'haben', 'worden'], 0),
   ('Der Brief wurde ___ dem Chef unterschrieben.', ['von', 'mit', 'bei', 'zu'], 0)]),
]

project = dict(id='proj-de-b1', course_id='course-de-basics', sort=2,
               title='خطاب رسمي + حكاية أسبوعك بالألماني',
               description='مهمتان على نمط امتحان B1: (1) اكتب خطاب أو إيميل رسمي بالألماني (80-100 كلمة) لجهة عمل أو معهد لغة: تحية رسمية (Sehr geehrte Damen und Herren)، سبب الكتابة، طلب مهذب بـ Könnten Sie، وخاتمة (Mit freundlichen Grüßen). (2) اكتب فقرة (8-10 جمل) تحكي فيها أسبوعك اللي فات، واستخدم Perfekt للأحداث وPräteritum مع war/hatte وجملة تابعة واحدة على الأقل بـ weil أو dass.')

module = dict(id='mod-de-b1', sort=3, title='مستوى B1: الجملة الألمانية الكاملة',
              lessons=[{k: l[k] for k in ('id','title','summary','minutes','sort','content')} for l in lessons])

de['modules'].append(module)
de['title'] = 'الألمانية من الصفر لحد الاحتراف'
de['description'] = 'مسار كامل من A1 لـ C2: قواعد ومحادثة وكتابة، بشرح عربي واضح وأمثلة من الحياة.'

for qid, lid, title, qs in quizzes:
    c['quizzes'].append(dict(id=qid, lesson_id=lid, title=title, questions=[
        dict(id=qid + '-' + str(i+1), question=t, options=o, correct_index=ci, sort=i+1)
        for i, (t, o, ci) in enumerate(qs)]))
c['projects'].append(project)

json.dump(c, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('DE B1 added. DE modules:', [(m['id'], len(m['lessons'])) for m in de['modules']])
print('totals: lessons', sum(len(m['lessons']) for a in c['academies'] for co in a['courses'] for m in co['modules']),
      'quizzes', len(c['quizzes']), 'projects', len(c['projects']))
