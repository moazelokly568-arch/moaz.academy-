import json

PATH = 'src/lib/content.json'
c = json.load(open(PATH))
lang = [a for a in c['academies'] if a['id'] == 'acad-lang'][0]
de = [co for co in lang['courses'] if co['id'] == 'course-de-basics'][0]

lessons = [
 dict(id='les-de-c1-konnektoren', sort=1, minutes=14,
      title='روابط C1: nicht nur...sondern auch وso...dass وwohingegen',
      summary='الروابط الراقية اللي بترفع كتابتك من «صح» لـ«محترف».',
      content='''## الإضافة المركبة: nicht nur ... sondern auch
- Er spricht nicht nur Deutsch, sondern auch Arabisch. = مش بس بيتكلم ألماني، لكن كمان عربي.
- Das Projekt war nicht nur teuer, sondern auch kompliziert.
- الترتيب: sondern auch + الفعل ثاني عنصر لو الجملة جديدة.

## النتيجة المركزة: so/solch ... dass
- Der Kurs war so schwer, dass viele aufgegeben haben. = الكورس كان صعب لدرجة إن ناس كتير انسحبت.
- Es war solch ein Erfolg, dass alle applaudierten.

## المقابلة الحادة: wohingegen / während
- Er arbeitet viel, wohingegen sein Bruder kaum etwas tut. = هو بيشتغل كتير، بينما أخوه بالكاد بيعمل حاجة.
- أقوى من während في المقارنة المباشرة.

## السبب الراقي: zumal / da / nun da
- Ich bleibe, zumal ich keine andere Wahl habe. = هفضل، خصوصًا إني ماعنديش اختيار تاني.
- Da es regnete, blieben wir zu Hause. (رسمي بدل weil، في الأول)

## التقييد: insofern (als) / insofern ... als
- Das Argument ist insofern richtig, als die Kosten wirklich hoch sind. = الحجة صحيحة من حيث إن التكاليف عالية فعلًا.

## الاستدراك الرسمي: allerdings / jedoch / indessen
- Der Plan ist gut. Allerdings fehlt das Geld. = الخطة كويسة. بس الفلوس ناقصة.

## النسبة: je nachdem
- Je nachdem, wie das Wetter ist, fahren wir oder bleiben wir. = حسب الجو، هنسافر أو هنقعد.

> قاعدة C1: الرابط الراقي في المكان الصح بيبين إنك بتفكر بالألماني مش بترجم. بس متستكترش: رابط واحد راقي في الفقرة كفاية.'''),

 dict(id='les-de-c1-partizipial', sort=2, minutes=15,
      title='الصيغ الاسمية للأفعال (Partizipialkonstruktionen)',
      summary='der laufende Mann وdie gebaute Brücke: إزاي الألمان بيضغطوا جملة وصفية كاملة في كلمة.',
      content='''## Partizip I كصفة (الفعل شغال دلوقتي)
الفعل + d + نهاية صفة = «اللي بيعمل»:
- der laufende Mann = الراجل الجاري (اللي بيجرى دلوقتي)
- das schlafende Kind = الطفل النائم
- die steigenden Preise = الأسعار اللي بترتفع
- ausgehend von den Daten = انطلاقًا من البيانات

## Partizip II كصفة (الفعل اتعمل)
- die gebaute Brücke = الكوبري المبني
- das gelöste Problem = المشكلة المحلولة
- der gemeldete Fehler = الخطأ المُبلَّغ عنه

## الصفة الممتدة (erweitertes Attribut)
دي قمة الأسلوب الألماني الرسمي: حشو معلومات قبل الصفة:
- die von uns gebaute Brücke = الكوبري اللي احنا بنيناه
- der gestern gemeldete Fehler = الخطأ اللي اتبلغ عنه المبارح
- die seit einem Jahr laufende Diskussion = النقاش الشغال من سنة

## التحويل من جملة وصفية
- die Brücke, die von uns gebaut wurde ← die von uns gebaute Brücke
- der Fehler, der gestern gemeldet wurde ← der gestern gemeldete Fehler
نفس المعنى، بس الأسلوب الاسمي أرقى وأقصر في الكتابة.

## Partizip I als Adverb (حال)
- Er kam lachend ins Zimmer. = دخل الأوضة وهو بيضحك.
- Sie saß lesend am Fenster. = كانت قاعدة بتقرا جنب الشباك.

## فين بتلاقيه؟
في الصحف والتقارير والنصوص القانونية. في الكلام اليومي نادر.

> القراءة في المستوى ده: لما تقابل صفة طويلة قبل الاسم، دور على نهايتها (-d أو participle) وبعدين ارجع لأولها. الجملة بتتفك من الآخر للأول.'''),

 dict(id='les-de-c1-fvg', sort=3, minutes=13,
      title='التراكيب الاسمية الوظيفية (Funktionsverbgefüge)',
      summary='eine Entscheidung treffen مش entscheiden: لغة الإدارة والجامعة الألمانية.',
      content='''## إيه Funktionsverbgefüge؟
تركيب = فعل بسيط + اسم، والاسم هو اللي شايل المعنى الحقيقي. اللغة الرسمية الألمانية مليانة منه:
- eine Entscheidung treffen = يتخذ قرار (بدل entscheiden)
- eine Prüfung ablegen = يؤدي امتحان (بدل prüfen)
- zur Anwendung kommen = يتطبق (بدل anwenden)
- in Betracht ziehen = يأخذ في الاعتبار
- in Frage kommen = يكون مطروح كخيار
- zum Abschluss bringen = يتمّ/يختم
- unter Beweis stellen = يثبت
- Kritik üben an = ينتقد
- Abschied nehmen von = يودّع
- einen Antrag stellen = يقدّم طلب رسمي

## في الجمل
- Die Firma traf eine wichtige Entscheidung. = الشركة اتخذت قرار مهم.
- Wir ziehen eine Zusammenarbeit in Betracht. = بنأخذ التعاون في الاعتبار.
- Für die Position kommen nur erfahrene Bewerber in Frage. = المرشحين أصحاب الخبرة بس هما المطروحين.

## بدائل شائعة رسمي/عادي
- stattfinden: Die Veranstaltung findet statt = الفعالية هتحصل
- durchführen: eine Untersuchung durchführen = يجري فحص
- ergeben: Die Analyse ergab Fehler = التحليل أظهر أخطاء

## ليه مهم؟
في شغل الإدارة والجامعات والأوراق الرسمية في ألمانيا، التراكيب دي هي اللغة الطبيعية. اللي بيقراها فاهم إنه في سياق رسمي.

> احفظ التركيب كوحدة: مش treffen لوحده، لكن eine Entscheidung treffen. الفعل من غير اسمه مش بيكمل المعنى.'''),

 dict(id='les-de-c1-modal-nuance', sort=4, minutes=14,
      title='الأفعال الناقصة الذاتية: بيقولوا إنه تعبان',
      summary='Er soll krank sein / Er will es gesehen haben: إزاي تنقل ادعاء من غير ما تصدقه.',
      content='''## المعنى الذاتي للأفعال الناقصة
في المستوى المتقدم، الأفعال الناقصة ليها معنى تاني: بتنقل كلام الغير أو تقييم المتكلم للادعاء.

## sollen = بيقولوا إن / المفروض إن
- Er soll sehr reich sein. = بيقولوا إنه غني جدًا (أنا مش متأكد).
- Die Brücke soll nächstes Jahr fertig werden. = المفروض/المتوقع إن الكوبري يخلص السنة الجاية.

## wollen = بيدّعي إن (مع شك)
- Er will das gesehen haben. = بيدّعي إنه شاف ده (وأنا شاكك).
- Sie will alles allein gemacht haben. = بتدّعي إنها عملت كل حاجة لوحدها.

## mögen = اعتراف متراجع
- Das mag sein. = ممكن يكون صح (بس...).
- Er mag Recht haben, aber ich sehe es anders. = ممكن يكون صح، بس أنا شايف مختلف.

## müssen/dürften/können للاستنتاج
- Er muss krank sein. = أكيد تعبان (استنتاج).
- Er dürfte jetzt zu Hause sein. = غالبًا في البيت دلوقتي (احتمال قوي).
- Er könnte Recht haben. = ممكن يكون صح.

## في الماضي
الناقص + participle + haben/sein:
- Er soll das gestern gesagt haben. = بيقولوا إنه قال كده المبارح.
- Sie muss den Zug verpasst haben. = أكيد فاتها القطر.

## الفرق العملي
- Er ist krank. = هو تعبان (حقيقة).
- Er soll krank sein. = بيقولوا إنه تعبان (كلام ناس).
فرق ضخم في النصوص الإخبارية والقانونية.

> القاعدة: sollen = كلام الناس، wollen = ادعاء الشخص نفسه. الاتنين بيحطوا مسافة بينك وبين المعلومة.'''),

 dict(id='les-de-c1-stilistik', sort=5, minutes=13,
      title='الأسلوب والسجل: من الكلام اليومي للرسمي العالي',
      summary='Umgangssprache وStandardsprache وgehobene Sprache: نفس المعنى بثلاث درجات.',
      content='''## التلات سجلات
1. عامي (Umgangssprache): Ey, ich hab keinen Bock mehr! = خلاص مش قادر/مش عايز.
2. معياري (Standard): Ich habe keine Lust mehr. = ماعنديش رغبة تاني.
3. راقي/رسمي (gehoben): Meine Motivation ist erschöpft. / Ich bin nicht mehr gewillt fortzufahren.

## كلمات عامية ← معيارية
- krass ← extrem/beeindruckend
- geil ← toll/ausgezeichnet
- Kohle ← Geld
- quatschen ← sich unterhalten
- abhauen ← gehen/sich entfernen
- kapieren ← verstehen
- Bock haben ← Lust haben

## الرسمي العالي في الكتابة
- anfangen ← beginnen ، aufhören ← beenden/aufgeben
- rausfinden ← herausfinden/ermitteln
- kriegen ← erhalten/bekommen
- denken ← der Ansicht sein
- zeigen ← darstellen/aufzeigen
- gucken ← betrachten/prüfen

## التحويل بين السجلات
- عامي: Das is' mir völlig egal!
- معياري: Das ist mir völlig egal.
- رسمي: Dies ist für mich ohne Belang. / Dies berührt mich nicht.

## إيميل رسمي جدًا (Behörde/شركة)
Sehr geehrte Damen und Herren,
bezugnehmend auf Ihr Schreiben vom 15. November teile ich Ihnen mit, dass der Antrag genehmigt wurde. Für Rückfragen stehe ich Ihnen gerne zur Verfügung.
Mit freundlichen Grüßen

## كلمات مفتاحية للرسمي
bezugnehmend auf (بالإشارة لـ) ، zur Verfügung stehen (في الخدمة) ， genehmigen (يوافق رسمي) ， Rückfragen (استفسارات).

> الغلطة الشهيرة: خلط السجلات. إيميل رسمي فيه «Ey» أو رسالة لصاحبك فيها «bezugnehmend» — الاتنين بيضحكوا.'''),

 dict(id='les-de-c1-redemittel', sort=6, minutes=14,
      title='النقاش والعرض: قوالب C1 للمناظرة والتقديم',
      summary='Meiner Überzeugung nach وIch sehe das anders: إزاي تناقش وتعرض وترد بالألماني بمستوى احترافي.',
      content='''## التعبير عن الرأي بدرجات
- عادي: Ich denke/finde, dass...
- أقوى: Meiner Meinung/Ansicht nach ... = في رأيي
- رسمي: Ich bin der Überzeugung, dass ... = أنا مقتنع إن
- متحفظ: Es ließe sich argumentieren, dass ... = ممكن يتقال إن

## الموافقة
- Da stimme ich Ihnen vollkommen zu. = متفق معاك تمامًا.
- Genauso sehe ich das auch.
- Das leuchtet mir ein. = ده منطقي بالنسبة لي.

## الاعتراض المهذب
- Da sehe ich das anders. = هنا أنا شايف مختلف.
- Das sehe ich etwas kritisch. = عندي تحفظ على ده.
- Dem muss ich widersprechen. = لازم أعترض على ده.
- Das ist sicher richtig, jedoch ... = ده صح أكيد، لكن...

## الأخذ والرد في النقاش
- Darf ich kurz etwas dazu sagen? = ممكن أعلق بسرعة؟
- Lassen Sie mich bitte ausreden. = اسمحلي أكمل كلامي.
- Worauf ich hinauswill, ist ... = اللي عايز أوصله هو...
- Um auf Ihren Punkt zurückzukommen ... = بالرجوع لنقطة حضرتك...

## تقديم عرض (Präsentation)
- Mein Vortrag gliedert sich in drei Teile. = عرضي متقسم لتلات أجزاء.
- Zunächst einige Zahlen, dann komme ich zum Hauptpunkt. = الأول شوية أرقام، بعدين النقطة الأساسية.
- Wie Sie auf dieser Folie sehen können ... = زي ما حضرتكم شايفين في الشريحة...
- Abschließend möchte ich betonen ... = في الختام عايز أؤكد...
- Ich danke für Ihre Aufmerksamkeit. = شكرًا لحسن استماعكم.

## التلخيص والاستنتاج
- Zusammenfassend lässt sich sagen ... = في الخلاصة...
- Daraus ergibt sich, dass ... = وبناءً عليه...
- Mein Fazit lautet ... = خلاصتي هي...

> في امتحانات C1 الشفوية (Diskussion) المطلوب: تعرض رأيك، ترد على رأي مختلف باحترام، وتبني على كلام الطرف التاني. القوالب دي بتغطي التلاتة.'''),
]

