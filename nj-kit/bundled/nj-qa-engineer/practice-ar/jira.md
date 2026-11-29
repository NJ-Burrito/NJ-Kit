# بنك أسئلة Jira

عشرة أسئلة أصلية من نوع الاختيار من متعدد لصفحة Jira وإدارة الاختبار (`knowledge-ar/05-tools/jira.md`). الأسئلة من 1 إلى 3 تختبر مهام «افعلها بنفسك» الثلاث (`objective: TASK-1` إلى `TASK-3`)؛ وتختبر البقية مفاهيم الأقسام من 3 إلى 6. وهي ليست مأخوذة من أي مادة للجهة المنتجة. المفتاح وأسباب استبعاد الخيارات الخاطئة في `practice-ar/jira.key.md`.

### Q-jira-01
objective: TASK-1 · chapter: 10 · level: K3
stem: تطلب المهمة 1 عناصر العمل ذات الأولوية High. أي عبارة JQL تحقق ذلك؟
a) priority != High b) priority = High c) type = High d) status = High
basis: KB#449

### Q-jira-02
objective: TASK-2 · chapter: 10 · level: K3
stem: تريد المهمة 2 الخلل الذي إصدار إصلاحه غير مطلق أو فارغ، ويجب أن ينطبق نوع الخلل على البديلين معا. أي استعلام يجعل هذا التجميع صريحا؟
a) type = Bug AND (fixVersion in unreleasedVersions() AND fixVersion is empty) b) type = Bug OR (fixVersion in unreleasedVersions() OR fixVersion is empty) c) type = Bug OR (fixVersion in unreleasedVersions() AND fixVersion is empty) d) type = Bug AND (fixVersion in unreleasedVersions() OR fixVersion is empty)
basis: KB#693

### Q-jira-03
objective: TASK-3 · chapter: 10 · level: K2
stem: ترسل المهمة 3 لقطة شاشة إلى نقطة نهاية المرفقات ويحجب الاستدعاء. أي تفصيلين في الطلب يشترطهما مرجع REST لاستدعاء المرفقات؟
a) جزء multipart/form-data اسمه file، والترويسة X-Atlassian-Token: no-check b) محتوى JSON فيه الحقلان fields مع update، والترويسة Content-Type: application/json c) سلسلة استعلام فيها jql مع maxResults، والترويسة Accept: application/json d) محتوى JSON فيه حقل body يحمل نص التعليق، والترويسة Content-Type: application/json
basis: KB#453

### Q-jira-04
objective: JIRA-WORKTYPE · chapter: 1 · level: K1
stem: ماذا يعرف نوع العمل (work type)، الذي كان يسمى سابقا نوع البلاغ (issue type)، في Jira Cloud؟
a) نوعا من العمل، يعرف بالصلاحيات التي يمنحها b) نوعا من الوصول، يعرف بالحقول التي يسجلها c) نوعا من العمل، يعرف بالحقول التي يسجلها d) نوعا من الوصول، يعرف بالصلاحيات التي يمنحها
basis: KB#438

### Q-jira-05
objective: JIRA-WORKFLOW · chapter: 3 · level: K2
stem: في سير عمل Jira Cloud، ما الانتقال (transition)؟
a) الإجراء الذي ينقل عنصر عمل من مشروع إلى آخر b) الإجراء الذي ينقل عنصر عمل من حالة إلى أخرى c) القاعدة التي تمنع انتقال عنصر عمل من حالة إلى أخرى d) القاعدة التي تمنع انتقال عنصر عمل من مشروع إلى آخر
basis: KB#441

### Q-jira-06
objective: JIRA-SEARCH · chapter: 4 · level: K2
stem: يستدعي سكربت قديم نقطة نهاية البحث GET في مرجع REST v3، وهي موسومة بأنها قيد الإزالة حاليا. أي نقطة نهاية يسميها المرجع للبحث المحسن بلغة JQL؟
a) /rest/api/3/search/jql b) /rest/api/3/jql/parse c) /rest/api/3/filter/search d) /rest/api/3/issue/picker
basis: KB#458

### Q-jira-07
objective: JIRA-TOKEN · chapter: 4 · level: K3
stem: حصلت على رمز Xray Cloud قبل 18 ساعة، وتريد مهمة CI إعادة استخدامه في استيراد. كم ساعة صلاحية متبقية بحسب مدة الصلاحية الموثقة؟
a) 12 ساعة، من مدة صلاحية 30 ساعة b) 18 ساعة، من مدة صلاحية 36 ساعة c) 6 ساعات، من مدة صلاحية 24 ساعة d) 0 ساعة، من مدة صلاحية 12 ساعة
basis: KB#483

### Q-jira-08
objective: JIRA-RATE · chapter: 5 · level: K3
stem: يرسل سكربت استدعاء Xray Cloud واحدا لكل اختبار من 1,200 اختبار على ترخيص Standard الذي يسمح بحد 300 طلب كل 5 دقائق. ما أقل عدد من النوافذ الزمنية، مدة كل منها 5 دقائق، يحتاج إليه؟
a) 12 نافذة، بمعدل 100 استدعاء لكل نافذة b) 3 نوافذ، بمعدل 400 استدعاء لكل نافذة c) 6 نوافذ، بمعدل 200 استدعاء لكل نافذة d) 4 نوافذ، بمعدل 300 استدعاء لكل نافذة
basis: KB#485

### Q-jira-09
objective: JIRA-PLAN · chapter: 4 · level: K2
stem: يريد فريق على Xray Standard خطة اختبار (Test Plan) تتبع اختباراتها مرشحا محفوظا تلقائيا. ماذا تقول وثائق Xray عن ذلك؟
a) يحتاج إلى Xray Enterprise، لأن الخطط الديناميكية تتبع مرشحا محفوظا b) يحتاج إلى Xray Enterprise، لأن الخطط الثابتة تسرد الاختبارات يدويا c) يعمل على Xray Standard، لأن الخطط الديناميكية تتبع مرشحا محفوظا d) يعمل على Xray Standard، لأن الخطط الثابتة تسرد الاختبارات يدويا
basis: KB#479

### Q-jira-10
objective: JIRA-COVERAGE · chapter: 4 · level: K2
stem: في Xray Cloud، ما الذي يحدد حالة تغطية الاختبار لقصة؟
a) حالة القصة نفسها b) حالة الاختبارات المرتبطة بالقصة c) أولوية الاختبارات المرتبطة بالقصة d) أولوية القصة نفسها
basis: KB#492
