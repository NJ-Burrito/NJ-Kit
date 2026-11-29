<!-- en-sha: 1eab60313b48daf9dae7d8091223c3bc88e709b5 -->
# Azure DevOps — اللوحات وخطط الاختبار وخطوط الإنتاج الآلية

> **الحالة:** حالي (توثيق Azure DevOps Services المستضاف لدى Microsoft، learn.microsoft.com). خدمة سحابية متجددة: لا ينطبق رقم إصدار واحد (غير مؤكد).
> **المستوى:** أداة (تتبع العمل، وإدارة الاختبار اليدوي، وCI/CD) · **آخر مراجعة:** 2026-10-16 مقابل learn.microsoft.com؛ وروجعت مهام Pipelines وملفات «افعلها بنفسك» محليا، أما Boards وTest Plans فتحتاجان إلى مؤسسة (organisation) ولم تشغلا (`samples/RESULTS.md`)

## 1. ما هي ومتى تستخدمها

Azure DevOps حزمة Microsoft لتخطيط البرمجيات واختبارها وشحنها. ثلاثة أجزاء تهم مهندس ضمان الجودة:

- **Boards** تتتبع العمل: بنود قائمة المهام المتراكمة والمهام والخلل (bugs). وتعرض لوحة Kanban كل عنصر عمل بطاقة في عمود لكل مرحلة من مراحل سير العمل، وتقيد حدود العمل الجاري كمية ما يجري في وقت واحد [KB#420].
- **Test Plans** تضم الاختبار اليدوي والاستكشافي: خطط الاختبار ومجموعات الاختبار وحالات الاختبار والخطوات المشتركة والمعاملات، ومشغل اختبار (Test Runner) يسجل النتائج وينشئ الخلل [KB#410][KB#413].
- **Pipelines** تبني الشيفرة وتختبرها آليا انطلاقا من YAML، وتنشر نتائج الاختبار والنواتج [KB#423][KB#428][KB#432].

**استخدمها عندما** يعمل الفريق أصلا في منظومة Microsoft، أو يريد المتطلبات وحالات الاختبار والخلل ونتائج خطوط الإنتاج الآلية في أداة واحدة مع إمكانية تتبع بينها: فمجموعة الاختبار المبنية على المتطلبات ترتبط تلقائيا بعنصر في قائمة المهام المتراكمة [KB#409]، وتربط اختبارا بمتطلب من قسم النتائج تحت علامة التبويب Tests في ملخص البناء أو الإصدار [KB#422].

| الحاجة | Azure DevOps | Jira + Xray/Zephyr |
|---|---|---|
| التتبع وحالات الاختبار وCI في منتج واحد | نعم (Boards وTest Plans وPipelines) | يتتبع Jira؛ وإدارة الاختبار تطبيق من السوق؛ وCI منفصل |
| تنفيذ الاختبار اليدوي | مدمج (Test Runner) [KB#413] | عبر التطبيق |
| الترخيص | تتطلب إدارة الاختبار اليدوي مستوى الوصول "Basic + Test Plans" [KB#416] | ترخيص التطبيق لكل مستخدم/حجم |
| الأنسب | الفرق المتمحورة حول Microsoft | الفرق المتمحورة حول Atlassian |

اختر Jira حين تعمل المؤسسة أصلا على Atlassian. ولا تختر Test Plans للاختبارات الآلية فقط؛ فالنتائج الآلية تأتي من خطوط الإنتاج الآلية ولا تحتاج إلى حالات اختبار تكتب يدويا.

## 2. الإعداد

**ما يجب التحقق منه أولا.** (1) **مستوى الوصول (access level)** عندك: يوفر Basic + Test Plans الوصول إلى كل الميزات في Basic وAzure Test Plans [KB#416]. اسأل مسؤولك عن المستوى الذي تملكه قبل أن تخطط لتأليف خطط الاختبار. (2) **عملية (process)** مشروعك (Agile أو Scrum أو Basic أو CMMI)، لأنها تحدد أسماء أنواع عناصر العمل. يتتبع Scrum العمل بعناصر قائمة المنتج المتراكمة والمهام، وعيوب الشيفرة بالنوع Bug، والمشكلات المعطلة بالنوع Impediment [KB#418]. أما قائمتا الأنواع في Agile وCMMI فلم تؤكدا إلا جزئيا من الصفحات المجلوبة؛ افتح *Project settings > Process* لترى أنواعك أنت (غير مؤكد هنا).

**Windows وCI.** Boards وTest Plans قائمتان على الويب، فلا تثبيت مطلوب. أما Pipelines فتكتب `azure-pipelines.yml` في المستودع. المدخل `vmImage` لمجموعة الوكلاء (pool) صالح في المجموعة المستضافة من Microsoft فقط [KB#430]؛ و`ubuntu-latest` هي الصورة المستضافة من Microsoft الافتراضية لخطوط YAML حين لا تحدد صورة [KB#431]. وتتوفر وكلاء Windows عبر تسميات صور مستضافة أخرى (القائمة الحالية في صفحة الوكلاء المستضافين؛ غير مؤكد هنا). وقد تنتقل التسمية `*-latest` إلى صورة أحدث، فثبت تسمية صريحة إن كان يجب ألا يتغير خط الإنتاج من تحتك (ممارسة عامة، وليست حقيقة مقتبسة).

**المشغلات (triggers).** تحصل خطوط YAML على مشغل CI ضمني على كل الفروع ما لم يفعل الإعداد *Disable implied YAML CI trigger*، والقيمة `trigger: none` تعطل مشغلات CI [KB#432]. صرح بمشغلك في كل خط إنتاج.

## 3. دليل خطوة بخطوة

**الهدف:** انطلاقا من قصة مستخدم، أنشئ حالات اختبار يدوية، ونفذها بمشغل الاختبار (Test Runner)، وارفع خللا من خطوة فاشلة، وانشر نتائج اختبار آلية من خط إنتاج.

**الخطوة 1. أنشئ خطة اختبار.** *Test Plans > New Test Plan*، وسمها `Checkout sprint plan`. تجمع **خطة الاختبار (Test Plan)** مجموعات الاختبار وحالاته؛ وتجمع **مجموعة الاختبار (Test Suite)** حالات الاختبار في سيناريوهات؛ وتعرف **حالة الاختبار (Test Case)** اختبارا يدويا [KB#410].

**الخطوة 2. اختر أنواع المجموعات.** هناك ثلاثة أنواع من المجموعات: ثابتة ومبنية على المتطلبات ومبنية على استعلام [KB#404].
- *الثابتة:* مجلد يدوي تملؤه بيدك.
- *المبنية على المتطلبات:* ترتبط المجموعة تلقائيا بعنصر في قائمة المهام المتراكمة مثل قصة مستخدم [KB#409]. وتتبع المتطلبات مدعوم فقط لحالات الاختبار المرتبطة عبر مجموعة مبنية على المتطلبات [KB#407]، فاستخدم هذا النوع حين تحتاج إلى تقارير التغطية.
- *المبنية على استعلام:* تملؤها استعلام عناصر عمل، فتدخل حالات الاختبار المطابقة تلقائيا [KB#406].

**الخطوة 3. اكتب حالة الاختبار.** افتح المجموعة، ثم *New > Test case*. خطوات بنتائج متوقعة، مثلا:

| # | الإجراء | النتيجة المتوقعة |
|---|---|---|
| 1 | افتح السلة وفيها عنصران | تعرض السلة سطرين وإجماليا |
| 2 | أدخل القسيمة `@Coupon@` | يظهر سطر الخصم: `@Discount@` |
| 3 | انقر Pay | صفحة تأكيد الطلب |

تتيح المعاملات المكتوبة بالصيغة `@Name@` تشغيل الاختبار نفسه بجدول قيم (يستطيع الاختبار اليدوي إدراج معاملات في خطواته وأن يكرر بجدول قيم) [KB#412]. وتصبح الخطوات المستخدمة في اختبارات كثيرة (تسجيل الدخول) **خطوات مشتركة (Shared Steps)**، وهي نوع عنصر عمل مستقل مرتبط بكل حالة اختبار [KB#411].

**الخطوة 4. شغلها.** اختر الاختبار، ثم *Run for web application*. يشغل Microsoft Test Runner الاختبارات اليدوية ويسجل نتيجة كل خطوة ويستطيع تشغيل الاختبارات على بناء محدد [KB#413].

**الخطوة 5. ارفع خللا.** حين تفشل خطوة، علمها فاشلة واختر **Create bug** بعد إدخال تعليق؛ وتضاف خطوات الاختبار والتعليقات إلى الخلل تلقائيا [KB#414]. تحقق من عنوان الخلل المولد وخطورته قبل الحفظ (تعرض ملاحظات المرشد خللا جيدا).

**الخطوة 6. احفظ النتائج.** الخيار *Save and close* يخزن كل نتائج الاختبار في Azure Test Plans [KB#415].

**الخطوة 7. أضف خط إنتاج آليا.** في `azure-pipelines.yml`:

```yaml
trigger:
  branches:
    include: [ main ]

pool:
  vmImage: 'ubuntu-latest'

steps:
  - script: npm ci
    displayName: Install
  - script: npx playwright install --with-deps
    displayName: Browsers
  - script: npx playwright test --reporter=junit
    displayName: Run tests
    env:
      PLAYWRIGHT_JUNIT_OUTPUT_FILE: results/junit.xml
  - task: PublishTestResults@2
    condition: succeededOrFailed()
    inputs:
      testResultsFormat: 'JUnit'
      testResultsFiles: 'results/junit.xml'
      failTaskOnFailedTests: true
```

حلل خط الإنتاج هذا محليا؛ أما تشغيله فيحتاج إلى مؤسسة Azure DevOps ووكيل (`not run: needs an Azure DevOps organisation`).

تقبل `PublishTestResults@2` الصيغ CTest وJUnit وNUnit 2 وNUnit 3 وVisual Studio Test (TRX) وxUnit 2، وJUnit هي الافتراضية [KB#423]. والقيمة الافتراضية للخيار `testResultsFiles` هي `**/TEST-*.xml` (غيرها إلى `**/TEST-*.trx` لأداة VSTest) [KB#424]؛ وقيمة كل من `mergeTestResults` و`failTaskOnFailedTests` الافتراضية false [KB#425]، فاضبط `failTaskOnFailedTests: true` صراحة إن أردت أن تحمر الخطوة. وخطوة `script:` وأوامر Playwright من صفحة Playwright وليست من توثيق Azure المجلوب هنا؛ ويضمن الشرط `condition: succeededOrFailed()` نشر النتائج حتى حين تفشل الاختبارات (شرط قياسي في خطوط الإنتاج؛ لم يؤكد كل على حدة في قاعدة المعرفة هذه).

## 4. الميزات الأساسية مع أمثلة

### 4.1 Boards والاستعلامات
تعرض Boards عناصر العمل بطاقات [KB#420]. وتستخدم الاستعلامات لغة WIQL. يعيد استدعاء REST المسمى *Query By Wiql* معرفات عناصر العمل فقط مهما كانت حقول SELECT، فتحتاج إلى استدعاء ثان لجلب عناصر العمل كاملة بالمعرف [KB#421]. استعلام لإيجاد الخلل المفتوح:

```sql
SELECT [System.Id], [System.Title], [System.State]
FROM WorkItems
WHERE [System.TeamProject] = @project
  AND [System.WorkItemType] = 'Bug'
  AND [System.State] <> 'Closed'
ORDER BY [Microsoft.VSTS.Common.Priority] ASC
```

ويمكن لاستعلام كهذا أن يشغل أيضا **مجموعة اختبار مبنية على استعلام** [KB#406].

### 4.2 خطط الاختبار والمجموعات والحالات
انظر الخطوات من 1 إلى 3. يمكن تنظيم المجموعات بحسب الميزة أو السبرنت أو الإصدار. استخدم المجموعات المبنية على المتطلبات للتغطية، والمجموعات المبنية على استعلام لجلب "كل الحالات الموسومة بالانحدار" [KB#404][KB#406].

### 4.3 الخطوات المشتركة والمعاملات
الخطوات المشتركة والمعاملات المشتركة نوعان مستقلان من عناصر العمل يرتبطان بحالات الاختبار بنوعي الرابط *Test Cases/Shared Steps* و*Reference By/References* [KB#411]. أصلح خطوة تسجيل الدخول المشتركة مرة واحدة فيتغير كل اختبار يستخدمها.

### 4.4 مشغل الاختبار والخلل
يسجل مشغل الاختبار (Test Runner) النتائج لكل خطوة [KB#413]؛ وإفشال خطوة وإدخال تعليق واختيار Create bug يضيف الخطوات والتعليقات إلى الخلل [KB#414]. استخدمه للانحدار اليدوي والجلسات الاستكشافية.

### 4.5 الاختبار الاستكشافي
تساعد الإضافة **Test & Feedback** الفرق على إجراء الاختبارات الاستكشافية وجمع الملاحظات؛ ويستخدمها أعضاء الفريق لرفع الخلل والتقاط لقطات الشاشة والتسجيلات [KB#434]. استخدمها لجلسات قائمة على ميثاق: اكتب الميثاق، ونفذ الجلسة، وارفع الخلل مع الأدلة.

### 4.6 خطوط الإنتاج الآلية: مهام تهم ضمان الجودة
- `PublishTestResults@2` [KB#423][KB#424][KB#425].
- `VSTest@3` أحدث إصدار من مهمة VSTest ويجب استخدامه؛ و`testAssemblyVer2` مطلوب حين تكون قيمة `testSelector` هي `testAssemblies` [KB#426].
- المهمة `DotNetCoreCLI@2` مع `command: test` قيمة `publishTestResults` فيها افتراضيا true [KB#427].
- `PublishPipelineArtifact@1`: قيمة `targetPath` الافتراضية `$(Pipeline.Workspace)` وقيمة `publishLocation` الافتراضية `pipeline` [KB#428]؛ ويمكن نشر النواتج بوصفها ناتج خط إنتاج أو إلى مشاركة ملفات [KB#435].
- `Bash@3`: قيمة `targetType` الافتراضية `filePath`؛ واستخدم `inline` لوضع نص السكربت مباشرة [KB#429].

```yaml
- task: DotNetCoreCLI@2
  inputs:
    command: 'test'
    projects: '**/*Tests.csproj'
    publishTestResults: true

- task: PublishPipelineArtifact@1
  condition: succeededOrFailed()
  inputs:
    targetPath: 'playwright-report'
    artifact: 'playwright-report'
    publishLocation: 'pipeline'
```

### 4.7 تحليلات الاختبار وإمكانية التتبع
توفر تحليلات الاختبار رؤية شبه فورية لنسبة النجاح ونتائج البناءات والإصدارات [KB#433]. وفي تتبع المتطلبات يربط الاختبار بمتطلب من قسم النتائج تحت علامة التبويب Tests في ملخص البناء أو الإصدار [KB#422]. وهذه ما تعرضه على مدير الإصدار.

## 5. أفضل الممارسات

1. **مجموعة واحدة مبنية على المتطلبات لكل قصة أو ميزة** ليكون التتبع تلقائيا [KB#409][KB#407].
2. **أعد الاستخدام بالخطوات المشتركة** (تسجيل الدخول والتنقل) [KB#411].
3. **حول الحالات المتكررة إلى معاملات** بدل نسخ الحالات [KB#412].
4. **اكتب نتيجة متوقعة حقيقية** في كل خطوة؛ فعبارة "يعمل" غير قابلة للاختبار.
5. **أنشئ الخلل من Test Runner،** لا يدويا، لتحفظ الأدلة [KB#414].
6. **صرح بمشغلات خط الإنتاج؛** ولا تعتمد على المشغل الضمني لكل الفروع [KB#432].
7. **انشر النتائج دائما، حتى عند الفشل،** واضبط `failTaskOnFailedTests` عن قصد [KB#425].
8. **ثبت الصورة المستضافة** حين يهم الاستقرار؛ فتسميات `*-latest` تنتقل.
9. **أبق الاختبارات الآلية في الشيفرة والاختبارات اليدوية في Test Plans؛** واربط الاثنين بالمتطلب. ولا تكرر كل فحص آلي حالة يدوية.

## 6. التكامل

**من CI إلى Test Plans.** انشر JUnit/TRX عبر `PublishTestResults@2` لتظهر النتائج في علامة التبويب Tests في خط الإنتاج [KB#423][KB#433]. أما ربط الاختبارات الآلية بعناصر عمل حالات الاختبار فميزة أخرى في Test Plans، غير مؤكد من الصفحات المجلوبة.

**Playwright أو Newman أو k6 في خط إنتاج.** شغلها في خطوات `script:`؛ وأسطر التثبيت والأوامر في صفحات تلك الأدوات. وانشر ملف JUnit بالمهمة `PublishTestResults@2` وتقرير HTML بالمهمة `PublishPipelineArtifact@1` [KB#428].

**مع Jira.** تستطيع الفرق التي تتتبع المتطلبات في Jira وتشغل CI في Azure Pipelines إبقاء مفاتيح Jira في أسماء الاختبارات لتعود النتائج إليها؛ ومسار التكامل هو استيراد JUnit في صفحة Jira.

**إعداد التقارير.** تحليلات الاختبار وعلامة التبويب Tests لتشغيلات خط الإنتاج [KB#433][KB#422]؛ ولوحة Kanban والاستعلامات لتقدم العمل [KB#420][KB#421].

## 7. المآزق الشائعة وكيف تتجنبها

| المأزق | لماذا يحدث | كيف تتجنبه | علامة الإنذار المبكر |
|---|---|---|---|
| لا ترى Test Plans / لا تنشئ حالات | مستوى وصول خاطئ | اطلب Basic + Test Plans [KB#416] | القائمة مفقودة أو للقراءة فقط |
| تقرير التغطية فارغ | أضيفت الحالات إلى مجموعة ثابتة لا مبنية على المتطلبات | استخدم مجموعات مبنية على المتطلبات للتغطية المتتبعة [KB#407] | بند قائمة المهام المتراكمة لا يظهر اختبارات مرتبطة |
| خط الإنتاج أخضر بلا نتائج اختبار | نمط ملفات خاطئ للصيغة | طابق النمط مع الصيغة؛ وTRX تحتاج `**/TEST-*.trx` [KB#424] | علامة التبويب Tests فارغة |
| الاختبارات الفاشلة لا تفشل البناء | القيمة الافتراضية للخيار `failTaskOnFailedTests` false | اضبطها على true [KB#425] | اختبارات حمراء في العلامة مع تشغيل أخضر |
| بناءات غير متوقعة على كل فرع | المشغل الضمني [KB#432] | صرح بالسطر `trigger:` صراحة | تشغيلات كثيرة بعد الدفع إلى فرع ميزة |
| يتغير خط الإنتاج بين ليلة وضحاها | تنتقل `windows-latest` | ثبت تسمية الصورة | اختلاف مفاجئ في سلسلة الأدوات |
| استعلام WIQL يعيد المعرفات فقط | سلوك واجهة البرمجة [KB#421] | استدعاء ثان بالمعرف | حقول مفقودة في سكربت |
| افتراض أسماء عناصر العمل عبر المشاريع | العمليات تختلف | راجع *Project settings > Process* لأسماء الأنواع الدقيقة (غير مؤكد هنا بالنسبة إلى Agile وCMMI) | استعلام باسم النوع لا يعيد شيئا |
| خلل مكتوب بيد دون أدلة | تخطي Create bug | استخدم Test Runner [KB#414] | يسأل المطورون "كيف أعيد إنتاجه؟" |

## 8. ملاحظات المرشد

**تعلم أولا:** الحقول الأربعة لحالة الاختبار الجيدة (العنوان والشرط المسبق والخطوات والنتيجة المتوقعة) والفرق بين أنواع المجموعات الثلاثة [KB#404]. ثم نفذ عشر حالات في Test Runner وارفع خللا واحدا من خطوة فاشلة [KB#414].

**تمرن هذا الأسبوع:** اليوم 1 اعرف مستوى وصولك وعملية مشروعك. اليوم 2 أنشئ مجموعة مبنية على المتطلبات لقصة واحدة [KB#409]. اليوم 3 اكتب حالة بجدول معاملات [KB#412]. اليوم 4 نفذها وارفع خللا. اليوم 5 ابن خط إنتاج يشغل فحصا آليا واحدا وينشر JUnit [KB#423].

**خطأ يقع فيه المبتدئون:** عد "عدد حالات الاختبار" تقدما. أبلغ عن التغطية لكل متطلب واتجاه علامة التبويب Tests، لا عن عدد.

**خلل جيد (ما يجب أن يحويه Create bug):** عنوان بصيغة *Coupon applied twice on page refresh*، وخطوات إعادة الإنتاج (تملأ تلقائيا من الخطوات الفاشلة [KB#414])، والفعلي مقابل المتوقع، والبيئة والبناء، ولقطة شاشة أو تسجيل، والخطورة والرابط بالمتطلب.

**كيف تظهر المهارة:** احمل عرض تتبع في صفحة واحدة: المتطلب وحالات الاختبار المرتبطة وآخر نتيجة والخلل المفتوح [KB#422].

## 9. دراسة حالة توضيحية

*سيناريو توضيحي، وليس شركة حقيقية.*

**السياق.** فريق من ستة أشخاص يصدر تطبيق فواتير كل أسبوعين. الاختبارات اليدوية في جدول بيانات؛ والخلل في Boards.

**المشكلة.** لا أحد يستطيع القول أي القصص اختبرت في إصدار، ويعاد وصف الاختبارات اليدوية الفاشلة يدويا في الخلل.

**ما طبق.** انتقلت حالات الاختبار إلى Test Plans بمجموعات مبنية على المتطلبات لكل قصة [KB#409]؛ وخطوات مشتركة لتسجيل الدخول [KB#411]؛ وTest Runner للتنفيذ مع Create bug [KB#414]؛ وخط إنتاج يشغل حزمة الدخان في Playwright وينشر JUnit مع إفشال التشغيل عند الفشل [KB#423][KB#425]؛ وتراجع تحليلات الاختبار في اجتماع الإصدار [KB#433].

**النتيجة القابلة للقياس (أرقام السيناريو).** انتقل اعتماد الإصدار من "اسأل ضمان الجودة" إلى عرض واحد على اللوحة؛ ونقص في تقارير الخلل دور واحد من "الخطوات من فضلك" لأن Test Runner أرفقها [KB#414]؛ والتقط خط الإنتاج مسار قسيمة معطلا في أول تشغيل بعد الدمج.

**الدرس.** إمكانية التتبع ناتج جانبي لهيكلة المجموعات بحسب المتطلب، لا عمل إضافي في إعداد التقارير.

## 10. افعلها بنفسك

يحتاج Azure DevOps نفسه إلى مؤسسة، فتعمل هذه المهام الثلاث على الملفات التي ستودعها أو تلصقها فيه، ويعمل اختبار الإنجاز لكل منها على جهازك (Python 3 و`uv`). أما تشغيل خط الإنتاج أو الاستعلام في مؤسسة حقيقية فهو `not run: needs an Azure DevOps organisation`. ولا تعطى خطوات.

### المهمة 1: خط إنتاج ينشر النتائج ويفشل عند الاختبارات الحمراء

اكتب `azure-pipelines.yml`: يعمل على `main` فقط، ويستخدم الصورة المستضافة من Microsoft `ubuntu-latest`، وفيه خطوة `script:` واحدة، وينتهي بخطوة `PublishTestResults@2` تقرأ `results/junit.xml` بصيغة JUnit، وتعمل حتى حين تفشل الاختبارات، وتفشل الخطوة حين تفشل الاختبارات.

يكتمل العمل حين:

```bash
uv run --with pyyaml python -c "import yaml;d=yaml.safe_load(open('azure-pipelines.yml'));t=[s for s in d['steps'] if s.get('task')=='PublishTestResults@2'][0]['inputs'];print(d['trigger']['branches']['include'],d['pool']['vmImage'],t['failTaskOnFailedTests'])"
```

المتوقع: المخرجات `['main'] ubuntu-latest True` ورمز الخروج 0.

### المهمة 2: استعلام WIQL للخلل المفتوح

اكتب `open-bugs.wiql`: اختر المعرف والعنوان والحالة لعناصر العمل من النوع Bug في المشروع الحالي التي حالتها ليست Closed، مرتبة بالأولوية تصاعديا.

يكتمل العمل حين:

```bash
python -c "q=open('open-bugs.wiql').read(); print('FROM WorkItems' in q, 'Bug' in q, 'ORDER BY' in q)"
```

المتوقع: المخرجات `True True True` ورمز الخروج 0.

### المهمة 3: حالة اختبار ذات معاملات

اكتب `login-case.md` من جزأين: جدول `## Steps` (بأعمدة `#` و`Action` و`Expected result`) تستخدم خطواته المعاملين `@Coupon@` و`@Discount@`، وجدول `## Parameters` بعمود لكل معامل وصفين من البيانات.

يكتمل العمل حين:

```bash
python -c "import re;t=open('login-case.md').read();a,b=t.split('## Parameters');p=sorted(set(re.findall(r'@(\w+)@',a)));r=[l for l in b.splitlines() if l.startswith('|')];print(p==sorted(c.strip() for c in r[0].strip('|').split('|')),len(r)-2)"
```

المتوقع: المخرجات `True 2` ورمز الخروج 0.

## 11. اختبر نفسك

ثلاثة أسئلة في `practice/azure-devops.md` تختبر المهام: Q-azure-devops-01 (الهدف TASK-1) وQ-azure-devops-02 (الهدف TASK-2) وQ-azure-devops-03 (الهدف TASK-3). وسبعة أسئلة أخرى في البنك نفسه تغطي الأقسام من 1 إلى 6. أجب عنها دون كتاب؛ والمفتاح والأسباب في `practice/azure-devops.key.md`.

## 12. المصادر

1. Azure DevOps docs: Create test suites — https://learn.microsoft.com/en-us/azure/devops/test/create-test-suites — تاريخ الاسترجاع 2026-10-15 — [KB#404][KB#406][KB#407][KB#409]
2. Azure DevOps docs: about-work-items — https://learn.microsoft.com/en-us/azure/devops/boards/work-items/about-work-items — تاريخ الاسترجاع 2026-10-15 — [KB#410]
3. Azure DevOps docs: share-steps-between-test-cases — https://learn.microsoft.com/en-us/azure/devops/test/share-steps-between-test-cases — تاريخ الاسترجاع 2026-10-15 — [KB#411]
4. Azure DevOps docs: repeat-test-with-different-data — https://learn.microsoft.com/en-us/azure/devops/test/repeat-test-with-different-data — تاريخ الاسترجاع 2026-10-15 — [KB#412]
5. Azure DevOps docs: run-manual-tests — https://learn.microsoft.com/en-us/azure/devops/test/run-manual-tests — تاريخ الاسترجاع 2026-10-15 — [KB#413][KB#414][KB#415]
6. Azure DevOps docs: access-levels — https://learn.microsoft.com/en-us/azure/devops/organizations/security/access-levels — تاريخ الاسترجاع 2026-10-15 — [KB#416]
7. Azure DevOps docs: scrum-process — https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/scrum-process — تاريخ الاسترجاع 2026-10-15 — [KB#418]
8. Azure DevOps docs: kanban-overview — https://learn.microsoft.com/en-us/azure/devops/boards/boards/kanban-overview — تاريخ الاسترجاع 2026-10-15 — [KB#420]
9. Azure DevOps docs: wiql-syntax — https://learn.microsoft.com/en-us/azure/devops/boards/queries/wiql-syntax — تاريخ الاسترجاع 2026-10-15 — [KB#421]
10. Azure DevOps docs: requirements-traceability — https://learn.microsoft.com/en-us/azure/devops/pipelines/test/requirements-traceability — تاريخ الاسترجاع 2026-10-15 — [KB#422]
11. Azure DevOps docs: PublishTestResults@2 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/publish-test-results-v2 — تاريخ الاسترجاع 2026-10-15 — [KB#423][KB#424][KB#425]
12. Azure DevOps docs: VSTest@3 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v3 — تاريخ الاسترجاع 2026-10-15 — [KB#426]
13. Azure DevOps docs: DotNetCoreCLI@2 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/dotnet-core-cli-v2 — تاريخ الاسترجاع 2026-10-15 — [KB#427]
14. Azure DevOps docs: PublishPipelineArtifact@1 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/publish-pipeline-artifact-v1 — تاريخ الاسترجاع 2026-10-15 — [KB#428]
15. Azure DevOps docs: Bash@3 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/bash-v3 — تاريخ الاسترجاع 2026-10-15 — [KB#429]
16. Azure DevOps docs: pool YAML — https://learn.microsoft.com/en-us/azure/devops/pipelines/yaml-schema/pool — تاريخ الاسترجاع 2026-10-15 — [KB#430]
17. Azure DevOps docs: Microsoft-hosted agents — https://learn.microsoft.com/en-us/azure/devops/pipelines/agents/hosted — تاريخ الاسترجاع 2026-10-15 — [KB#431]
18. Azure DevOps docs: trigger YAML — https://learn.microsoft.com/en-us/azure/devops/pipelines/yaml-schema/trigger — تاريخ الاسترجاع 2026-10-15 — [KB#432]
19. Azure DevOps docs: test analytics — https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-analytics — تاريخ الاسترجاع 2026-10-15 — [KB#433]
20. Azure DevOps docs: Test & Feedback extension — https://learn.microsoft.com/en-us/azure/devops/test/perform-exploratory-tests — تاريخ الاسترجاع 2026-10-15 — [KB#434]
21. Azure DevOps docs: pipeline artifacts — https://learn.microsoft.com/en-us/azure/devops/pipelines/artifacts/pipeline-artifacts — تاريخ الاسترجاع 2026-10-15 — [KB#435]

غير مؤكد: قائمتا عناصر العمل في Agile وCMMI بعد النوع Bug؛ وعنصر عمل حالة الاختبار بوصفه عضوا في كل عملية؛ وأسعار Test Plans؛ والفروق بين Services وServer؛ واسم نوع رابط التتبع؛ وربط الاختبارات الآلية بحالات الاختبار. نقطة التفتيش البحثية: `research/azure-devops.md`.