quizzes = [
 ('quiz-de-c1-konn', 'les-de-c1-konnektoren', 'اختبر نفسك: روابط C1', [
   ('Er spricht nicht nur Deutsch, ___ auch Arabisch.', ['sondern', 'aber', 'und', 'oder'], 0),
   ('Der Kurs war so schwer, ___ viele aufgegeben haben.', ['dass', 'als', 'wie', 'ob'], 0),
   ('wohingegen بتستخدم لـ:', ['مقابلة حادة بين طرفين', 'السبب', 'النتيجة', 'الوقت'], 0),
   ('zumal معناها:', ['خصوصًا إن (سبب إضافي)', 'رغم إن', 'حتى لو', 'قبل ما'], 0)]),
 ('quiz-de-c1-partizip', 'les-de-c1-partizipial', 'اختبر نفسك: الصيغ الاسمية', [
   ('der laufende Mann معناها:', ['الراجل اللي بيجرى دلوقتي', 'الراجل اللي جرى', 'راجل مش بيجرى', 'الراجل السريع'], 0),
   ('die von uns gebaute Brücke =', ['die Brücke, die von uns gebaut wurde', 'die Brücke baut uns', 'wir bauen Brücke', 'die Brücke wird uns bauen'], 0),
   ('Partizip I كصفة بتتكوّن بـ:', ['الفعل + d + نهاية صفة', 'ge + نهاية', 'zu + مصدر', 'sein + participle'], 0),
   ('Er kam lachend ins Zimmer معناها:', ['دخل وهو بيضحك', 'دخل وبعدين ضحك', 'ضحك قبل ما يدخل', 'ممنوع يضحك'], 0)]),
 ('quiz-de-c1-fvg', 'les-de-c1-fvg', 'اختبر نفسك: التراكيب الوظيفية', [
   ('eine Entscheidung treffen معناها:', ['يتخذ قرار', 'يقابل قرار', 'يلغي قرار', 'يكتب قرار'], 0),
   ('in Betracht ziehen معناها:', ['يأخذ في الاعتبار', 'يسحب', 'يرفض', 'ينظر من شباك'], 0),
   ('Für die Position kommen nur erfahrene Bewerber ___ Frage.', ['in', 'auf', 'zu', 'bei'], 0),
   ('التراكيب دي بتتلاقي أكتر في:', ['اللغة الرسمية والإدارية', 'الأغاني', 'كلام الأطفال', 'الإعلانات'], 0)]),
 ('quiz-de-c1-modal', 'les-de-c1-modal-nuance', 'اختبر نفسك: الناقصة الذاتية', [
   ('Er soll sehr reich sein معناها:', ['بيقولوا إنه غني', 'هو أكيد غني', 'لازم يبقى غني', 'عايز يبقى غني'], 0),
   ('Er will das gesehen haben معناها:', ['بيدّعي إنه شاف (مع شك)', 'عايز يشوف', 'شاف فعلًا', 'هيشوف بكرة'], 0),
   ('Sie muss den Zug verpasst haben معناها:', ['أكيد فاتها القطر (استنتاج)', 'لازم تفوتها القطر', 'ممنوع القطر', 'القطر فاتها عمدًا'], 0),
   ('sollen vs wollen في النقل:', ['sollen كلام الناس، wollen ادعاء الشخص', 'العكس', 'نفس المعنى', 'الاتنين حقيقة'], 0)]),
 ('quiz-de-c1-stil', 'les-de-c1-stilistik', 'اختبر نفسك: السجلات', [
   ('المعياري من «Ich hab keinen Bock»:', ['Ich habe keine Lust', 'Ich bin nicht mehr gewillt', 'Ey chill mal', 'Ich habe Bock'], 0),
   ('kapieren في الرسمي:', ['verstehen/ermitteln', 'kapieren', 'Bock haben', 'abhauen'], 0),
   ('bezugnehmend auf معناها:', ['بالإشارة لـ (رسمي)', 'في كلام الصحاب', 'مع السلامة', 'عذرًا'], 0),
   ('الغلطة الأكبر في السجل:', ['خلط العامي مع الرسمي في سياق واحد', 'كتابة جمل طويلة', 'استخدام dass', 'الحروف الكبيرة'], 0)]),
 ('quiz-de-c1-redemittel', 'les-de-c1-redemittel', 'اختبر نفسك: النقاش والعرض', [
   ('Ich bin der Überzeugung, dass ... =', ['أنا مقتنع إن (رسمي قوي)', 'مش متأكد', 'مش مهتم', 'سؤال'], 0),
   ('الاعتراض المهذب:', ['Da sehe ich das anders', 'Du bist falsch', 'Quatsch!', 'Halt die Klappe'], 0),
   ('Mein Vortrag gliedert sich in drei Teile معناها:', ['عرضي متقسم لتلات أجزاء', 'العرض خلص', 'مفيش عرض', 'تلاتة عروض'], 0),
   ('Lassen Sie mich bitte ausreden معناها:', ['اسمحلي أكمل كلامي', 'اخرج برا', 'اسكت', 'قول تاني'], 0)]),
]

