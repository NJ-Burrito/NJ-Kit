# بنك أسئلة JMeter

عشرة أسئلة أصلية من نوع الاختيار من متعدد لصفحة JMeter (`knowledge-ar/05-tools/jmeter.md`). الأسئلة من 1 إلى 3 تختبر مهام «افعلها بنفسك» الثلاث (`objective: TASK-1` إلى `TASK-3`)؛ وتختبر البقية مفاهيم الأقسام من 2 إلى 6. وهي ليست مأخوذة من أي مادة للجهة المنتجة. المفتاح وأسباب استبعاد الخيارات الخاطئة في `practice-ar/jmeter.key.md`.

### Q-jmeter-01
objective: TASK-1 · chapter: 10 · level: K3
stem: يجب أن تفشل المهمة 1 العينة ما لم يرد الخادم برمز الحالة 200. أي إعداد في Response Assertion يحقق ذلك؟
a) Response Code، بالقاعدة Matches والنمط 2\d\d b) Response Body، بالقاعدة Contains والنمط "status":"ok" c) Response Code، بالقاعدة Equals والنمط 200 d) Response Headers، بالقاعدة Contains والنمط application/json
basis: KB#2089

### Q-jmeter-02
objective: TASK-2 · chapter: 10 · level: K3
stem: تستخدم المهمة 2 مجموعة خيوط (Thread Group) من 5 خيوط وعدد تكرار 2، وفيها طلب HTTP Request واحد. كم مستخدما تحاكي مجموعة الخيوط؟
a) 5 مستخدمين، يحددهم حقل Number of Threads b) 10 مستخدمين، من 5 خيوط × 2 تكرار c) 2 مستخدمين، يحددهم عدد التكرار d) 1 مستخدم، لأن هناك طلب HTTP Request واحدا
basis: KB#174

### Q-jmeter-03
objective: TASK-3 · chapter: 10 · level: K2
stem: في المهمة 3 يتوقع Response Assertion الرمز 404 لكن الخادم يرد بالرمز 200. وإجراء مجموعة الخيوط بعد خطأ العينة مضبوط على Continue. كيف يسجل JMeter ذلك؟
a) يتوقف الخيط، حين يكون الإجراء بعد خطأ العينة Stop Thread b) تبقى العينة ناجحة، حين يكون التحقق معطلا c) يتوقف الاختبار، حين يكون الإجراء بعد خطأ العينة Stop Test d) تعلم العينة فاشلة وتحتسب في نسبة الأخطاء، ويستمر التشغيل
basis: KB#2090

### Q-jmeter-04
objective: JM-SETUP · chapter: 2 · level: K1
stem: أي إصدارات Java تشغل إصدار JMeter المذكور في هذه الصفحة؟
a) Java 17 أو أعلى، كما في تطبيق سطح المكتب ZAP b) Java 8 أو أعلى، كما في إصدار JMeter هذا c) Java 11 أو أعلى، كما في Selenium Grid d) Java 21 أو أعلى، كما في أحدث إصدارات Gradle
basis: KB#169

### Q-jmeter-05
objective: JM-RAMP · chapter: 3 · level: K3
stem: تضم مجموعة الخيوط 20 خيطا وفترة تصاعد (ramp-up) قدرها 60 ثانية. كم تبعد بداية كل خيط عن الذي قبله؟
a) 6 ثوان، من 10 خيوط في 60 ثانية b) 5 ثوان، من 12 خيطا في 60 ثانية c) 3 ثوان، من 20 خيطا في 60 ثانية d) 1 ثانية، من 60 خيطا في 60 ثانية
basis: KB#175

### Q-jmeter-06
objective: JM-CLI · chapter: 3 · level: K2
stem: أي وضع تشغيل يسميه توثيق JMeter لتنفيذ اختبار الحمل نفسه، في مقابل بناء السكربت؟
a) وضع GUI، لإنشاء السكربت وتنقيحه b) وضع المسجل، لالتقاط سكربت من متصفح c) توليد لوحة HTML، لرسم ملف النتائج d) وضع CLI، لتنفيذ اختبار الحمل
basis: KB#190

### Q-jmeter-07
objective: JM-EXTRACT · chapter: 4 · level: K2
stem: أي من هذه المواضع يذكره Component Reference للمستخرج JSON Extractor؟
a) توضع Thread Group تحت Test Plan b) يوضع JSON Extractor تحت عينة HTTP c) يوضع HTTP Request تحت Thread Group d) يوضع Listener تحت Test Plan أو Thread Group أو عينة
basis: KB#185

### Q-jmeter-08
objective: JM-CSV · chapter: 3 · level: K2
stem: يجب أن يسجل كل خيط الدخول بمستخدم مختلف مأخوذ من قائمة محفوظة في ملف. أي عنصر يوفر تلك القيم؟
a) CSV Data Set Config، الذي يقرأ أسطر ملف إلى متغيرات b) Counter، الذي يعطي كل تكرار رقما متزايدا c) Random Variable، الذي يسحب رقما عشوائيا إلى متغير d) User Defined Variables، الذي يضع قيما ثابتة مرة واحدة للخطة
basis: KB#2074

### Q-jmeter-09
objective: JM-PLUGIN · chapter: 2 · level: K2
stem: أين يوضع ملف jar الخاص بالإضافة في مجلد JMeter؟
a) bin، الذي يحوي سكربتات التشغيل وjmeter.properties b) lib، الذي يحوي ملفات jar المساعدة التي يستخدمها JMeter نفسه c) lib/junit، الذي يحوي ملفات jar الخاصة باختبارات JUnit d) lib/ext، الذي يحوي ملفات jar للإضافات والمكونات
basis: KB#200

### Q-jmeter-10
objective: JM-PROPS · chapter: 3 · level: K2
stem: ماذا يفعل الخيار -Jthreads=100 في سطر الأوامر؟
a) يعرف خاصية محلية، تقرؤها الخطة بالدالة __P b) يعرف خاصية ويرسلها إلى كل خادم بعيد، كما يفعل الخيار -G c) يضبط خاصية نظام في Java، كما يفعل الخيار -D d) يضبط متغيرا في الخطة، تقرؤه الخطة بالصيغة ${threads}
basis: KB#198
