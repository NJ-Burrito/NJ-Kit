<!-- en-sha: 7e280f9cdd06a6e8bf3e14a44ce0483a6a33b5ce -->
# Jira وإدارة الاختبار (test management): Xray، Zephyr Scale — نظرة عامة

> **الحالة:** وثائق Jira Cloud ووثائق Xray Cloud غير مؤرخة، لذلك لا يسجل لها إصدار (غير مؤكد). أعلنت Atlassian أن نهاية العمر الافتراضي لمنتج Jira Software Data Center هي 28 مارس 2029 [KB#462]؛ ولم يعد بإمكان العملاء الجدد شراء اشتراكات Data Center جديدة منذ 30 مارس 2026 [KB#465].
> **المستوى:** أداة (تتبع المهام والبلاغات + إدارة الاختبار) · **آخر تحقق:** 2026-10-15

## 1. ما هي الأداة ومتى تستخدمها

Jira أداة لتتبع البلاغات (issue tracker) من Atlassian. يمكن لعنصر العمل (work item) في Jira Cloud أن يمثل خللا برمجيا، أو مهمة مشروع، أو نموذج طلب إجازة [KB#436]، ولذلك تتبع الأداة نفسها القصص والخلل والمهام [KB#437]. يحدد *نوع العمل (work type)* (كان يسمى سابقا "issue type") نوع المهمة بتسجيل المعلومات ذات الصلة في حقوله الفريدة [KB#438]؛ وفي المشاريع المدارة من الشركة تعمل أنواع العمل أيضا كوسوم تساعد على ترتيب المهام وإعداد التقارير عنها [KB#439].

لا تدير Jira نفسها **حالات الاختبار (test cases)** ولا جولات الاختبار ولا التغطية. لذلك تضيف الفرق تطبيقا من متجر Atlassian Marketplace. وفيما يلي تطبيقان شائعان:

- **Xray** يضيف أنواع البلاغات الآتية: `Test`، `Test Set`، `Precondition`، `Test Plan`، `Test Execution` [KB#472][KB#474][KB#476][KB#479]، مع أنواع الاختبار: Manual، Generic، Cucumber [KB#467].
- **Zephyr Scale** (Cloud، الاسم السابق TM4J) يضيف مكتبة اختبارات، ودورات اختبار، وخطط اختبار، مع روابط Jira في قسم إمكانية التتبع (Traceability) [KB#494][KB#496][KB#499][KB#501].

| الحاجة | Jira وحده | Jira + Xray | Jira + Zephyr Scale |
|---|---|---|---|
| تتبع الخلل والقصص | نعم | نعم | نعم |
| حالات اختبار قابلة لإعادة الاستخدام، والتنفيذات | لا | نعم، كعناصر Jira | نعم، في مكتبة اختبارات [KB#499] |
| تغطية المتطلب | روابط يدوية فقط | تعتمد حالة تغطية الاختبار على الاختبارات المرتبطة [KB#492] | قسم إمكانية التتبع [KB#501] |
| استيراد نتائج الأتمتة | لا | استيراد REST: JUnit، Cucumber [KB#487][KB#490] | غير مؤكد هنا (لم يجر جلب نقاط نهاية REST) |

**استخدم Jira عندما** تتبع مؤسستك عملها في Atlassian. **أضف Xray أو Zephyr عندما** تحتاج إلى حالات اختبار وتنفيذات وإمكانية تتبع داخل Jira. إذا كان الفريق يعمل على Azure DevOps فراجع صفحة Azure DevOps بدلا من هذه الصفحة. لا يمكن إجراء مقارنة محايدة تتجاوز الصفوف أعلاه من المصادر التي جرى جلبها (التسعير وتكافؤ الميزات: غير مؤكد).

## 2. الإعداد

**ما تحتاجه.** موقع Jira Cloud، ومشروع (space)، وصلاحية لإنشاء عناصر العمل فيه. يحتاج طلب REST الذي ينشئ بلاغا إلى صلاحية Create issues في المشروع المستهدف [KB#451]. أما Xray أو Zephyr فيثبته المسؤول من Atlassian Marketplace. أما Data Center (المستضاف ذاتيا) فيسير نحو نهاية عمره الافتراضي [KB#462][KB#465]، لذلك ينبغي أن يستهدف التعلم الجديد Cloud.

**الوصول عبر API.** تستخدم المصادقة الأساسية (basic authentication) في Jira Cloud REST API عنوان البريد الإلكتروني لحساب Atlassian ورمز API [KB#460]. أنشئ الرمز من إعدادات أمان حسابك في Atlassian، واحفظه كسر في بيئة التكامل المستمر (CI)، ولا تضعه في المستودع أبدا. يملك Xray Cloud واجهة REST API خاصة به: عنوان أساسي عام هو `https://xray.cloud.getxray.app/` مع نقاط نهاية إقليمية للنشرات التي تستخدم إقامة البيانات (استخدم العنوان الذي يطابق إقليم Xray لديك) [KB#481]؛ تحصل على الرمز من Client Id ومن Client Secret، وتنتهي صلاحيته بعد 24 ساعة [KB#483]. حد المعدل هو 300 طلب كل 5 دقائق في إصدار Xray Standard، و1000 طلب في إصدار Xray Enterprise [KB#485].

**نظام Windows وبيئة CI.** كل ما هنا تطبيق ويب أو طلب REST، لذلك يكفي `curl` على Windows (PowerShell أو Git Bash) لتجربة الأمثلة.

## 3. دليل خطوة بخطوة

**الهدف:** الإبلاغ عن خلل مع الدليل، وربطه بقصته، ثم عرض نتائج الأتمتة في Jira.

**الخطوة 1. اكتب الخلل.** أنشئ عنصر عمل من نوع Bug في المشروع. يتضمن تقرير الخلل الذي يتصرف المطورون بناء عليه: عنوانا يذكر العرض والمكان (*Coupon applied twice after page refresh*)، والبيئة والبناء، وخطوات مرقمة، و"النتيجة المتوقعة" مقابل "النتيجة الفعلية"، والدليل، ورابطا إلى القصة التي يكسرها. الأولوية حقل قياسي (تستخدمه الاستعلامات، مثلا `priority = High` [KB#449]). حقل الخطورة (*severity*) ليس جزءا من الوثائق التي جرى جلبها هنا؛ تضيف فرق كثيرة حقلا مخصصا له (غير مؤكد).

**الخطوة 2. أرفق الدليل.** من الواجهة، اسحب لقطة الشاشة أو التسجيل إلى عنصر العمل. ومن واجهة API، ترسل المرفقات إلى `/rest/api/3/issue/{issueIdOrKey}/attachments` [KB#455] بصيغة multipart/form-data، مع وضع الملف في حقل نموذج اسمه `file` والترويسة `X-Atlassian-Token: no-check` [KB#453]:

```bash
curl --location --request POST \
  'https://your-domain.atlassian.net/rest/api/3/issue/SHOP-231/attachments' \
  -u "qa@example.com:$JIRA_API_TOKEN" \
  -H 'X-Atlassian-Token: no-check' \
  -F 'file=@screenshot.png'
```

تتبع صيغة `-u` قاعدة المصادقة الأساسية: البريد الإلكتروني ورمز API [KB#460].

**الخطوة 3. اربط الخلل بالقصة.** في عنصر العمل اختر *Link work item*، وعلاقة *is caused by* / *relates to* (تختلف الأسماء بحسب أنواع الروابط في موقعك؛ غير مؤكد). واحتفظ بمفتاح القصة في عنوان الخلل أيضا إذا كانت عوامل التصفية لدى فريقك تعتمد عليه.

**الخطوة 4. انقل الخلل عبر سير العمل.** يحدد سير العمل (workflow) الخطوات والحالات التي يمكن أن تمر بها المهمة، ويعرف العملية [KB#440]. والانتقالات (transitions) هي الإجراءات التي تنقل عنصر العمل بين الحالات [KB#441]. المسار المعتاد للخلل: *Open > In Progress > In Review > Ready for QA > Done*، مع *Re-opened* عندما تفشل إعادة الاختبار. وقد يختلف موقعك.

**الخطوة 5. ابحث عن عملك باستخدام JQL.** راجع قسم JQL أدناه.

**الخطوة 6. استورد نتائج الأتمتة إلى Xray.** بعد أن ينتج تشغيل Playwright أو أي تشغيل آخر الملف `junit.xml`، أرسله إلى Xray Cloud. مسار نقطة الاستيراد هو `/api/v1/import/execution/junit` مع `projectKey` كمعامل للاستعلام [KB#487]:

```bash
curl --request POST \
  -H "Authorization: Bearer $token" \
  --data @"junit.xml" \
  "https://xray.cloud.getxray.app/api/v1/import/execution/junit?projectKey=SHOP"
```

يرسل مثال curl في الوثائق ملف XML مع رمز الحامل (bearer token)، وتظهر طريقة HTTP في المثال لا في النص (تحقق من الصفحة الخاصة بإصدار Xray لديك). وتذهب نتائج Cucumber JSON إلى `/api/v1/import/execution/cucumber/multipart` [KB#490]. ينشئ Xray أو يعدل تنفيذ اختبار (Test Execution) يحتوي على النتائج.

## 4. الميزات الأساسية مع أمثلة

### 4.1 لغة استعلام Jira (JQL)
يصفي JQL عناصر العمل. أمثلة من وثائق Atlassian:

```
type = Bug
priority = High
status in (Done, Duplicate) and statusCategory = Done ORDER BY assignee
fixVersion in unreleasedVersions() OR fixVersion is empty
```

يعثر `type = Bug` على عناصر العمل التي نوع عملها Bug [KB#694]، ويصفي `priority = High` حسب الأولوية [KB#449]؛ أما صيغة `status in (...)` فتسرد الحالات المكتملة [KB#692]؛ ويختار `fixVersion in unreleasedVersions() OR fixVersion is empty` عناصر العمل غير المجدولة أو التي تنتمي إلى إصدارات لم تطلق بعد [KB#693]. يجمع استعلام QA مفيد هذه الشروط معا (هذا المزيج مبني على الحقول أعلاه، وليس منقولا من الوثائق):

```
project = SHOP AND type = Bug AND priority = High AND statusCategory != Done ORDER BY created DESC
```

في مرجع REST v3 توسم عملية 'Search for issues using JQL (GET)' بعبارة 'Currently being removed'، والبحث المحسن عبر JQL متاح على `/rest/api/3/search/jql` [KB#458].

**افحص استعلاما دون موقع Jira.** الأداة `samples/jira/tasks/jqlcheck.py` في هذا المشروع مدقق صياغة صغير، وليست Jira: تقبل عبارات بصيغة `field operator value`، و`AND` و`OR` و`NOT`، والأقواس، وقوائم `in (...)`، و`is empty`، والدوال مثل `unreleasedVersions()`، و`ORDER BY`، وتطبع الاستعلام بعد توحيد صيغته، وتخرج برمز 1 عند وجود خطأ في الصياغة. وهي لا تعرف حقول موقعك، لذلك يعني التحليل السليم أن الصياغة صحيحة، لا أن الاستعلام سيجد شيئا.

### 4.2 عوامل التصفية ولوحات المؤشرات
يسمى البحث المحفوظ عامل تصفية (filter)، ويمكن تحديثه ومشاركته والاشتراك فيه وحذفه ونسخه وتمييزه بنجمة [KB#442]. يستطيع أي مستخدم في Jira إنشاء لوحة مؤشرات [KB#443]. أنشئ عنصر عرض (gadget) باسم "Bugs by priority and status" يعتمد على عامل تصفية محفوظ، ليكون جزءا من لوحة تقرير دوري.

### 4.3 إنشاء عناصر العمل عبر واجهة API
ينشئ `POST /rest/api/3/issue` عنصر عمل، أو مهمة فرعية عند تفعيل إنشاء المهام الفرعية، ويحتاج إلى صلاحية Create issues في المشروع المستهدف [KB#451]. أدنى محتوى للطلب هو `{"fields": {"project": {"key": "SHOP"}, "summary": "...", "issuetype": {"name": "Bug"}}}` (لم يرد مثال JSON للمحتوى في الصفحة التي جرى جلبها؛ راجع مرجع API لمعرفة الحقول المطلوبة في مشروعك).

### 4.4 Xray: الاختبارات والمجموعات والخطط والتنفيذات
- **أنواع الاختبار:** Manual (من نوع Steps، وهو الافتراضي)، Generic (Unstructured)، Cucumber (Gherkin) [KB#467]؛ ويعين النوع الافتراضي تلقائيا عند إنشاء Test أو Precondition [KB#470].
- **Precondition:** يعمل مثل الخطوة 0 للاختبارات، ويجب أن يكون من النوع نفسه لنوع الاختبار المرتبط به [KB#474].
- **Test Set:** قائمة مسطحة من الاختبارات تستخدم أساسا لتنفيذات Test Execution أو خطط Test Plan [KB#472].
- **Test Execution:** نوع بلاغ يجمع مجموعة من الاختبارات تختارها [KB#476].
- **Test Plan:** تأخذ Test Plan الثابتة الاختبارات المضافة عبر أداة اختيار العناصر في Xray؛ وتتطلب Test Plan الديناميكية إصدار Xray Enterprise [KB#479].
- **التغطية:** تعتمد حالة تغطية الاختبار لعنصر قابل للتغطية (مثلا قصة) على حالة الاختبارات المرتبطة به [KB#492].

المسار المعتاد: قصة > اختبارات (مرتبطة) > Test Plan للإصدار > Test Execution لكل بناء > نتائج (يدوية أو مستوردة) > حالة التغطية في القصة.

### 4.5 Zephyr Scale (Cloud) باختصار
دورات الاختبار حاويات لحالات اختبار مرتبة ومسندة إلى المختبرين والبيئات [KB#494]. وتتصرف خطط الاختبار كمجموعة من دورات الاختبار المرتبطة لأغراض التقارير المجمعة [KB#496]. ويمكن مشاركة حالات الاختبار في المكتبة عبر مشاريع Jira [KB#499]، وترتبط نواتج الاختبار بعنصر Jira في قسم إمكانية التتبع (Traceability) [KB#501]. لم يتم التحقق من وضع Zephyr Squad ولا Zephyr Essential؛ راجع سياسة المورد الحالية قبل اختيارهما.

### 4.6 المصادقة في Xray
استبدل معرف العميل (Client Id) وسر العميل (Client Secret) برمز صالح لمدة 24 ساعة [KB#483]، وأرسله بالصيغة `Authorization: Bearer ...`. وفي بيئة CI، احصل على رمز جديد في بداية كل مهمة، ولا تخزن الرمز.

## 5. أفضل الممارسات

1. **خلل واحد لكل مشكلة.** لا تجمع ثلاثة أعراض في عنصر عمل واحد.
2. **تحقق من إعادة الإنتاج مرتين قبل التسجيل،** وأدرج البناء أو الإصدار.
3. **دليل لكل خلل:** لقطة شاشة أو فيديو، وسجلات، والطلب والاستجابة لمشكلات API [KB#453].
4. **اربط كل Test بمتطلب،** حتى تكون حالة التغطية ذات معنى [KB#492].
5. **استخدم Test Plan للإصدارات، واستخدم Test Execution للتشغيلات،** لا تنفيذا ضخما واحدا [KB#476][KB#479].
6. **احتفظ بعوامل تصفية JQL مشتركة ومسماة** (`QA - Open High Bugs`) [KB#442]؛ وتقرأ لوحات المؤشرات من عوامل التصفية [KB#443].
7. **امنح الاختبارات الآلية مفتاح Jira** حتى تربط استيرادات JUnit بالمتطلبات [KB#487].
8. **لا تحفظ الأسرار إلا في أسرار CI،** وجدد رموز API دوريا [KB#460].
9. **انتبه لحدود المعدل** عند كتابة سكربتات لاستدعاءات Xray: 300 طلب كل 5 دقائق في Standard [KB#485]؛ اجمع النتائج في استيراد واحد بدلا من استدعاء لكل اختبار.

## 6. التكامل

**GitHub Actions.** بعد خطوة الاختبار، ترسل خطوة في المهمة الملف `junit.xml` بأمر curl الوارد في القسم 3 [KB#487]، مع أسرار تشمل معرف العميل Client Id، وسر العميل Client Secret، والرمز. راجع صفحة GitHub Actions لمعرفة سير العمل المحيط.

**Azure Pipelines.** انشر JUnit إلى تبويب Tests في خط الإنتاج الآلي باستخدام `PublishTestResults@2`، ثم استدع نقطة النهاية نفسها في Xray من خطوة سكربت (راجع صفحة Azure DevOps).

**Playwright / Selenium / Cypress.** جميعها تصدر JUnit، ويمكن لمجموعات الاختبار المبنية على Cucumber أن تصدر Cucumber JSON إلى نقطة النهاية المخصصة لذلك [KB#490].

**إعداد التقارير.** لوحات مؤشرات Jira فوق عوامل التصفية [KB#442][KB#443]؛ وتغطية Xray على القصة [KB#492]؛ وتقارير Zephyr المجمعة من خطط الاختبار [KB#496].

## 7. المآزق الشائعة وكيف تتجنبها

| مأزق شائع | سبب الحدوث | كيف تتجنبه | علامة الإنذار المبكر |
|---|---|---|---|
| عمل الاختبار في جدول بيانات، والخلل في Jira | لا يوجد تطبيق لإدارة الاختبار | اختر Xray أو Zephyr أو Azure Test Plans؛ واربط بالقصص | لا أحد يستطيع سرد الاختبارات لكل قصة |
| رفع المرفق يعيد خطأ | غياب الترويسة `X-Atlassian-Token: no-check` أو خطأ في اسم الحقل | الحقل `file` مع الترويسة [KB#453] | خطأ 4xx عند الرفع |
| رمز Xray منتهي الصلاحية | مدة الرمز 24 ساعة [KB#483] | احصل على رمز لكل مهمة في CI | خطأ تفويض في التشغيلات الليلية |
| تجاوز حدود معدل Xray | استدعاء API واحد لكل اختبار [KB#485] | استيراد JUnit واحد لكل تشغيل | أخطاء حد المعدل |
| استخدام نقطة البحث الموسومة بالحذف | سكربتات قديمة [KB#458] | استخدم `/rest/api/3/search/jql` | إشعارات الحذف في مرجع API |
| شرط مسبق من نوع خاطئ | خلط أنواع الاختبار [KB#474] | طابق نوع الشرط المسبق مع نوع الاختبار | تعذر ربط الشرط المسبق |
| توقع Test Plan ديناميكية في Standard | تحتاج إلى Enterprise [KB#479] | تحقق من الترخيص أولا | الخيار غير موجود |
| التخطيط على Data Center | نهاية العمر الافتراضي في 28 مارس 2029 [KB#462] | خطط على Cloud | إشعارات المورد |
| افتراض وجود الخطورة | ليست حقلا قياسيا هنا | أضف حقلا مخصصا واتفق على القيم | تقارير بلا خطورة |

## 8. ملاحظات المرشد

**تعلم أولا:** دورة حياة الخلل في سير العمل لديك [KB#440][KB#441]، وخمسة استعلامات JQL ستستخدمها يوميا [KB#694][KB#449][KB#692].

**تدرب هذا الأسبوع:** اليوم 1 سجل خللا واحدا مع لقطة شاشة. اليوم 2 اكتب واحفظ ثلاثة عوامل تصفية. اليوم 3 ابن لوحة مؤشرات منها [KB#443]. اليوم 4 جرب مرفق curl على مشروع تجريبي معزول. اليوم 5 إذا كان Xray مثبتا، فأنشئ عنصرا من نوع Test، ثم Test Plan، ثم Test Execution، وراقب تغير تغطية القصة [KB#492].

**خطأ يقع فيه المبتدئون:** تسجيل خلل بعنوان "login not working". اذكر العرض والمكان والشرط. وخطأ آخر هو إغلاق الخلل بحجة "cannot reproduce" دون تجربة بيانات المبلغ والبناء الذي استخدمه.

**كيف تظهر المهارة في العمل:** احتفظ بعامل تصفية شخصي للبلاغات التي سجلتها ولا تزال مفتوحة، وأعد اختبارها قبل الاجتماع اليومي القصير. كن الشخص الذي يستطيع المطورون إصلاح بلاغاته دون طرح سؤال.

## 9. دراسة حالة توضيحية

*سيناريو توضيحي، وليس شركة حقيقية.*

**السياق.** يستخدم فريق منتج من ثمانية أشخاص Jira للقصص. حالات الاختبار موجودة في مستند، ونتائج Playwright الآلية موجودة في سجلات CI فقط.

**المشكلة.** لكل إصدار لا يستطيع أحد الإجابة عن سؤال "أي القصص لها اختبارات ناجحة؟"، وتفتقر تقارير الخلل إلى الدليل.

**الإجراء المتبع.** ثبت الفريق Xray؛ وكل قصة حصلت على اختبارات مرتبطة [KB#476][KB#492]؛ وضمت Test Plan لكل إصدار اختبارات الانحدار [KB#479]؛ واستورد خط الإنتاج الآلي الملف `junit.xml` إلى Xray بعد كل تشغيل [KB#487]؛ وتعمل لوحة مؤشرات QA على عوامل تصفية مشتركة [KB#442][KB#443]. وكان قالب الخلل يطلب البيئة والخطوات والمرفق [KB#453].

**النتيجة القابلة للقياس (أرقام السيناريو).** أمكن قراءة جاهزية الإصدار من حالة تغطية القصص في دقيقتين بدلا من اجتماع يستغرق نصف يوم؛ وانخفض عدد الخلل الذي أعيد فتحه لأن كل خلل صار يحمل خطوات قابلة لإعادة الإنتاج ودليلا.

**الدرس.** الأداة لا تصنع الجودة؛ ما يصنعها هو ربط الاختبارات بالمتطلبات واستيراد النتائج الآلية.

## 10. افعلها بنفسك

ثلاث مهام. اعمل في المجلد `samples/jira/tasks` من هذا المشروع، حيث توجد أداة الفحص `jqlcheck.py` والبديل المحلي `mock_jira.py` (Python 3 و`curl`). لا يلزم موقع Jira: تفحص أداة تحليل الصياغة المهمتين 1 و2، ويفحص المهمة 3 خادم بديل محلي يتحقق فقط من شكل الطلب المذكور في هذه الصفحة [KB#453]. لكل مهمة اختبار إنجاز واحد: نفذ الأمر، ويجب أن يطبع ما هو متوقع. لا تعطى خطوات.

### المهمة 1: الخلل عالي الأولوية المفتوح، الأحدث أولا

اكتب `task1.jql`: الخلل في المشروع `SHOP` ذو الأولوية High وفئة حالته ليست Done، مرتبا من الأحدث إنشاء إلى الأقدم.

تكتمل المهمة عندما:

```bash
python jqlcheck.py task1.jql --has "project = SHOP" --has "type = Bug" --has "priority = High" --has "statusCategory != Done" --order "created DESC"
```

المتوقع: السطر الأول هو استعلامك بعد توحيد صيغته، والسطر الأخير هو `ok`، ورمز الخروج 0.

### المهمة 2: الخلل غير المصلح في إصدار صدر

اكتب `task2.jql`: الخلل الذي إصدار إصلاحه ضمن إصدار لم يصدر بعد أو فارغ. انتبه إلى أسبقية `AND` و`OR`: يجب أن ينطبق نوع Bug على البديلين معا.

تكتمل المهمة عندما:

```bash
python jqlcheck.py task2.jql --has "type = Bug" --has "fixVersion in unreleasedVersions()" --has "fixVersion is empty"
```

المتوقع: السطر الأول هو بالضبط `type = Bug AND (fixVersion in unreleasedVersions() OR fixVersion is empty)`، والسطر الأخير هو `ok`، ورمز الخروج 0.

### المهمة 3: أرفق الدليل بخلل

شغل الخادم البديل في نافذة طرفية ثانية بالأمر `python mock_jira.py`. اكتب `task3.sh`: أمر `curl` واحد يرفق `screenshot.png` بعنصر العمل `SHOP-1` على `http://127.0.0.1:8099`، كما تصف صفحة Jira استدعاء المرفقات، ويطبع رمز حالة HTTP في سطره الأخير.

تكتمل المهمة عندما:

```bash
bash task3.sh
```

المتوقع: ينتهي المخرج بهذين السطرين (قد يختلف الحجم)، ورمز الخروج 0. بدون الترويسة الصحيحة يرفض الخادم البديل الطلب، وبدون حقل النموذج المسمى `file` يبلغ عن طلب غير صالح.

```text
[{"filename": "screenshot.png", "size": 212}]
200
```

## 11. اختبر نفسك

ثلاثة أسئلة في `practice/jira.md` تختبر المهام، سؤال لكل مهمة:

```text
Q-jira-01  TASK-1
Q-jira-02  TASK-2
Q-jira-03  TASK-3
```

تغطي الأسئلة الأخرى في بنك الأسئلة نفسه الدليل خطوة بخطوة والميزات والتكامل. أجب عنها دون الرجوع إلى المراجع؛ والمفتاح مع الأسباب في `practice/jira.key.md`.

## 12. المصادر

1. Jira Cloud docs: What is a work item — https://support.atlassian.com/jira-software-cloud/docs/what-is-a-work-item/ — تاريخ الاسترجاع 2026-10-15 — [KB#436][KB#437]
2. Jira Cloud docs: work types differ by space type — https://support.atlassian.com/jira-software-cloud/docs/issue-types-how-do-team-managed-and-company-managed-projects-differ/ — تاريخ الاسترجاع 2026-10-15 — [KB#438][KB#439]
3. Jira Cloud docs: how to create workflows — https://support.atlassian.com/jira-software-cloud/docs/how-to-create-workflows/ — تاريخ الاسترجاع 2026-10-15 — [KB#440][KB#441]
4. Jira Cloud docs: save your search as a filter — https://support.atlassian.com/jira-software-cloud/docs/save-your-search-as-a-filter/ — تاريخ الاسترجاع 2026-10-15 — [KB#442]
5. Jira Cloud docs: create and edit dashboards — https://support.atlassian.com/jira-software-cloud/docs/create-and-edit-dashboards/ — تاريخ الاسترجاع 2026-10-15 — [KB#443]
6. Jira Cloud docs: JQL fields — https://support.atlassian.com/jira-software-cloud/docs/jql-fields/ — تاريخ الاسترجاع 2026-10-15 — [KB#449][KB#694]
7. Jira Cloud platform REST v3: issues — https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issues/ — تاريخ الاسترجاع 2026-10-15 — [KB#451]
8. Jira Cloud platform REST v3: issue attachments — https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issue-attachments/ — تاريخ الاسترجاع 2026-10-15 — [KB#453][KB#455]
9. Jira Cloud platform REST v3: issue search — https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issue-search/ — تاريخ الاسترجاع 2026-10-15 — [KB#458]
10. Jira Cloud platform: basic auth for REST APIs — https://developer.atlassian.com/cloud/jira/platform/basic-auth-for-rest-apis/ — تاريخ الاسترجاع 2026-10-15 — [KB#460]
11. Atlassian: Data Center end-of-life — https://www.atlassian.com/licensing/data-center-end-of-life — تاريخ الاسترجاع 2026-10-15 — [KB#462][KB#465]
12. Xray Cloud docs: space settings test types — https://docs.getxray.app/space/XRAYCLOUD/44566481/Space%20Settings%3A%20Test%20Types — تاريخ الاسترجاع 2026-10-15 — [KB#467][KB#470]
13. Xray Cloud docs: Test Set — https://docs.getxray.app/space/XRAYCLOUD/44565163/Test%20Set — تاريخ الاسترجاع 2026-10-15 — [KB#472]
14. Xray Cloud docs: Precondition — https://docs.getxray.app/space/XRAYCLOUD/44565159/Precondition — تاريخ الاسترجاع 2026-10-15 — [KB#474]
15. Xray Cloud docs: Test Execution — https://docs.getxray.app/space/XRAYCLOUD/44565117/Test%20Execution — تاريخ الاسترجاع 2026-10-15 — [KB#476]
16. Xray Cloud docs: Test Plan — https://docs.getxray.app/space/XRAYCLOUD/44565153/Test%20Plan — تاريخ الاسترجاع 2026-10-15 — [KB#479]
17. Xray Cloud docs: REST API — https://docs.getxray.app/space/XRAYCLOUD/44565892/REST%20API — تاريخ الاسترجاع 2026-10-15 — [KB#481][KB#483][KB#485]
18. Xray Cloud docs: Import Execution Results - REST — https://docs.getxray.app/space/XRAYCLOUD/44566897/Import%20Execution%20Results%20-%20REST — تاريخ الاسترجاع 2026-10-15 — [KB#487][KB#490]
19. Xray Cloud docs: coverage status calculation — https://docs.getxray.app/space/XRAYCLOUD/44565101/Understanding%20the%20calculation%20of%20coverage%20status%20and%20the%20status%20of%20Tests — تاريخ الاسترجاع 2026-10-15 — [KB#492]
20. SmartBear TM4J (Zephyr Scale Cloud) docs: workflow strategies — https://support.smartbear.com/tm4j-cloud/docs/en/get-started/workflow-strategies.html — تاريخ الاسترجاع 2026-10-15 — [KB#494][KB#496][KB#499][KB#501]
21. Jira Cloud docs: example JQL queries for board filters — https://support.atlassian.com/jira-software-cloud/docs/example-jql-queries-for-board-filters/ — تاريخ الاسترجاع 2026-10-15 — [KB#692][KB#693]

لم يجر التشغيل: استدعاءات REST واستيراد Xray يحتاجان إلى موقع Jira وحساب Xray Cloud؛ وتستخدم مهام الصفحة بدلا من ذلك مدقق صياغة وخادما بديلا محليا (راجع `samples/RESULTS.md`).

غير مؤكد: حقل خطورة قياسي؛ مقارنة ميزات Jira Cloud مقابل Data Center؛ وضع Zephyr Squad ووضع Essential؛ نقاط نهاية Zephyr REST؛ محتوى JSON لاستدعاء إنشاء عنصر العمل. نقطة فحص البحث: `research/jira.md`.
