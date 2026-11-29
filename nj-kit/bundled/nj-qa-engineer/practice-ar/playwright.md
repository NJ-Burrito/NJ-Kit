# بنك أسئلة Playwright

عشرة أسئلة أصلية من نوع الاختيار من متعدد لصفحة Playwright (`knowledge-ar/05-tools/playwright.md`). الأسئلة من 1 إلى 3 تختبر مهام «افعلها بنفسك» الثلاث (`objective: TASK-1` إلى `TASK-3`)؛ وتختبر البقية مفاهيم الأقسام من 3 إلى 6. وهي ليست مأخوذة من أي مادة للجهة المنتجة. المفتاح وأسباب استبعاد الخيارات الخاطئة في `practice-ar/playwright.key.md`.

### Q-playwright-01
objective: TASK-1 · chapter: 10 · level: K3
stem: تضيف المهمة 1 مهمة واحدة ثم تتحقق من العداد. أي سطر يتحقق من العداد بالطريقة الموجهة للويب، فيواصل إعادة المحاولة حتى يظهر النص؟
a) expect(page.getByTestId('todo-count')).toContainText('1 item left'); b) expect(await page.getByTestId('todo-count').textContent()).toContain('1 item left'); c) expect(await page.getByTestId('todo-count').isVisible()).toBe(true); d) await expect(page.getByTestId('todo-count')).toContainText('1 item left');
basis: KB#126

### Q-playwright-02
objective: TASK-2 · chapter: 10 · level: K3
stem: في المهمة 2 مهمتان هما "write" و"ship"، ويجب تعليم "ship" وحدها. أي دالة محدد (locator) تختار عنصر القائمة الذي يحمل هذا النص، ليعاد استعمال المحدد المصفى في الحصول على مربع الاختيار بحسب الدور داخله؟
a) page.getByRole('listitem').nth(1) b) page.getByRole('listitem').filter({ hasText: 'ship' }) c) page.getByRole('listitem').first() d) page.getByRole('listitem').last()
basis: KB#2091

### Q-playwright-03
objective: TASK-3 · chapter: 10 · level: K2
stem: تتوقع المهمة 3 عنصري مهام لكن يوجد عنصر واحد فقط. كم من الوقت يعيد التحقق المحاولة بالإعدادات الافتراضية قبل أن يفشل التشغيل؟
a) 5 ثوان، وهي المهلة الافتراضية للتحقق b) 30 ثانية، وهي المهلة الافتراضية للاختبار c) 60 ثانية، وهي المهلة الافتراضية لبدء خادم الويب d) بلا حد، وهي المهلة العامة الافتراضية
basis: KB#1128

### Q-playwright-04
objective: PW-UI · chapter: 3 · level: K1
stem: أي أمر يفتح وضع الواجهة (UI mode) في Playwright بما فيه من وضع المراقبة وعرض السفر عبر الزمن؟
a) npx playwright test --debug، الذي يفتح المفتش (Inspector) b) npx playwright test --ui، الذي يفتح وضع الواجهة c) npx playwright show-report، الذي يفتح تقرير HTML d) npx playwright codegen، الذي يفتح المسجل
basis: KB#128

### Q-playwright-05
objective: PW-RETRY · chapter: 3 · level: K2
stem: لا يضبط فريق retries أبدا ويشغل المجموعة من سطر الأوامر. يفشل اختبار واحد مرة واحدة بسبب صفحة بطيئة. ماذا يحدث لذلك الاختبار؟
a) يعاد مرة واحدة ويبلغ عنه بوصفه غير مستقر (flaky) إذا نجحت الإعادة b) يعاد مرتين، كما في مثال التوثيق لـ CI c) يعاد ثلاث مرات ويبلغ عنه بوصفه غير مستقر إذا نجحت إحداها d) يعمل مرة واحدة فقط ويكون الفشل نهائيا
basis: KB#114

### Q-playwright-06
objective: PW-WORKERS · chapter: 4 · level: K3
stem: يملك حاسوب محمول 8 أنوية منطقية لوحدة المعالجة، ويستخدم سطر الأوامر القيمة الافتراضية للخيار --workers. كم عاملا (worker) يعمل بالتوازي؟
a) 6 عمال، نصف 12 نواة منطقية b) 2 عاملان، نصف 4 أنوية منطقية c) 4 عمال، نصف 8 أنوية منطقية d) 8 عمال، نصف 16 نواة منطقية
basis: KB#116

### Q-playwright-07
objective: PW-TRACE · chapter: 3 · level: K2
stem: أي إعداد للأثر (trace) يسجل أثرا فقط عند إعادة اختبار فاشل للمرة الأولى، وهو ما يوصي به التوثيق على CI؟
a) trace: 'on-first-retry'، الذي يسجل عند إعادة الاختبار للمرة الأولى b) trace: 'retain-on-failure'، الذي يسجل كل تشغيل ويحتفظ بالفاشل منها c) trace: 'on-all-retries'، الذي يسجل عند كل إعادة d) trace: 'retain-on-first-failure'، الذي يحتفظ بالتشغيل الأول إن فشل
basis: KB#122

### Q-playwright-08
objective: PW-AUTH · chapter: 4 · level: K2
stem: مشروع إعداد (setup project) يسجل الدخول ويحفظ الجلسة في playwright/.auth/user.json. ماذا يجب أن يصرح به مشروع المتصفح لتبدأ اختباراته وقد سجل الدخول أصلا؟
a) مدخل webServer، الذي يشغل التطبيق قبل الاختبارات b) forbidOnly، الذي يفشل التشغيل إذا تركت test.only في الشيفرة c) retries، الذي يحدد عدد مرات إعادة الاختبار الفاشل d) dependencies على مشروع الإعداد، وstorageState مضبوطا على الملف المحفوظ
basis: KB#135

### Q-playwright-09
objective: PW-PARALLEL · chapter: 4 · level: K2
stem: يوجد اختباران في الملف نفسه ولا يضبط ملف التهيئة شيئا بشأن التوازي. كيف يعملان؟
a) بالتوازي في عدة عمال، حين تكون fullyParallel مضبوطة على true b) بالترتيب، لكن مع التوقف عند أول فشل، حين يكون وضع describe هو serial c) بالترتيب في العامل نفسه، ما لم يضبط الملف للعمل بالتوازي d) بالتوازي في عدة عمال، حين يكون وضع describe هو parallel
basis: KB#115

### Q-playwright-10
objective: PW-SHARD · chapter: 6 · level: K3
stem: تضم مجموعة 120 اختبارا يمكن تشغيلها بالتوازي، ويشغلها CI في 4 شظايا (shards). كم اختبارا تقريبا تشغل المهمة التي بدأت بالخيار --shard=3/4؟
a) 30 اختبارا، ربع المجموعة b) 40 اختبارا، لأن ثلث المجموعة يذهب إلى كل شظية c) 3 اختبارات، لأن 3 هو رقم الشظية d) 120 اختبارا، لأن كل شظية تشغل المجموعة كلها
basis: KB#121