project = dict(id='proj-de-c1', course_id='course-de-basics', sort=4,
               title='Stellungnahme 200 كلمة + تحويل سجل',
               description='مهمتان: (1) اكتب Stellungnahme (بيان رأي منظم) بالألماني حوالي 200 كلمة عن موضوع نقاشي تختاره. استخدم قوالب C1: Ich bin der Überzeugung dass، اعترض على رأي مخالف بـ Das sehe ich anders لأن، ولخّص بـ Zusammenfassend lässt sich sagen. استخدم تركيبين وظيفيين على الأقل (زي in Betracht ziehen أو eine Entscheidung treffen). (2) خد فقرة من كتابتك القديمة بأسلوب عادي وحوّلها للسجل الرسمي العالي (gehobene Sprache) بالتحويلات اللي اتعلمتها.')

module = dict(id='mod-de-c1', sort=5, title='مستوى C1: أسلوب المتقدمين',
              lessons=[{k: l[k] for k in ('id','title','summary','minutes','sort','content')} for l in lessons])

de['modules'].append(module)

for qid, lid, title, qs in quizzes:
    c['quizzes'].append(dict(id=qid, lesson_id=lid, title=title, questions=[
        dict(id=qid + '-' + str(i+1), question=t, options=o, correct_index=ci, sort=i+1)
        for i, (t, o, ci) in enumerate(qs)]))
c['projects'].append(project)

json.dump(c, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('DE C1 added. DE modules:', [(m['id'], len(m['lessons'])) for m in de['modules']])
print('totals: lessons', sum(len(m['lessons']) for a in c['academies'] for co in a['courses'] for m in co['modules']),
      'quizzes', len(c['quizzes']), 'projects', len(c['projects']))
