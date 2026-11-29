# بنك أسئلة ZAP

عشرة أسئلة أصلية من نوع الاختيار من متعدد لصفحة ZAP (`knowledge-ar/05-tools/owasp-zap.md`). الأسئلة من 1 إلى 3 تختبر مهام «افعلها بنفسك» الثلاث (`objective: TASK-1` إلى `TASK-3`)؛ وتختبر البقية مفاهيم الأقسام من 2 إلى 6. وهي ليست مأخوذة من أي مادة للجهة المنتجة. المفتاح وأسباب استبعاد الخيارات الخاطئة في `practice-ar/owasp-zap.key.md`.

### Q-owasp-zap-01
objective: TASK-1 · chapter: 10 · level: K3
stem: تشغل المهمة 1 السكربت zap-baseline.py على موقع. يبلغ الفحص عن بضعة تنبيهات WARN ولا يبلغ عن أي FAIL. أي رمز خروج يعيده السكربت؟
a) 1، وجد تنبيه FAIL واحد على الأقل b) 3، توقف الفحص بفشل آخر c) 0، نجحت كل الفحوص دون أي تنبيه d) 2، وجد تنبيه WARN واحد على الأقل ولا FAIL
basis: KB#558

### Q-owasp-zap-02
objective: TASK-2 · chapter: 10 · level: K3
stem: يجب في المهمة 2 أن يفشل الفحص الأساسي عند القاعدة 10021. أي تغيير في ملف القواعد، الممرر بالخيار -c، يحقق ذلك؟
a) ضبط القاعدة 10021 على IGNORE b) ضبط القاعدة 10021 على INFO c) ضبط القاعدة 10021 على FAIL d) حذف القاعدة 10021 من الملف
basis: KB#557

### Q-owasp-zap-03
objective: TASK-3 · chapter: 10 · level: K2
stem: تشغل المهمة 3 السكربت zap-api-scan.py مع الخيار -S. ماذا يغير هذا الخيار؟
a) يتخطى الفحص النشط ويشغل فحصا أساسيا بدلا منه b) يختار صيغة SOAP لتعريف الواجهة c) يضم قواعد الفحص ألفا (alpha) إلى التشغيل d) يكتب تقرير HTML في الملف الذي يليه
basis: KB#562

### Q-owasp-zap-04
objective: ZAP-SETUP · chapter: 2 · level: K1
stem: أي إصدار من Java يحتاجه إصدار سطح المكتب لـ ZAP على Windows؟
a) Java 8 أو أعلى b) Java 11 أو أعلى c) Java 17 أو أعلى d) Java 21 أو أعلى
basis: KB#549

### Q-owasp-zap-05
objective: ZAP-BASELINE · chapter: 3 · level: K2
stem: ماذا يفعل الفحص الأساسي (baseline) في ZAP بالإعداد الافتراضي؟
a) يشغل العنكبوت (spider) 1 دقيقة، وينتظر الفحص السلبي، ولا يرسل هجمات b) يشغل العنكبوت بلا حد زمني، ثم فحصا نشطا لكل عنوان URL c) يستورد تعريف واجهة API، ثم يفحص بنشاط نقاط النهاية المذكورة فيه d) يشغل العنكبوت 10 دقائق، وينتظر الفحص السلبي، ولا يرسل هجمات
basis: KB#556

### Q-owasp-zap-06
objective: ZAP-BASELINE · chapter: 3 · level: K2
stem: يشغل فريق سكربت الفحص الأساسي دون ملف تهيئة. كيف تبلغ تنبيهاته؟
a) FAIL للتنبيهات عالية الخطورة وWARN لبقيتها b) WARN لكل تنبيه، مهما كانت خطورته c) INFO لكل تنبيه، ويبقى في ملف التقرير فقط d) IGNORE لكل تنبيه، فلا يصل أي منها إلى وحدة التحكم
basis: KB#557

### Q-owasp-zap-07
objective: ZAP-SCANS · chapter: 4 · level: K2
stem: أي فحص يصفه التوثيق بأنه مخصص لـ CI/CD، حتى على مواقع الإنتاج، لأنه لا يجري هجمات نشطة؟
a) الفحص الأساسي، zap-baseline.py b) الفحص الكامل، zap-full-scan.py c) فحص واجهة API، zap-api-scan.py d) خطة Automation Framework، zap.sh -autorun
basis: KB#556

### Q-owasp-zap-08
objective: ZAP-PASSIVE · chapter: 4 · level: K2
stem: أي نوع من فحص ZAP ينظر فقط إلى الرسائل التي تمر أصلا عبر الوكيل (proxy) ولا يغيرها أبدا؟
a) الفحص النشط، قاعدة بعد قاعدة b) الفزينغ (fuzzing)، حمولة بعد حمولة c) التصفح القسري، مسارا بعد مسار d) الفحص السلبي، رسالة بعد رسالة
basis: KB#565

### Q-owasp-zap-09
objective: ZAP-CONTEXT · chapter: 4 · level: K2
stem: كيف تطابق التعبيرات النمطية (regex) لسياق ZAP عناوين URL في Sites Tree؟
a) مع المسار فقط، فيضيف ZAP المضيف b) مع عنوان URL كاملا، فيجب أن يغطيه التعبير كله c) مع بداية العنوان، فتكفي البادئة d) مع اسم المضيف فقط، فتهمل المسارات
basis: KB#568

### Q-owasp-zap-10
objective: ZAP-AF · chapter: 4 · level: K2
stem: في خطة Automation Framework، أي رمز خروج تستخدمه المهمة exitStatus لنتيجة بمستوى تحذير حين تبقى معاملاتها على قيمها الافتراضية؟
a) 0، وهو الافتراضي لـ okExitValue b) 1، وهو الافتراضي لـ errorExitValue c) 2، وهو الافتراضي لـ warnExitValue d) 3، وهو رمز سكربت الفحص الأساسي لفشل آخر
basis: KB#575
