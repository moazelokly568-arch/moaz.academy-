import json

PATH = 'src/lib/content.json'
c = json.load(open(PATH))
lang = [a for a in c['academies'] if a['id'] == 'acad-lang'][0]
de = [co for co in lang['courses'] if co['id'] == 'course-de-basics'][0]

lessons = [
 dict(id='les-de-b2-konj2-vergangen', sort=1, minutes=14,
      title='Konjunktiv II في الماضي: لو كان الزمن رجع',
      summary='hätte gemacht وwäre gegangen: التمني والندم على الماضي بالألماني.',
      content='''## التكوين
hätte/wäre + Partizip II في آخر الجملة:
- hätte مع أغلب الأفعال: Ich hätte das gemacht. = كنت عملت ده.
- wäre مع أفعال الحركة والتغير وsein/bleiben: Ich wäre früher gekommen. = كنت جيت بدري.

## الندم والتخيل
- Wenn ich Zeit gehabt hätte, wäre ich gekommen. = لو كان عندي وقت، كنت جيت.
- Ich hätte die Prüfung bestanden, wenn ich mehr gelernt hätte. = كنت نجحت لو ذاكرت أكتر.
- Wäre das Wetter besser gewesen, hätten wir die Vermessung gemacht. = لو الجو كان أحسن كنا عملنا الرفع المساحي.

## الأفعال الناقصة في الماضي (مهم جدًا)
التركيب: hätte + مصدر الفعل الرئيسي + مصدر الناقص في الآخر (Infinitiv doppelt):
- Ich hätte kommen müssen. = كان لازم أجي (ومجيتش).
- Du hättest mich anrufen können. = كان ممكن تتصل بيا.
- Er hätte das wissen müssen. = كان المفروض يعرف ده.
- Wir hätten früher anfangen sollen. = كان ينبغي نبدأ بدري.

## في الجمل التابعة
- Es ist schade, dass du nicht gekommen bist. ← حاضر
- Es ist schade, dass du nicht gekommen wärst. ← تخيلي
- Ich weiß, dass er das hätte machen können.

## صيغة التمني
- Wenn ich das nur gewusst hätte! = يا ريتني كنت أعرف!
- Hätte ich doch mehr gelernt! = يا ريتني ذاكرت أكتر!

> الترتيب في الآخر هو اللي بيكسر الدماغ: hätte + مصدر + مصدر (الناقص دايمًا آخر واحد). احفظ الترتيب كقطعة: hätte machen müssen.'''),

 dict(id='les-de-b2-konj1', sort=2, minutes=13,
      title='الكلام المنقول الرسمي: Konjunktiv I',
      summary='لغة الأخبار والتقارير: Er sagte, er sei müde. إزاي الألمان بينقلوا كلام الناس.',
      content='''## إيه Konjunktiv I؟
صيغة خاصة بنقل الكلام (indirekte Rede) في الأخبار والتقارير واللغة الرسمية. معناها: "أنا بنقل كلامه مش بأكده".
- Direkt: Er sagte: "Ich bin müde."
- Indirekt: Er sagte, er sei müde. = قال إنه تعبان.

## التكوين من المصدر
- sein: ich sei, du seist, er/sie/es sei, wir seien, ihr seiet, sie seien.
- haben: ich habe, er habe.
- باقي الأفعال: e على الجذع: er komme, er mache, er lerne.

## أمثلة
- Sie sagte, sie habe keine Zeit. = قالت إنها ماعندهاش وقت.
- Er behauptet, er kenne den Chef. = بيدّعي إنه يعرف المدير.
- Die Firma teilte mit, sie expandiere nach Ägypten.

## الماضي في الكلام المنقول
sein/haben + participle في Konjunktiv I:
- Er sagte, er habe das nicht gewusst. = قال إنه مكانش يعرف.
- Sie berichtete, sie sei früher angekommen.

## لما Konjunktiv I يشبه العادي
لو الصيغة زي المضارع العادي (ich komme = ich komme)، بنستخدم Konjunktiv II مكانها:
- Sie sagten, sie hätten keine Zeit. (مش haben عشان شبه العادي)
- Er sagte, er würde morgen kommen. (بدل komme لو هتتلخبط)

## فين بتلاقيه؟
في نشرات الأخبار والصحف: Der Minister sagte, die Lage sei unter Kontrolle.

> للمستوى B2 كفاية تفهمه وتقرأه؛ الأهم التعرف على sei/habe وإن المعنى "بيقول إن" مش حقيقة مؤكدة.'''),

 dict(id='les-de-b2-nominalisierung', sort=3, minutes=14,
      title='الأسلوب الاسمي (Nominalisierung): لغة الرسميات الألمانية',
      summary='سر اللغة الرسمية الألمانية: حوّل الجملة لاسم. beim Arbeiten, zur Vermeidung, die Prüfung der Daten.',
      content='''## الفكرة
الألمانية الرسمية (إدارة، جامعة، عقود) بتحب الأسماء مش الأفعال:
- عادي: Man prüft die Daten.
- اسمي: die Prüfung der Daten = فحص البيانات.

## تحويلات شهيرة
- prüfen → die Prüfung ، entwickeln → die Entwicklung ، verbessern → die Verbesserung ، planen → die Planung ، entscheiden → die Entscheidung ، anwenden → die Anwendung ، messen → die Messung.

## حروف الجر + المصدر المسمّى
- bei + dem = beim (أثناء): Beim Arbeiten trinke ich Kaffee. = أثناء الشغل بشرب قهوة.
- zu + der = zur (عشان/لأجل): Zur Vermeidung von Fehlern prüfen wir alles. = لتجنب الأخطاء بنفحص كل حاجة.
- nach + dem (بعد): Nach dem Essen gehen wir.
- vor + dem (قبل): Vor der Prüfung bin ich nervös.
- ohne + zu (بدون ما): Er ging, ohne zu fragen. = مشي من غير ما يسأل.
- um ... zu (عشان): Ich lerne, um die Prüfung zu bestehen.
- (an)statt ... zu (بدل ما): Er lernte, statt zu schlafen.

## جملة رسمية كاملة
- عادي: Weil wir das Projekt rechtzeitig beenden wollen, arbeiten wir am Wochenende.
- اسمي: Zur rechtzeitigen Beendigung des Projekts arbeiten wir am Wochenende.

## امتى نستخدمه؟
في الإيميلات الرسمية والتقارير وامتحانات B2/C1 الكتابية. في الكلام اليومي بيبقى ثقيل ومتكلف.

> علامة المستوى المتقدم في الكتابة الألمانية: قدرتك تتنقل بين الجملة العادية والأسلوب الاسمي حسب الموقف.'''),

 dict(id='les-de-b2-konnektoren', sort=4, minutes=14,
      title='أدوات الربط المتقدمة: obwohl, je...desto, sowohl...als auch',
      summary='الروابط اللي بتوصل الأفكار المعقدة: التعارض والتناسب والجمع والنفي المزدوج.',
      content='''## التعارض
- obwohl = رغم إن (جملة تابعة، الفعل في الآخر): Obwohl es regnete, gingen wir raus.
- trotz + Genitiv/Dativ = رغم (اسم): Trotz des Regens gingen wir raus. = رغم المطر خرجنا.
- trotzdem/dennoch = ومع ذلك: Es regnete. Trotzdem gingen wir raus.
- während = بينما (تقابل): Während ich arbeite, schläft er.

## التناسب: je ... desto/umso
كل ما زاد كذا، زاد كذا:
- Je mehr du übst, desto besser wirst du. = كل ما تتمرن أكتر، تبقى أحسن.
- Je früher wir anfangen, desto eher sind wir fertig.
- لاحظ الترتيب: je + comparative في جملة تابعة (الفعل آخر)، desto + comparative + فعل + فاعل.

## الجمع: sowohl ... als auch
- Er spricht sowohl Deutsch als auch Englisch. = بيتكلم ألماني وإنجليزي مع بعض.
- Sowohl die Qualität als auch der Preis stimmen.

## النفي المزدوج: weder ... noch
- Er kann weder schwimmen noch radfahren. = لا بيعرف يعوم ولا يركب عجلة.
- Weder der Preis noch die Qualität überzeugt mich.

## المقارنة بين وجهين: einerseits ... andererseits
- Einerseits ist der Kurs teuer, andererseits ist er sehr gut. = من ناحية الكورس غالي، من ناحية تانية كويس جدًا.

## النتيجة: sodass / deshalb / folglich
- Er war krank, sodass er nicht kam. = كان تعبان عشان كده مجاش.
- Deshalb lerne ich Deutsch. = عشان كده بذاكر ألماني.

> اختلاف مهم: obwohl جملة تابعة (الفعل في الآخر)، trotzdem بتبدأ جملة جديدة (الفعل تاني). نفس المعنى، ترتيب مختلف.'''),

 dict(id='les-de-b2-n-deklination', sort=5, minutes=12,
      title='تصريف الصفات وn-Deklination: آخر حلقتين ناقصتين',
      summary='جدول تصريف الصفات الكامل بعد der/die/das وبعد ein، والأسماء الغريبة اللي بتاخد n.',
      content='''## تصريف الصفة بعد der/die/das (ضعيف)
الصفة بتاخد -e في المفرد Nominativ و-en في أغلب الباقي:
- der gute Mann ، die gute Frau ، das gute Kind
- den guten Mann (Akk.) ، dem guten Mann (Dat.) ، der guten Frau (Dat.)
- الجمع: die guten Bücher ، mit den guten Büchern.

## تصريف الصفة بعد ein/kein (مختلط)
الصفة بتشيل علامة الجنس لأن ein مش بيبينها:
- ein guter Mann (المذكر محتاج -er) ، eine gute Frau ، ein gutes Kind
- einen guten Mann ، einem guten Mann.

## من غير أداة (قوي)
الصفة بتاخد نهايات der/die/das نفسها:
- guter Kaffee ، frische Milch ، kaltes Wasser ، gute Bücher (جمع).

## n-Deklination: أسماء مذكرة غريبة
أسماء مذكرة بتاخد -(e)n في كل الحالات غير Nominativ:
- der Student → den/dem/des Studenten
- der Junge → den Jungen ، der Kollege → den Kollegen ، der Mensch → den Menschen ، der Kunde → den Kunden.
- Ich frage den Studenten. = بسأل الطالب.
- Ich helfe dem Kollegen.

## أسماء شغل مهمة فيها
der Praktikant, der Azubi (المتدرب), der Experte, der Bär (كوميديا).

## اختبار سريع
- der nette Kollege / den netten Kollegen / dem netten Kollegen — شفت الصفة والاسم بيتغيروا مع بعض؟

> متتحفظش الجدول كله مرة واحدة: احفظ -e/-en بعد der (الأغلب)، والصفة بعد ein بتشيل علامة الجنس، وأسماء الناس المذكرة بتاخد n. الباقي بييجي بالممارسة.'''),

 dict(id='les-de-b2-schreiben', sort=6, minutes=15,
      title='كتابة المناقشة Erörterung: امتحان B2',
      summary='بنية مقال المناقشة: مقدمة، مميزات وعيوب، رأيك، خاتمة. بالقوالب الجاهزة.',
      content='''## إيه الـ Erörterung؟
مقال بتناقش فيه موضوع من وجهين (مميزات/عيوب) وتخلص برأيك. مطلوب في امتحانات B2 (Goethe, telc).

## البنية (4 فقرات)
1. Einleitung (مقدمة): تعرض الموضوع وأهميته.
2. Vorteile (المميزات): 2-3 نقط مع أمثلة.
3. Nachteile (العيوب): 2-3 نقط مع أمثلة.
4. Schluss (خاتمة): رأيك الشخصي وتبريره.

## قوالب المقدمة
- In letzter Zeit wird viel über ... diskutiert. = الفترة الأخيرة فيه نقاش كبير عن...
- Die Frage, ob ..., beschäftigt viele Menschen. = سؤال هل... بيشغل ناس كتير.

## قوالب المميزات والعيوب
- Ein großer Vorteil ist, dass ... = ميزة كبيرة إن...
- Zunächst ist zu nennen, dass ... = أول حاجة تتقال إن...
- Auf der anderen Seite gibt es jedoch Nachteile. = على الجانب التاني في عيوب.
- Man sollte nicht vergessen, dass ... = المفروض مننساش إن...

## قوالب الخاتمة
- Meiner Meinung nach überwiegen die Vorteile. = في رأيي المميزات أكتر.
- Zusammenfassend lässt sich sagen, dass ... = في الخلاصة ممكن نقول إن...
- Ich bin der Ansicht, dass ... = أنا شايف إن...

## مثال مصغر (العمل من البيت)
In letzter Zeit wird viel über Homeoffice diskutiert. Ein großer Vorteil ist, dass man keinen Arbeitsweg hat. Außerdem kann man flexibler arbeiten. Auf der anderen Seite fehlt der Kontakt zu den Kollegen. Meiner Meinung nach überwiegen die Vorteile, weil man Zeit spart.

## نصايح الامتحان
- 150 كلمة على الأقل، فقرات واضحة، روابط (zunächst, außerdem, jedoch, deshalb).
- جمل تابعة صح: راقب مكان الفعل.

> القوالب دي تحفظ حرفي. في الامتحان البنية الجاهزة بتوفرلك نص الوقت وتضمنلك درجة التنظيم كاملة.'''),
]

