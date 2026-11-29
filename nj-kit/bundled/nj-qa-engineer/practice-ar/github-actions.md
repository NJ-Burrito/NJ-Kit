# بنك أسئلة GitHub Actions

عشرة أسئلة أصلية من نوع الاختيار من متعدد لصفحة Git مع GitHub Actions (`knowledge-ar/05-tools/github-actions.md`). الأسئلة من 1 إلى 3 تختبر مهام «افعلها بنفسك» الثلاث (`objective: TASK-1` إلى `TASK-3`)؛ وتختبر البقية مفاهيم الأقسام من 3 إلى 6. وهي ليست مأخوذة من أي مادة للجهة المنتجة. المفتاح وأسباب استبعاد الخيارات الخاطئة في `practice-ar/github-actions.key.md`.

### Q-github-actions-01
objective: TASK-1 · chapter: 10 · level: K3
stem: تحتاج المهمة 1 إلى أن يبدأ سير العمل عند الدفع وعند طلبات السحب وكذلك يدويا من تبويب Actions. أي كتلة مشغلات تحقق ذلك؟
a) on: push، pull_request، schedule b) on: push، pull_request، workflow_run c) on: push، pull_request، workflow_dispatch d) on: push، pull_request، release
basis: KB#949

### Q-github-actions-02
objective: TASK-2 · chapter: 10 · level: K3
stem: في المهمة 2 يجب أن تعمل مهمة summary بعد unit مع e2e حتى لو فشلت إحداهما. أي إعداد على مهمة summary يحقق ذلك؟
a) needs: [unit, e2e] مع if: ${{ always() }} b) needs: [unit, e2e] مع if: ${{ success() }} c) if: ${{ always() }} وحدها دون قائمة needs d) if: ${{ success() }} وحدها دون قائمة needs
basis: KB#944

### Q-github-actions-03
objective: TASK-3 · chapter: 10 · level: K2
stem: تعطي المهمة 3 المهمة e2e السطر needs: uint، وهو خطأ إملائي. ماذا يتوقع needs في هذا السطر؟
a) أسماء مهام في سير العمل نفسه يجب أن تبدأ أولا b) أسماء خطوات في المهمة نفسها يجب أن تنجح أولا c) أسماء خطوات في المهمة نفسها يجب أن تبدأ أولا d) أسماء مهام في سير العمل نفسه يجب أن تنجح أولا
basis: KB#943

### Q-github-actions-04
objective: GHA-FILE · chapter: 2 · level: K1
stem: أين يجب حفظ ملف سير عمل GitHub Actions في المستودع لتشغله GitHub؟
a) في المجلد .github/actions من المستودع b) في المجلد .github/workflows من المستودع c) في مجلد workflows في جذر المستودع d) في مجلد actions في جذر المستودع
basis: KB#941

### Q-github-actions-05
objective: GHA-CRON · chapter: 4 · level: K3
stem: يعمل فريق بتوقيت UTC+3 ويريد أن ينطلق مشغل schedule اليومي في الساعة 09:00 بالتوقيت المحلي، مع سلوك المنطقة الزمنية الافتراضي. أي تعبير cron يحقق ذلك؟
a) 0 6 * * * b) 0 12 * * * c) 0 6 * * 1-5 d) 0 12 * * 1-5
basis: KB#948

### Q-github-actions-06
objective: GHA-SECRETS · chapter: 4 · level: K2
stem: يشغل طلب سحب من مستودع متفرع (fork) سير عمل الاختبار، وتفشل خطوة الدخول لأن كلمة المرور فارغة. ما السبب الأرجح؟
a) أسرار البيئة تصل إلى المهام التي تسمي البيئة فقط b) سير العمل القابل لإعادة الاستخدام لا يحصل على الأسرار إلا إذا مررها المستدعي c) الأسرار، عدا GITHUB_TOKEN، لا تمرر إلى سير عمل يشغله فرع متفرع d) أسرار المؤسسة تصل إلى المستودعات المختارة في إعدادات السر فقط
basis: KB#959

### Q-github-actions-07
objective: GHA-MATRIX · chapter: 4 · level: K2
stem: مهمة مصفوفة ضبط فيها fail-fast على true. تفشل إحدى التركيبات والأخرى ما زالت تعمل. ماذا يحدث للتركيبات الجارية؟
a) تلغى، لأن max-parallel مضبوط للمصفوفة b) تستمر، لأن fail-fast قيمته true للمصفوفة c) تستمر، لأن max-parallel مضبوط للمصفوفة d) تلغى، لأن fail-fast قيمته true
basis: KB#966

### Q-github-actions-08
objective: GHA-SERVICES · chapter: 4 · level: K2
stem: تعلن مهمة حاوية خدمة Redis ضمن services وتعمل على منفذ تشغيل Windows. ماذا تقول الوثائق عن ذلك؟
a) يجب أن تستخدم المهمة منفذ Windows، لأن بناء .NET Framework غير مدعوم على Linux b) يجب أن تستخدم المهمة منفذ Linux، لأن حاويات الخدمة غير مدعومة على Windows c) يجب أن تستخدم المهمة منفذ macOS، لأن بناء Xcode غير مدعوم على غيره d) يجب أن تستخدم المهمة منفذا مستضافا ذاتيا، لأن الشبكة الخاصة خارج متناول المنافذ المستضافة
basis: KB#946

### Q-github-actions-09
objective: GHA-CONCURRENCY · chapter: 4 · level: K2
stem: يدفع مطور ثلاثة إيداعات في دقيقة، ويستخدم سير العمل مجموعة concurrency مع ضبط cancel-in-progress على true. ماذا يحدث للتشغيلات الأقدم في تلك المجموعة؟
a) تلغى التشغيلات الأقدم، ويستمر التشغيل الأحدث b) تلغى التشغيلات الأقدم، وينتظر التشغيل الأحدث في الطابور c) تستمر التشغيلات الأقدم، ويبدأ التشغيل الأحدث فورا d) تستمر التشغيلات الأقدم، وينتظر التشغيل الأحدث في الطابور
basis: KB#947

### Q-github-actions-10
objective: GHA-GATE · chapter: 3 · level: K2
stem: يريد الفريق أن يمنع تشغيل اختبار أحمر دمج طلب سحب في main. ما الذي يجب إعداده؟
a) قاعدة مراجعة مطلوبة على الفرع الرئيسي المحمي b) فحص حالة مطلوب على فرع ميزة غير محمي c) فحص حالة مطلوب على الفرع الرئيسي المحمي d) قاعدة مراجعة مطلوبة على فرع ميزة غير محمي
basis: KB#962
