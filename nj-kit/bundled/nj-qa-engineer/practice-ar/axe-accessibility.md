# بنك أسئلة axe-core مع Lighthouse

عشرة أسئلة أصلية من نوع الاختيار من متعدد لصفحة اختبار إمكانية الوصول (`knowledge-ar/05-tools/axe-accessibility.md`). الأسئلة من 1 إلى 3 تختبر مهام «افعلها بنفسك» الثلاث (`objective: TASK-1` إلى `TASK-3`)؛ وتختبر البقية مفاهيم الأقسام من 1 إلى 6. وهي ليست مأخوذة من أي مادة للجهة المنتجة. المفتاح وأسباب استبعاد الخيارات الخاطئة في `practice-ar/axe-accessibility.key.md`.

### Q-axe-accessibility-01
objective: TASK-1 · chapter: 10 · level: K3
stem: تفحص المهمة 1 صفحة تسجيل الدخول وينجح الاختبار دون أي مخالفات، لكن السجل يطبع incomplete: color-contrast. ماذا يفعل المختبر بنتيجة incomplete هذه؟
a) يصلح وسم العنصر، لأن القاعدة فشلت عليه b) يترك العنصر كما هو، لأن أي قاعدة لم تنطبق عليه c) يراجع العنصر يدويا، لأن axe لم يستطع الحكم على النتيجة d) يحتفظ بالنتيجة دليلا، لأن القاعدة نجحت على العنصر
basis: KB#845

### Q-axe-accessibility-02
objective: TASK-2 · chapter: 10 · level: K3
stem: تفحص المهمة 2 صفحة عيبها الوحيد صورة img بلا نص بديل. أي إدخال في النتيجة يحدد هذا العيب؟
a) image-alt في مصفوفة incomplete b) button-name في مصفوفة violations c) button-name في مصفوفة incomplete d) image-alt في مصفوفة violations
basis: KB#2085

### Q-axe-accessibility-03
objective: TASK-3 · chapter: 10 · level: K3
stem: تضبط المهمة 3 المصفوفة includedImpacts في cypress-axe على ['critical', 'serious']. أي المخالفات يشملها التحقق عندئذ؟
a) المخالفات التي يكون أثرها critical أو serious فقط b) كل المخالفات، مع إدراج الحرجة والخطيرة أولا c) المخالفات التي يكون أثرها moderate أو minor فقط d) كل المخالفات عدا التي أثرها critical أو serious
basis: KB#2086

### Q-axe-accessibility-04
objective: AXE-RESULT · chapter: 4 · level: K1
stem: إلى أي أربع مصفوفات يقسم كائن نتيجة axe-core نتائجه؟
a) passes، failures، incomplete، inapplicable b) passes، violations، incomplete، inapplicable c) passes، violations، review، inapplicable d) passes، failures، review، inapplicable
basis: KB#847

### Q-axe-accessibility-05
objective: AXE-TAGS · chapter: 4 · level: K2
stem: يجب على فريق استيفاء WCAG 2.2 AA ويريد أيضا نصائح إضافية ليست معيار نجاح. أي مجموعة وسوم تناسب ذلك بحسب جدول الوسوم في axe-core؟
a) wcag2a، wcag2aa، wcag21aa، wcag22aa b) wcag2a، wcag2aa، wcag21aa، best-practice c) wcag2a، wcag2aa، wcag21aa، wcag22aa، best-practice d) wcag2a، wcag2aa، wcag21aa
basis: KB#853

### Q-axe-accessibility-06
objective: AXE-STATE · chapter: 3 · level: K2
stem: يفتح مختبر نافذة حوار منبثقة بنقرة ويستدعي analyze() في السطر التالي مباشرة. تفوت النتائج نافذة الحوار. ما السبب الأرجح وما الحل؟
a) جرى الفحص قبل فتح النافذة؛ انتظر ظهورها ثم استدع analyze b) عطلت قاعدة في الخيارات؛ فعلها من جديد تحت rules c) استخدم الفحص معيارا أضيق مما يلزم؛ أضف الوسم الناقص إلى runOnly d) تركت النافذة خارج السياق؛ أزلها من قائمة exclude
basis: KB#861

### Q-axe-accessibility-07
objective: AXE-AUTO · chapter: 1 · level: K2
stem: يذكر ملف README في axe-core أن 57% من مشكلات WCAG في المتوسط يمكن اكتشافها آليا. اختبار axe لدى فريق أخضر. ما النسبة التي بلغها تشغيل كهذا وما الذي يترتب على ذلك؟
a) نحو 73%، فيحتاج الباقي إلى مراجعة بشرية b) نحو 41%، فيحتاج الباقي إلى مراجعة بشرية c) نحو 89%، فيحتاج الباقي إلى مراجعة بشرية d) نحو 57%، فيحتاج الباقي إلى مراجعة بشرية
basis: KB#843

### Q-axe-accessibility-08
objective: AXE-CYPRESS · chapter: 2 · level: K2
stem: يستدعي اختبار Cypress الأمر cy.injectAxe() ثم cy.visit(...) فيفشل لأن axe غير معرف. ما الحل بحسب README الخاص بأداة cypress-axe؟
a) استدع cy.configureAxe() بعد cy.injectAxe()، لتضبط القواعد قبل الفحص b) استدع cy.injectAxe() بعد cy.visit()، ليدخل axe إلى الصفحة المحملة c) أضف cypress-axe إلى ملف الدعم، لتتوفر الأوامر في كل مواصفة d) استدع cy.checkA11y() بعد cy.injectAxe()، ليجري الفحص على الصفحة المحملة
basis: KB#867

### Q-axe-accessibility-09
objective: LH-SCORE · chapter: 4 · level: K2
stem: كيف يحسب Lighthouse درجة إمكانية الوصول؟
a) متوسط موزون لتدقيقات نجاح أو فشل، فلا ينال أي تدقيق نقاطا جزئية b) متوسط موزون لدرجات المقاييس، كما تحسب درجة الأداء c) عدد معايير النجاح المستوفاة، كما في تقرير مطابقة WCAG d) نسبة مئوية لقواعد axe-core الناجحة، مع احتساب كل قاعدة بالوزن نفسه
basis: KB#871

### Q-axe-accessibility-10
objective: WCAG-22 · chapter: 4 · level: K1
stem: أي من معايير WCAG 2.2 التالية من المستوى A، فيجب أن يشمله اختبار هدف المستوى A؟
a) 2.5.8 Target Size (Minimum) b) 3.3.7 Redundant Entry c) 2.4.13 Focus Appearance d) 3.3.9 Accessible Authentication (Enhanced)
basis: KB#877