quizzes = [
 ('quiz-de-b2-konj2v', 'les-de-b2-konj2-vergangen', 'اختبر نفسك: KII في الماضي', [
   ('Ich ___ früher gekommen. (لو كان ممكن)', ['wäre', 'hätte', 'würde', 'war'], 0),
   ('كان لازم أجي (ومجيتش):', ['Ich hätte kommen müssen', 'Ich hätte kommen gemusst', 'Ich würde kommen müssen', 'Ich muss gekommen'], 0),
   ('أفعال الحركة بتاخد في KII الماضي:', ['wäre', 'hätte', 'würde', 'hatte'], 0),
   ('Wenn ich das nur gewusst hätte! معناها:', ['يا ريتني كنت أعرف!', 'أنا عارف ده', 'هعرف بكرة', 'مش عايز أعرف'], 0)]),
 ('quiz-de-b2-konj1', 'les-de-b2-konj1', 'اختبر نفسك: Konjunktiv I', [
   ('Er sagte, er ___ müde.', ['sei', 'ist', 'war', 'bin'], 0),
   ('Konjunktiv I بيتستخدم في:', ['نقل الكلام في الأخبار والرسميات', 'الكلام اليومي في السوبرماركت', 'الأوامر', 'الأغاني'], 0),
   ('Sie sagte, sie ___ keine Zeit.', ['habe', 'hat', 'hatte', 'wird haben'], 0),
   ('لما الصيغة تلخبط مع العادي بنستخدم:', ['Konjunktiv II (hätte/würde)', 'Perfekt', 'Passiv', 'Imperativ'], 0)]),
 ('quiz-de-b2-nominal', 'les-de-b2-nominalisierung', 'اختبر نفسك: الأسلوب الاسمي', [
   ('die Prüfung der Daten جاي من:', ['Man prüft die Daten', 'Die Daten sind geprüft', 'Prüfung ist Daten', 'Daten prüfen Prüfung'], 0),
   ('Beim Arbeiten trinke ich Kaffee معناها:', ['أثناء الشغل بشرب قهوة', 'قبل الشغل', 'بدون قهوة', 'بعد القهوة'], 0),
   ('Er ging, ohne ___ fragen.', ['zu', 'zum', 'zur', 'bei'], 0),
   ('um ... zu معناها:', ['عشان (هدف)', 'رغم', 'لأن', 'قبل'], 0)]),
 ('quiz-de-b2-konnektoren', 'les-de-b2-konnektoren', 'اختبر نفسك: أدوات الربط', [
   ('___ mehr du übst, desto besser wirst du.', ['Je', 'Umso', 'Wie', 'Als'], 0),
   ('weder ... noch معناها:', ['لا... ولا', 'أما... أو', 'كلاهما', 'رغم'], 0),
   ('الفرق بين obwohl وtrotzdem:', ['obwohl جملة تابعة وtrotzdem جملة جديدة', 'نفس الاستخدام بالظبط', 'trotzdem للماضي بس', 'obwohl للمستقبل'], 0),
   ('sowohl ... als auch معناها:', ['... و ... مع بعض', 'أو', 'لكن', 'لأن'], 0)]),
 ('quiz-de-b2-ndekl', 'les-de-b2-n-deklination', 'اختبر نفسك: تصريف الصفات', [
   ('der gute Mann في Akkusativ:', ['den guten Mann', 'dem guten Mann', 'der guter Mann', 'den guter Mann'], 0),
   ('بعد ein في المذكر Nominativ الصفة بتاخد:', ['-er: ein guter Mann', '-e: ein gute Mann', '-en: ein guten Mann', 'مفيش نهاية'], 0),
   ('Ich helfe dem ___. (Kollege)', ['Kollegen', 'Kollege', 'Kolleger', 'Kolleges'], 0),
   ('من غير أداة، الصفة بتاخد:', ['نهايات der/die/das نفسها', 'دايمًا -en', 'دايمًا -e', 'مفيش نهاية'], 0)]),
 ('quiz-de-b2-schreiben', 'les-de-b2-schreiben', 'اختبر نفسك: Erörterung', [
   ('بنية مقال المناقشة:', ['مقدمة، مميزات، عيوب، خاتمة برأيك', 'خاتمة الأول', 'عيوب بس', 'مميزات بس'], 0),
   ('قالب مقدمة صح:', ['In letzter Zeit wird viel über ... diskutiert', 'Hallo Leute', 'Ich mag das', 'Ende gut'], 0),
   ('قالب خاتمة برأي:', ['Meiner Meinung nach überwiegen die Vorteile', 'Tschüss', 'Ich weiß nicht', 'Das ist alles'], 0),
   ('في الامتحان القوالب الجاهزة:', ['بتوفر وقت وتضمن درجة التنظيم', 'ممنوعة', 'غلط قواعديًا', 'للمستوى C2 بس'], 0)]),
]

