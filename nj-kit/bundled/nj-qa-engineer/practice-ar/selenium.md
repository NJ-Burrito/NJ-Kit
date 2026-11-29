# بنك أسئلة Selenium

عشرة أسئلة أصلية من نوع الاختيار من متعدد لصفحة Selenium (`knowledge-ar/05-tools/selenium.md`). الأسئلة من 1 إلى 3 تختبر مهام «افعلها بنفسك» الثلاث (`objective: TASK-1` إلى `TASK-3`)؛ وتختبر البقية مفاهيم الأقسام من 2 إلى 4. وهي ليست مأخوذة من أي مادة للجهة المنتجة. المفتاح وأسباب استبعاد الخيارات الخاطئة في `practice-ar/selenium.key.md`.

### Q-selenium-01
objective: TASK-1 · chapter: 10 · level: K3
stem: ترسل المهمة 1 النموذج ويجب أن تقرأ رسالة التأكيد. لكي يتفاعل Selenium مع العنصر ذي المعرف message، ما الذي يجب أن يتحقق فيه؟
a) أن يكون موجودا في الصفحة، حتى لو كان مخفيا b) أن يكون مفعلا، سواء كان معروضا أم لا c) أن يكون موجودا ومعروضا في الصفحة معا d) أن يكون معروضا، بعد نقرة تمنحه التركيز
basis: KB#2092

### Q-selenium-02
objective: TASK-2 · chapter: 10 · level: K3
stem: يجب في المهمة 2 اختيار خيار القائمة المنسدلة المسماة my-select بالنص الذي يظهر على الشاشة، "Two". أي شيفرة تفعل ذلك؟
a) Select(driver.find_element(By.NAME, "my-select")).select_by_value("2") b) Select(driver.find_element(By.NAME, "my-select")).select_by_visible_text("Two") c) Select(driver.find_element(By.NAME, "my-select")).select_by_index(2) d) Select(driver.find_element(By.NAME, "my-select")).select_by_visible_text("2")
basis: KB#2077

### Q-selenium-03
objective: TASK-3 · chapter: 10 · level: K2
stem: تستخدم المهمة 3 انتظارا صريحا (explicit wait) مدته ثانيتان لعنصر غير موجود. أي استثناء يبلغ عنه التشغيل؟
a) TimeoutException، ويرفع عند انتهاء انتظار صريح b) NoSuchElementException، ويرفع عند انتهاء انتظار ضمني c) InvalidSelectorException، ويرفع عند خطأ في صياغة محدد داخل انتظار d) ElementNotInteractableException، ويرفع عندما لا يمكن استخدام عنصر وجد
basis: concept: §task-3

### Q-selenium-04
objective: SEL-IMPLICIT · chapter: 4 · level: K1
stem: ما القيمة الافتراضية للانتظار الضمني (implicit wait)؟
a) 0.5 ثانية، وهي فاصل الاستطلاع في الانتظار الصريح b) 30 ثانية، وهي مهلة السكربت الافتراضية c) 300 ثانية، وهي مهلة تحميل الصفحة الافتراضية d) 0 ثانية، فلا ينتظر البحث عن العنصر
basis: KB#380

### Q-selenium-05
objective: SEL-MIX · chapter: 4 · level: K2
stem: تضبط مجموعة implicitly_wait(10) مرة واحدة وتستخدم أيضا WebDriverWait(driver, 5) في اختبارات كثيرة. بعض الانتظارات تطول أكثر مما ضبطه أحد. ماذا يقول توثيق Selenium عن الجمع بين الاثنين؟
a) الجمع بين الانتظارين قد يسبب أزمنة انتظار لا يمكن التنبؤ بها b) الانتظار الصريح يستطلع شرطا حتى انتهاء مهلته c) الانتظار الضمني يسري على كل بحث عن عنصر في الجلسة d) الفئة Wait تنتظر افتراضيا أن يوجد العنصر
basis: KB#382

### Q-selenium-06
type: not-stem
objective: SEL-LOCATORS · chapter: 4 · level: K1
stem: أي مما يلي ليس من استراتيجيات تحديد العناصر (locators) التي يدعمها Selenium؟
a) اسم الوسم (tag name) b) نص الرابط (link text) c) النص المرئي (visible text) d) جزء من نص الرابط (partial link text)
basis: KB#390

### Q-selenium-07
objective: SEL-RELATIVE · chapter: 4 · level: K3
stem: حقل بلا معرف، لكنه على بعد 20 px من زر معرفه save، في اتجاه غير محدد. أي محدد نسبي يجده؟
a) locate_with(By.TAG_NAME, "input").above({By.ID: "save"}) b) locate_with(By.TAG_NAME, "input").to_left_of({By.ID: "save"}) c) locate_with(By.TAG_NAME, "input").near({By.ID: "save"}) d) locate_with(By.TAG_NAME, "input").below({By.ID: "save"})
basis: KB#392

### Q-selenium-08
objective: SEL-MANAGER · chapter: 2 · level: K2
stem: يشغل مختبر webdriver.Chrome() دون أي مشغل (driver) مثبت في PATH. ماذا يحدث؟
a) يرسل Selenium Grid بوضع Hub وNode الجلسة إلى عقدة b) يجلب Selenium Manager مشغلا مطابقا وتبدأ الجلسة c) يمرر كائن Service مسار المشغل وخيارات السجل d) يمرر ChromeOptions وسائط المتصفح والقدرات
basis: KB#356

### Q-selenium-09
objective: SEL-STATS · chapter: 2 · level: K2
stem: يحظر مصرف البرمجيات التي ترسل إحصاءات الاستخدام. أي إعداد يمنع Selenium Manager من إرسالها؟
a) وسيط Chrome المسمى --headless=new، الذي يسكت الشبكة أيضا b) الخيار enable_bidi مولفا على True، الذي يمرر الحركة عبر المتصفح c) مجلد ذاكرة المشغلات المؤقتة مولفا على ~/.cache/selenium d) متغير البيئة SE_AVOID_STATS مولفا على true
basis: KB#368

### Q-selenium-10
objective: SEL-GRID · chapter: 4 · level: K3
stem: يشغل فريق Selenium Grid بوضع Standalone على جهاز البناء ويريد أن يستخدمه اختبار على الجهاز نفسه. على أي عنوان يستمع Grid افتراضيا؟
a) http://localhost:4444، وهو العنوان الذي تتصل به الاختبارات b) http://localhost:4444/ui، وهو واجهة ويب لـ Grid c) http://localhost:4444/status، وهو نقطة نهاية حالة Grid d) http://localhost:4444/graphql، وهو نقطة نهاية GraphQL لـ Grid
basis: KB#394
