# بنك أسئلة Postman

عشرة أسئلة أصلية من نوع الاختيار من متعدد لصفحة Postman (`knowledge-ar/05-tools/postman.md`). الأسئلة من 1 إلى 3 تختبر مهام «افعلها بنفسك» الثلاث (`objective: TASK-1` إلى `TASK-3`)؛ وتختبر البقية مفاهيم الأقسام من 2 إلى 6. وهي ليست مأخوذة من أي مادة للجهة المنتجة. المفتاح وأسباب استبعاد الخيارات الخاطئة في `practice-ar/postman.key.md`.

### Q-postman-01
objective: TASK-1 · chapter: 10 · level: K3
stem: تقرأ المهمة 1 المنشور 1 ويجب أن تتحقق من الحالة ومن أن المنشور يخص المستخدم 1. أي سكربت اختبار يفعل الأمرين؟
a) pm.test("ok", function () { pm.response.to.have.status(200); pm.expect(pm.response.json()).to.be.an("object"); }); b) pm.test("ok", function () { pm.response.to.have.status(200); pm.expect(pm.response.responseTime).to.be.below(2000); }); c) pm.test("ok", function () { pm.response.to.have.status(200); pm.expect(pm.response.json().userId).to.equal(1); }); d) pm.test("ok", function () { pm.expect(pm.response.json().userId).to.equal(1); pm.expect(pm.response.json()).to.have.property("title"); });
basis: KB#159

### Q-postman-02
objective: TASK-2 · chapter: 10 · level: K3
stem: ترسل المهمة 2 طلب POST إلى واجهة API التدريبية، ويجب أن يؤكد الاختبار الحالة 201 التي تثبت أن الكتابة أنشأت موردا. أي سطر يحقق ذلك؟
a) pm.response.to.have.status(204)، الذي يؤكد عدم وجود محتوى b) pm.response.to.have.status(200)، الذي يؤكد نجاحا عاديا c) pm.response.to.have.status(202)، الذي يؤكد أن العمل في الانتظار d) pm.response.to.have.status(201)، الذي يؤكد أن المورد أنشئ
basis: KB#159

### Q-postman-03
objective: TASK-3 · chapter: 10 · level: K3
stem: تشغل المهمة 3 ملف بيانات CSV عبر Newman. أي خيار يأخذ ملف بيانات JSON أو CSV مصدرا لتكرارات التشغيل؟
a) -d / --iteration-data، الذي يأخذ مسار ملف البيانات أو عنوانه b) -n / --iteration-count، الذي يحدد عدد مرات تشغيل المجموعة c) --env-var، الذي يأخذ زوج key=value d) -g / --globals، الذي يأخذ ملف متغيرات عامة
basis: KB#147

### Q-postman-04
objective: PM-NEWMAN-STATUS · chapter: 2 · level: K2
stem: يحفظ فريق مجموعته (collection) من تطبيق Postman الحالي الذي يستخدم صيغة المجموعة v3، ويشغلها بـ Newman في CI. ماذا يكتشف؟
a) يقرأ Newman الصيغة v3، لأن كل إصدار من Postman يكتب صيغة المجموعة نفسها b) لا يقرأ Newman الصيغة v3؛ وواجهة Postman CLI هي المشغل المفضل c) يقرأ Newman الصيغة v3؛ وواجهة Postman CLI مجرد غلاف رقيق حول Newman d) لا يقرأ Newman الصيغة v3؛ وواجهة Postman CLI هي المشغل الأقدم المحتفظ به للخطط القديمة
basis: KB#144

### Q-postman-05
objective: PM-CLI-RUN · chapter: 2 · level: K1
stem: أي أمر يشغل مجموعة بواجهة Postman CLI ويكتب ملف JUnit؟
a) postman collection run <collection> -r cli,junit b) newman run <collection> -r junit c) postman run <collection> --junit d) npx postman <collection> -o junit
basis: KB#155

### Q-postman-06
objective: PM-PRESCRIPT · chapter: 4 · level: K2
stem: سكربت يضيف ترويسة معرف الطلب محفوظ كسكربت ما قبل الطلب على المجموعة. متى يعمل؟
a) مرة واحدة، قبل أول طلب في التشغيل فقط b) قبل أول طلب في كل مجلد فقط c) بعد كل استجابة، مع الاختبارات d) قبل كل طلب في تلك المجموعة، بما فيها المجلدات
basis: KB#161

### Q-postman-07
type: not-stem
objective: PM-REPORTERS · chapter: 4 · level: K2
stem: أي مما يلي ليس مراسلا (reporter) مدمجا في Newman؟
a) junit b) json c) html d) progress
basis: KB#151

### Q-postman-08
objective: PM-BAIL · chapter: 4 · level: K3
stem: تبدأ حزمة دخان بطلب تسجيل دخول. إذا فشل الدخول فكل طلب بعده بلا معنى. أي خيار في Newman يوقف التشغيل عند أول فشل؟
a) --bail folder b) --suppress-exit-code c) --iteration-count 1 d) --bail failure
basis: KB#150

### Q-postman-09
objective: PM-PLAN · chapter: 2 · level: K2
stem: يطلب منك مدير دعوة زميلين إلى مساحة عمل مشتركة في الخطة المجانية (Free). ماذا يقول توثيق Postman؟
a) نعم: تسمح الخطة المجانية بما يصل إلى ثلاثة مستخدمين في الفريق b) نعم: تسمح الخطة المجانية بمستخدمين دون أدوار مسؤول c) لا: الخطة المجانية لمستخدم واحد ولا تنشئ فريقا d) لا: تتيح الخطة المجانية لمستخدم واحد دعوة مشاهدين فقط، دون محررين
basis: KB#157

### Q-postman-10
objective: PM-FOLDER · chapter: 4 · level: K3
stem: في مجموعة المجلدات Orders وCustomers وReports. أي أمر يشغل Orders وCustomers فقط؟
a) newman run c.json --folder "Orders,Customers,Reports" b) newman run c.json --skip "Reports" c) newman run c.json -d "Orders" -d "Customers" d) newman run c.json --folder "Orders" --folder "Customers"
basis: KB#149