project = dict(id='proj-de-b2', course_id='course-de-basics', sort=3,
               title='Erörterung كاملة 150 كلمة',
               description='اكتب مقال مناقشة (Erörterung) بالألماني 150 كلمة على الأقل عن موضوع تختاره: Homeoffice أو التعلم أونلاين أو السوشيال ميديا. التزم بالبنية: Einleitung بقالب جاهز، فقرة Vorteile بنقطتين، فقرة Nachteile بنقطتين، وSchluss فيه رأيك بـ Meiner Meinung nach. استخدم 4 روابط متقدمة على الأقل (obwohl, je...desto, einerseits...andererseits, trotzdem). بعد الكتابة راجع أماكن الأفعال في الجمل التابعة واحدة واحدة.')

module = dict(id='mod-de-b2', sort=4, title='مستوى B2: التعقيد المتحكم فيه',
              lessons=[{k: l[k] for k in ('id','title','summary','minutes','sort','content')} for l in lessons])

de['modules'].append(module)

for qid, lid, title, qs in quizzes:
    c['quizzes'].append(dict(id=qid, lesson_id=lid, title=title, questions=[
        dict(id=qid + '-' + str(i+1), question=t, options=o, correct_index=ci, sort=i+1)
        for i, (t, o, ci) in enumerate(qs)]))
c['projects'].append(project)

json.dump(c, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('DE B2 added. DE modules:', [(m['id'], len(m['lessons'])) for m in de['modules']])
print('totals: lessons', sum(len(m['lessons']) for a in c['academies'] for co in a['courses'] for m in co['modules']),
      'quizzes', len(c['quizzes']), 'projects', len(c['projects']))
