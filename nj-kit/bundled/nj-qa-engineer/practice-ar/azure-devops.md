# بنك أسئلة Azure DevOps

عشرة أسئلة أصلية من نوع الاختيار من متعدد لصفحة Azure DevOps (`knowledge-ar/05-tools/azure-devops.md`). الأسئلة من 1 إلى 3 تختبر مهام «افعلها بنفسك» الثلاث (`objective: TASK-1` إلى `TASK-3`)؛ وتختبر البقية مفاهيم الأقسام من 1 إلى 6. وهي ليست مأخوذة من أي مادة للجهة المنتجة. المفتاح وأسباب استبعاد الخيارات الخاطئة في `practice-ar/azure-devops.key.md`.

### Q-azure-devops-01
objective: TASK-1 · chapter: 10 · level: K3
stem: تحتاج المهمة 1 إلى أن تتحول خطوة خط الإنتاج إلى اللون الأحمر عند فشل أي اختبار. أي إعداد يحقق ذلك على PublishTestResults@2؟
a) mergeTestResults: true، الذي يدمج عدة ملفات نتائج في تشغيل واحد b) failTaskOnFailedTests: true، الذي يفشل الخطوة عند فشل أي اختبار c) mergeTestResults: false، وهو الافتراضي أصلا ولا يفشل شيئا d) failTaskOnFailedTests: false، وهو الافتراضي أصلا فتبقى الخطوة خضراء
basis: KB#425

### Q-azure-devops-02
objective: TASK-2 · chapter: 10 · level: K3
stem: تشغل المهمة 2 استعلام الخلل المفتوح عبر استدعاء REST المسمى Query By Wiql، ثم يقرأ سكربت حقل Title من الاستجابة. ماذا يجد فيها؟
a) معرفات عناصر العمل فقط، فيجلب استدعاء ثان حقل Title b) معرفات عناصر العمل فقط، فتؤدي إضافة Title إلى SELECT إلى جلبه c) كل حقل في SELECT، فلا حاجة إلى استدعاء ثان d) كل حقل في SELECT، فيفحص استدعاء ثان حقل Title
basis: KB#421

### Q-azure-devops-03
objective: TASK-3 · chapter: 10 · level: K3
stem: تكتب المهمة 3 حالة اختبار تستخدم المعاملين @Coupon@ مع @Discount@ بجدول من صفين. كم مرة يشغل الاختبار اليدوي من هذا الجدول؟
a) مرة واحدة، لأن الجدول يحوي صفا واحدا من القيم b) أربع مرات، مرة لكل صف من جدول من أربعة صفوف c) ثلاث مرات، مرة لكل صف من جدول من ثلاثة صفوف d) مرتين، مرة لكل صف من جدول المعاملات
basis: KB#2087

### Q-azure-devops-04
objective: AZ-SUITES · chapter: 3 · level: K1
stem: ما أنواع مجموعات الاختبار الثلاثة في Azure Test Plans؟
a) ثابتة، ومبنية على المتطلبات، ومبنية على استعلام b) مستويات Basic، Stakeholder، Basic + Test Plans c) قوالب Agile، Scrum، CMMI d) خدمات Boards، Repos، Pipelines
basis: KB#404

### Q-azure-devops-05
objective: AZ-TRACE · chapter: 3 · level: K2
stem: يحتاج قائد إلى عرض تغطية لكل قصة مستخدم. أي نوع من المجموعات يوفر التتبع، ولماذا تقصر الأنواع الأخرى عن ذلك؟
a) مجموعة ثابتة، لأن المجلد اليدوي يتتبع قصصه دون أي رابط b) مجموعة مبنية على استعلام، لأن استعلام عناصر العمل فيها يعاد تشغيله عند كل فتح c) مجموعة مبنية على المتطلبات، لأنها مرتبطة بعنصر في قائمة المهام المتراكمة d) أي نوع من المجموعات، لأن التتبع يعتمد على مستوى الوصول وليس على المجموعة
basis: KB#407

### Q-azure-devops-06
objective: AZ-RUNNER · chapter: 3 · level: K2
stem: تفشل خطوة في Test Runner. ماذا يفعل المختبر ليحصل على خلل يحوي الخطوات والتعليقات سلفا؟
a) يختار Save and close، لتحفظ نتائج الجولة b) يلتقط لقطة شاشة على الخطوة، لتلحق الأدلة بالنتيجة c) يعلق على الخطوة الفاشلة ويختار Create bug، فتضاف الخطوات d) يعلم الخطوة ناجحة، ليتابع التشغيل إلى الخطوة التالية
basis: KB#414

### Q-azure-devops-07
objective: AZ-TRIGGER · chapter: 2 · level: K2
stem: ليس في خط إنتاج YAML قسم trigger. يدفع مطور إلى فرع ميزة. ماذا يحدث، وكيف يعطل ذلك؟
a) يعمل عبر المشغل الضمني للتكامل المستمر (CI) على الفرع الافتراضي فقط؛ ويعطله trigger: none b) يعمل عبر المشغل الضمني للتكامل المستمر (CI) على كل الفروع؛ ويعطله trigger: none c) يعمل عبر المشغل الضمني لطلب السحب على كل الفروع؛ ويعطله pr: none d) يعمل عبر المشغل الضمني لطلب السحب على الفرع الافتراضي فقط؛ ويعطله pr: none
basis: KB#432

### Q-azure-devops-08
objective: AZ-ACCESS · chapter: 2 · level: K2
stem: لا يستطيع مختبر جديد إنشاء خطط اختبار. أي مستوى وصول عليه أن يطلبه من المسؤول، بحسب وثائق مستويات الوصول؟
a) Stakeholder، ويمنح وصولا محدودا مجانيا لعرض العمل ومتابعته b) Basic، ويمنح الوصول إلى Boards، Repos، Pipelines c) Visual Studio subscriber، ويمنح ميزات ترخيص الاشتراك d) Basic + Test Plans، ويضيف Azure Test Plans إلى ميزات Basic
basis: KB#416

### Q-azure-devops-09
objective: AZ-SHARED · chapter: 3 · level: K2
stem: تظهر خطوات تسجيل الدخول في 40 حالة اختبار وتتغير صفحة تسجيل الدخول. ما أكثر الطرق مباشرة لتحديثها كلها دفعة واحدة؟
a) الخطوات المشتركة (Shared Steps)، فيحدث تعديل واحد كل حالة مرتبطة b) الخطوات المشتركة (Shared Steps)، فتحتاج كل حالة اختبار إلى تعديلها الخاص c) المعاملات (Parameters)، فيحدث تعديل واحد كل حالة اختبار مرتبطة d) المعاملات (Parameters)، فتحتاج كل حالة اختبار إلى تعديلها الخاص
basis: KB#411

### Q-azure-devops-10
objective: AZ-FORMAT · chapter: 4 · level: K1
stem: ما صيغ النتائج التي يقبلها PublishTestResults@2، وأيها الافتراضية؟
a) CTest، JUnit، NUnit 2، NUnit 3، TRX، xUnit 2؛ والافتراضية NUnit 3 b) JUnit، NUnit 3، TRX، xUnit 2؛ والافتراضية JUnit c) CTest، JUnit، NUnit 2، NUnit 3، TRX، xUnit 2؛ والافتراضية JUnit d) JUnit، NUnit 3، TRX، xUnit 2؛ والافتراضية TRX
basis: KB#423
