<!-- en-sha: 74d8a5ed660ca92c35364f08c7c87efa815d2201 -->
# Postman وNewman — اختبار واجهات API

> **الحالة:** تطبيق Postman: حالي. **لم يعد Newman 6.2.3 مدعوما بالصيانة** ولا يدعم صيغة المجموعات v3 المستخدمة منذ Postman v12؛ وتسمي Postman أداة Postman CLI المشغل المفضل [KB#139][KB#143][KB#144][KB#145].
> **المستوى:** أداة (اختبار واجهات API، يدوي وآلي) · **آخر مراجعة:** 2026-10-16 مقابل learning.postman.com وملف README الخاص بأداة Newman؛ وقد شغلت المجموعات والأوامر في هذه الصفحة باستخدام Newman على واجهة API التدريبية العامة في ذلك التاريخ (`samples/RESULTS.md`)

## 1. ما هي ومتى تستخدمها

Postman تطبيق لبناء طلبات HTTP وإرسالها واختبارها. تجمع الطلبات في *مجموعات* (collections)، وتربط بها سكربتات اختبار بلغة JavaScript، ثم تشغل المجموعة كلها يدويا في *مشغل المجموعات* (collection runner)، أو من سطر الأوامر، أو وفق جدول زمني في *مراقب* (monitor). أما Newman فهو مشغل مفتوح المصدر أقدم يعمل من سطر الأوامر لمجموعات Postman، وخليفته هو Postman CLI.

**استخدم Postman عندما** تحتاج إلى استكشاف واجهة API بسرعة، أو مشاركة مجموعة طلبات تعمل مع المطورين، أو كتابة تحققات على رموز الحالة ومحتوى الاستجابات دون مشروع برمجي كامل، أو تشغيل اختبار الدخان (smoke test) لبيئة وفق جدول زمني. تفحص مراقبات Postman صحة واجهات API وأداءها باستمرار [KB#165]. وتستخدم خوادم المحاكاة في Postman معالجات طلبات بلغة JavaScript ومنطق استجابة لإرجاع استجابات ديناميكية، فيمكن بدء عمل الواجهة الأمامية قبل جاهزية الواجهة الخلفية [KB#164].

| الحاجة | Postman | التجهيزة `request` في Playwright | مكتبة برمجية (REST Assured, requests) |
|---|---|---|---|
| منحنى التعلم | الأدنى: واجهة رسومية | يتطلب TypeScript | يتطلب لغة برمجة ومشروعا |
| التحكم في الإصدارات | تصدير المجموعة بصيغة JSON، والفروقات فيه غير مريحة | شيفرة عادية في git | شيفرة عادية في git |
| المشاركة مع من لا يكتبون الشيفرة | نعم | لا | لا |
| الأنسب في | الاستكشاف، وانحدار سريع، واختبار الدخان للعقود | واجهة API وواجهة المستخدم في اختبار واحد | مجموعات API كبيرة ومعقدة |

اختر الشيفرة عندما تكبر المجموعة، أو تحتاج إلى حلقات أو فحوص قاعدة بيانات أو تجهيز بيانات ثقيل. واختر Postman للاستكشاف ولأول حزمة اختبار دخان آلية لواجهة API.

## 2. الإعداد

**الإصدارات التي فحصت:** يسجل سجل npm الإصدار Newman 6.2.3 [KB#139]؛ ويرخص Newman بترخيص Apache-2.0 [KB#142]؛ ويطلب ملف README التأكد من وجود Node.js بإصدار 16 أو أحدث [KB#140]. تطبيق Postman وPostman CLI إصداران متجددان باستمرار؛ ولا يسجل هنا رقم إصدار واحد (غير مؤكد).

**تطبيق Postman (نظام Windows).** نزل المثبت من المورد وسجل الدخول. الخطة المجانية (Free) محدودة بمستخدم واحد ولا تتيح إنشاء فريق (تغيير في الخطط في مارس 2026) [KB#157]؛ وتشغيل المجموعات غير محدود في كل الخطط [KB#158]. راجع صفحة الخطط الحالية قبل أن تعد مديرك بمساحة عمل لفريق.

**Newman (المشغل القديم).** يثبت عموميا بالأمر `npm install -g newman` [KB#141]؛ وتشغله هذه الصفحة بالأمر `npx newman` من مجلد مشروع:

```console
npm init -y
npm install newman
npx newman run posts.postman_collection.json -e jsonplaceholder.postman_environment.json
```

اقرأ الفقرة التالية قبل أن تختاره لمشروع جديد.

**Postman CLI (المفضل لدى Postman):**

```console
npm install -g postman-cli
postman collection run <collection> -r <reporter>
```

يسمي توثيق Postman أداة Postman CLI الأداة المفضلة لتشغيل المجموعات من سطر الأوامر [KB#145]؛ وتثبت بالأمر `npm install -g postman-cli` [KB#146] وتشغل المجموعة بالأمر `postman collection run <collection> -r <reporter>` [KB#155]. أما Newman فلم يعد مدعوما بالصيانة ولا يستطيع قراءة صيغة المجموعات v3 المستخدمة في Postman v12 وما بعده [KB#143][KB#144]. **قاعدة عملية:** إذا كانت مجموعاتك مصدرة بصيغة JSON القديمة v2.x فلا يزال Newman يعمل (المجموعات الموجودة في `samples/postman/jp/` بالصيغة القديمة)؛ وأي شيء محفوظ من تطبيق Postman حالي فاستخدم له Postman CLI، وتأكد من صفحة توثيق Postman قبل اعتماد أي منهما.

**التكامل المستمر (CI):** كلتا الأداتين حزمة Node، ولذلك تحتاج مهمة (job) CI إلى Node وسطر `npm install -g` وملف مجموعة أو معرفها. انظر القسم 6.

## 3. دليل خطوة بخطوة

**الهدف:** بناء مجموعة لواجهة API التدريبية العامة `https://jsonplaceholder.typicode.com` (وهي واجهة REST وهمية: تقبل الكتابة وتجيب كأنها نجحت ولا تخزن شيئا)، وإضافة اختبارات، وتشغيلها ببيانات، وتشغيلها بلا واجهة. كل ما يلي شغل عليها بتاريخ 2026-10-16.

**الخطوة 1. أنشئ المجموعة والبيئة.** في Postman أنشئ مجموعة باسم `posts` وبيئة (environment) باسم `jsonplaceholder` فيها المتغير `baseUrl` = `https://jsonplaceholder.typicode.com`. تستخدم الطلبات `{{baseUrl}}/posts/1`. أبق الأسرار مثل الرموز (tokens) متغيرات بيئة لا تصدرها إلى git.

**الخطوة 2. أضف الطلبات.** `GET {{baseUrl}}/posts/1` و`POST {{baseUrl}}/posts` بمحتوى (body) JSON الموضح أدناه و`DELETE {{baseUrl}}/posts/1`. ضعها في مجلد `Posts`، وأضف `GET {{baseUrl}}/users/1` في مجلد `Users`.

```json
{"title": "buy milk", "body": "2 litres", "userId": 1}
```

**الخطوة 3. أضف الاختبارات.** يغلف الاستدعاء `pm.test(name, function)` التحققات [KB#159]. في تبويب *Scripts / Tests* للطلب `GET /posts/1`:

```js
pm.test("Status test", function () {
    pm.response.to.have.status(200);
});

pm.test("Post has the expected shape", function () {
    const body = pm.response.json();
    pm.expect(body).to.have.property("id", 1);
    pm.expect(body).to.have.property("userId", 1);
    pm.expect(body.title).to.be.a("string").that.is.not.empty;
});

pm.test("Responds in under 2000 ms", function () {
    pm.expect(pm.response.responseTime).to.be.below(2000);
});
```

الاختبار الأول هو النمط المعروض في توثيق سكربتات الاختبار في Postman [KB#159]. أما الاستدعاءات الأخرى (`pm.response.json()` و`pm.expect` و`pm.response.responseTime`) فتتبع واجهة `pm` نفسها؛ وقد عملت بلا خطأ تحت Newman في تاريخ التشغيل. وفي الطلب `POST /posts` تحقق من حالة الإنشاء ومن صدى المحتوى:

```js
pm.test("Created", function () {
    pm.response.to.have.status(201);
});

pm.test("The title is echoed and an id is assigned", function () {
    const body = pm.response.json();
    pm.expect(body.title).to.equal("buy milk");
    pm.expect(body.id).to.be.a("number");
});
```

**الخطوة 4. اضبط المنطق المشترك مرة واحدة.** يعمل سكربت ما قبل الطلب (pre-request script) المولف على المجموعة قبل كل طلب فيها [KB#161]. استخدمه لما يحتاجه كل طلب، مثل ترويسة (header) معرف الطلب أو تجديد الرمز.

```js
// Collection > Scripts > Pre-request
pm.request.headers.add({ key: "X-Request-Id", value: Date.now().toString() });
```

**الخطوة 5. شغل ببيانات.** يستطيع مشغل المجموعات أخذ بيانات التكرارات من ملف بيانات [KB#162]. أنشئ الملف `posts.csv`:

```csv
id,expectedStatus
1,200
2,200
99999,404
```

أنشئ طلبا `GET {{baseUrl}}/posts/{{id}}` وأعطه هذا الاختبار، وهو يقرأ عمود الصف الحالي:

```js
pm.test("Status matches the data row", function () {
    pm.response.to.have.status(Number(pm.iterationData.get("expectedStatus")));
});
```

يأخذ `{{id}}` قيمة العمود `id` من الصف الحالي. يفحص تشغيل واحد الآن ثلاثة سيناريوهات، وهذا هو الاختبار المدفوع بالبيانات على مستوى واجهة API؛ ويثبت الصف الثالث أن واجهة API تجيب عن معرف غير معروف برمز حالة «غير موجود».

**الخطوة 6. شغل من سطر الأوامر.** باستخدام Postman CLI [KB#155]:

```console
postman collection run <collection> -r cli,junit
```

مولدات التقارير (reporters) المدمجة في Postman CLI هي `cli` و`json` و`junit` و`html` [KB#156]. وباستخدام Newman لتصدير بصيغة v2.x [KB#147][KB#148][KB#152]:

```console
npx newman run posts-data.postman_collection.json -e jsonplaceholder.postman_environment.json -d posts.csv -n 3 -r cli,junit --reporter-junit-export results/newman.xml
```

يقبل الخيار `-d` ملف بيانات JSON أو CSV [KB#147]؛ ويحدد `-n` عدد التكرارات [KB#148]؛ ويحدد `--reporter-junit-export` مسار ملف JUnit [KB#152]. وتخرج أوامر Postman CLI بالرمز 0 عند النجاح وبرمز غير صفري عند الفشل في معظم الأوامر [KB#166]، وهذا ما يجعل خطوة في خط الإنتاج الآلي (pipeline) تتحول إلى الأحمر. وقد طبع تشغيل Newman أعلاه جدول ملخص كان فيه العمود `failed` يساوي 0 للتكرارات والطلبات والتحققات، وخرج بالرمز 0.

## 4. الميزات الأساسية مع أمثلة

### 4.1 المجموعات والمجلدات والطلبات
المجموعة هي الوحدة التي تشغلها وتصدرها. استخدم المجلدات للتجميع بحسب الميزة (`Posts` و`Users`). ويمكن تكرار الخيار `--folder` في Newman لتشغيل عدة مجلدات أو طلبات مفردة [KB#149]:

```console
npx newman run posts.postman_collection.json -e jsonplaceholder.postman_environment.json --folder "Posts" --folder "Users"
```

### 4.2 البيئات والمتغيرات
تحمل البيئة القيم التي تتغير بحسب الهدف (`baseUrl` وبيانات الاعتماد). التجاوز من سطر الأوامر: يأخذ الخياران `--env-var` و`--global-var` في Newman أزواج `key=value` ويمكن تكرارهما [KB#153]. ولمتغيرات الخيار `-g/--globals` في Newman أسبقية أقل من متغيرات البيئة التي تحمل الاسم نفسه [KB#154]. ولم يؤكد من الصفحات التي جلبت ترتيب الأسبقية الكامل عبر النطاقات العامة (global) ونطاق المجموعة والبيئة والنطاق المحلي والبيانات؛ فلا تعتمد على ترتيب تتذكره، وأعط المتغيرات أسماء مختلفة عبر النطاقات لتتجنب السؤال أصلا. (غير مؤكد)

### 4.3 الاختبارات والتحققات
الاختبارات شيفرة JavaScript في تبويب Tests/Scripts، مغلفة بالدالة `pm.test` [KB#159]. الفحوص الجيدة لواجهة API، بترتيب قيمتها: رمز الحالة، ومخطط الاستجابة أو شكلها، والقيم التجارية، وزمن الاستجابة، والترويسات (`Content-Type`). تجنب التحقق من نص محتوى الاستجابة كاملا؛ فهو ينكسر كلما ظهر حقل لا علاقة له بالاختبار.

### 4.4 سكربتات ما قبل الطلب
تعمل قبل الطلب (على الطلب أو المجلد أو المجموعة). والسكربت على مستوى المجموعة يعمل قبل كل طلب [KB#161].

### 4.5 مشغل المجموعات وملفات البيانات
ينفذ المشغل المجموعة بالترتيب، مع تكرارات من ملف بيانات [KB#162]. استخدم المشغل للانحدار أثناء الاستكشاف، واستخدم سطر الأوامر للأتمتة.

### 4.6 سلوك الإيقاف والخروج
يقبل الخيار `--bail` في Newman المعدلين `folder` و`failure` لإيقاف التشغيل [KB#150]:

```console
npx newman run posts.postman_collection.json -e jsonplaceholder.postman_environment.json --bail failure
```

استخدمه مع حزم اختبار الدخان التي يجعل فيها فشل واحد بقية الطلبات بلا معنى (مثل فشل تسجيل الدخول).

### 4.7 مولدات التقارير
مولدات التقارير المدمجة في Newman هي `cli` و`json` و`junit` و`progress` و`emojitrain` [KB#151]. ومولد تقارير HTML في Newman حزمة من طرف ثالث وليس في توثيق المورد (غير مؤكد هنا). أما Postman CLI فيأتي بمولد `html` [KB#156].

### 4.8 المواصفات وخوادم المحاكاة والمراقبات
يستورد Spec Hub ملفات مواصفات OpenAPI وAsyncAPI وprotobuf وGraphQL وSmithy [KB#163]. استورد ملف OpenAPI لتحصل على هيكل مجموعة، ثم أضف الاختبارات. وتعيد خوادم المحاكاة استجابات ديناميكية من معالجات JavaScript [KB#164]. وتشغل المراقبات (monitors) مجموعة وفق جدول زمني وتفحص صحة واجهة API وأداءها [KB#165]؛ استخدم واحدا اختبار دخان رخيصا في الإنتاج، على أن يقتصر على طلبات آمنة للقراءة فقط.

## 5. أفضل الممارسات

1. **كل طلب يحصل على تحقق واحد على الأقل.** الطلب الذي لا اختبار له يثبت فقط أن الخادم أجاب.
2. **تحقق من السلوك لا من لقطة جامدة.** افحص الحالة والشكل والقيم الأساسية [KB#159].
3. **استخدم البيئات، ولا تكتب عناوين URL أو رموزا ثابتة في الطلبات.** مجموعة واحدة وأهداف كثيرة.
4. **اجعل الطلبات مستقلة، أو اربطها عمدا.** إذا احتاج الطلب الثاني إلى المعرف من الطلب الأول فخزنه في متغير داخل سكربت وسم الاعتماد في وصف الطلب. واستخدم `--bail failure` [KB#150] للتوقف عند فشل اعتماد.
5. **ضع المجموعة تحت التحكم في الإصدارات.** صدرها إلى git، أو راجع التغييرات داخل Postman. وسم الملفات `posts.postman_collection.json`.
6. **أبق الأسرار خارج ملفات التصدير.** استخدم متغيرات البيئة مع الانضباط في القيمة الأولية والقيمة الحالية؛ ولا تودع رمزا في المستودع أبدا.
7. **اجعل السيناريوهات المتكررة مدفوعة بالبيانات** عبر ملف CSV [KB#162] بدلا من نسخ الطلبات ولصقها.
8. **اختبر المسارات السلبية.** لكل عملية إنشاء: محتوى غير صالح واحد، وغياب بيانات اعتماد واحد، ومعرف غير معروف واحد (الخطوة 5 تفعل الأخير). نادرا ما يغطيها المطورون.
9. **لا تستخدم Postman أداة حمل.** تشغيل المجموعة متسلسل وليس اختبار أداء؛ استخدم k6 أو JMeter.
10. **اختبر ما تتحكم فيه.** واجهة API التدريبية العامة للتعلم؛ ويمكن لطرف ثالث تغييرها أو إيقافها دون إنذار. وجه المجموعات الحقيقية إلى بيئتك أنت.

## 6. التكامل

**GitHub Actions (باستخدام Postman CLI).**

```yaml
name: api-smoke
on:
  pull_request:
  schedule:
    - cron: '0 6 * * *'
jobs:
  smoke:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: lts/*
      - run: npm install -g postman-cli
      - run: postman collection run <collection> -r cli,junit
      - uses: actions/upload-artifact@v7
        if: ${{ !cancelled() }}
        with:
          name: api-results
          path: |
            postman-cli-reports/
            results/
```

الإصدار `upload-artifact@v7` هو المعروض في ملف README الخاص بذلك الإجراء (action) [KB#955]؛ وراجع ملفي README الخاصين بالإجراءين `checkout` و`setup-node` قبل نسخ إصداريهما. وأسطر Postman CLI مصدرها [KB#146][KB#155]. ويحتاج توثيق Postman CLI للمصادقة وجلب مجموعة بمعرفها إلى مفتاح API مخزن سرا في المستودع (أمر تسجيل الدخول بدقة غير مؤكد في قاعدة المعرفة هذه؛ اقرأ صفحة Postman CLI).

**استخدام Newman بدلا من CLI** (لتصديرات v2.x فقط): استبدل سطر التشغيل بالسطرين `npm install -g newman` والسطر `newman run -r cli,junit --reporter-junit-export results/newman.xml` [KB#141][KB#152].

**Azure DevOps.** استخدم خطوة سكربت تثبت الأداة وتشغل المجموعة، ثم المهمة `PublishTestResults@2` بالقيمة `testResultsFormat: JUnit` لعرض النتائج في تبويب Tests (انظر صفحة Azure DevOps).

**Jira / Xray.** يمكن استيراد ملفات JUnit من مولد `junit` [KB#152][KB#156] إلى Xray Cloud؛ وسم الطلبات بمفتاح التذكرة (مثل `SHOP-ID create post echoes the title`) كي ترتبط النتائج بالمتطلب.

**التقارير.** استخدم JUnit للأدوات، ومخرجات `html` أو `cli` للبشر [KB#156].

## 7. المآزق الشائعة وكيف تتجنبها

| المأزق | سبب حدوثه | كيف تتجنبه | علامة الإنذار المبكر |
|---|---|---|---|
| اعتماد Newman لمشروع جديد | دروس قديمة | افحص الحالة أولا: Newman غير مدعوم بالصيانة ولا يقرأ مجموعات v3 [KB#143][KB#144]؛ واستخدم Postman CLI [KB#145] | أخطاء استيراد لمجموعة مصدرة من تطبيق حالي |
| اختبارات تفحص حالة النجاح فقط | سريعة الكتابة | أضف تحققات الشكل والقيم [KB#159] | تفلت عيوب رغم أن «كل شيء أخضر» |
| أسرار في بيئات مصدرة | الراحة | أبق الرموز خارج الملف المصدر | يظهر رمز في سجل git |
| اعتماد على ترتيب الطلبات | متغيرات يضبطها طلب سابق | وثق السلسلة؛ و`--bail failure` [KB#150] | تتتابع الإخفاقات عبر التشغيل |
| اسم المتغير نفسه في نطاقات كثيرة | النسخ واللصق | أسماء مختلفة؛ والأسبقية غير مؤكدة هنا | تختلف القيمة بين التطبيق وسطر الأوامر |
| اعتماد التقارير على مولد طرف ثالث | استخدم الدرس `htmlextra` | فضل مولدي `junit`/`html` المدمجين [KB#151][KB#156] | ينكسر CI عند ترقية مولد التقارير |
| افتراض أن الخطة المجانية تناسب الفرق | معرفة قديمة بالخطط | الخطة المجانية لمستخدم واحد بلا فريق [KB#157] | لا تستطيع دعوة زميل |
| اعتبار تشغيل المجموعة اختبار أداء | المشغل يعرض أزمنة الاستجابة | استخدم k6/JMeter للحمل | تتفاوت أزمنة الاستجابة من تشغيل إلى آخر بلا خط أساس |
| عمود في ملف البيانات لا يستخدمه الطلب | كتب العنوان `Id` بينما يقول الطلب `{{id}}` | طابق اسم العمود مع المتغير تماما | يبقى عنوان الطلب محتفظا بالنص الحرفي `{{id}}` |
| التحقق من معرف منشأ على واجهة API وهمية | واجهة API التدريبية تردد الكتابة ولا تخزنها | تحقق من الصدى؛ واقرأ الكائن مجددا فقط على واجهة API تخزن البيانات | طلب GET لاحق على المعرف الجديد يجيب بعبارة «غير موجود» |

## 8. ملاحظات المرشد

**تعلم أولا:** أرسل طلب GET وطلب POST يدويا، واقرأ سطر الحالة والترويسات، ثم اكتب أول `pm.test` لك [KB#159]. افهم معنى فئات رمز الحالة: النجاح وخطأ العميل وخطأ الخادم، قبل أن تؤتمت أي شيء.

**تدرب هذا الأسبوع:** اليوم 1 ابن مجموعة على واجهة API التدريبية العامة المذكورة في هذه الصفحة. اليوم 2 أضف ثلاثة اختبارات لكل طلب. اليوم 3 أضف بيئة وملف بيانات CSV [KB#162]. اليوم 4 شغلها باستخدام Newman أو Postman CLI وأنتج ملف JUnit [KB#155][KB#156]. اليوم 5 ضعها في خط إنتاج آلي.

**خطأ يقع فيه المبتدئون:** اختبار المسار السعيد وحده والوثوق بتشغيل أخضر. أضف طلبا سلبيا واحدا لكل نقطة نهاية (endpoint).

**اعثر على الخلل.** اختبار زميل على كل طلب هو `pm.test("ok", function () { pm.response.to.have.status(200); });`، والمجموعة «خضراء». سم نوعين من العيوب لا يستطيع كشفهما وكيف توسعه. الجواب الجيد يذكر محتوى خاطئا مع حالة صحيحة، واستجابة بطيئة، وغياب حالة سلبية، ويضيف تحققات الشكل والقيم والمعرف غير المعروف.

**كيف تظهر المهارة في العمل:** شارك مجموعة يستطيع المطورون الجدد تشغيلها بأمر واحد، مع سطر في README يعرض الأمر. وحين تجد عيبا في واجهة API أرفق الطلب والاستجابة والاختبار الفاشل.

## 9. دراسة حالة توضيحية

*سيناريو توضيحي، وليس شركة حقيقية.*

**السياق.** فريق من ثلاثة مطورين ومهندس ضمان جودة واحد يبني واجهة API للطلبات بينما لا يزال تصميم الواجهة الأمامية للويب جاريا.

**المشكلة.** تظهر مشكلات التكامل متأخرة: لا يكتشف مطورو الواجهة الأمامية تغييرات العقد إلا حين تنكسر الصفحة.

**ما طبق.** استورد مهندس ضمان الجودة ملف OpenAPI الخاص بالفريق إلى Postman [KB#163]، وولد مجموعة، وأضاف إلى كل طلب اختبارات للحالة والشكل والقيم الأساسية [KB#159]. وأعاد خادم محاكاة استجابات نموذجية ليبدأ فريق الواجهة الأمامية مبكرا [KB#164]. ونشر تشغيل ليلي باستخدام Postman CLI في CI نتائج JUnit [KB#155][KB#156]، وفحص مراقب (monitor) نقطة فحص الصحة في بيئة staging [KB#165].

**النتيجة القابلة للقياس (أرقام السيناريو).** أبلغ عن التغييرات التي تكسر العقد خلال يوم واحد بدلا من أسبوع التكامل؛ وتشغل حزمة اختبار الدخان المكونة من 40 طلبا في 35 ثانية.

**الدرس.** مجموعة صغيرة مقروءة بتحققات حقيقية تصبح التعريف المشترك للعقد.

## 10. افعلها بنفسك

ثلاث مهام على `https://jsonplaceholder.typicode.com`. اعمل في مجلد شغلت فيه `npm init -y` و`npm install newman` (القسم 2). اكتب كل مجموعة بوصفها ملف JSON لمجموعة Postman (الصيغة الأقدم v2 التي يقرؤها Newman) (ابنها في التطبيق ثم صدرها، أو اكتب ملف JSON بيدك). لكل مهمة اختبار إنجاز واحد: شغل الأمر؛ ويجب أن يطبع ما هو متوقع. لا تعطى خطوات.

### المهمة 1: اقرأ منشورا وافحصه

اكتب `task1.postman_collection.json`: طلب `GET /posts/1` واحد مع اختبار يتحقق من أن الحالة 200 وأن `userId` للمنشور هو 1.

يعد منجزا حين:

```bash
npx newman run task1.postman_collection.json
```

المتوقع: يظهر الصف `assertions` في جدول الملخص `1` منفذا و`0` فاشلا، ويكون رمز الخروج 0.

### المهمة 2: أنشئ منشورا وافحص الصدى

اكتب `task2.postman_collection.json`: طلب `POST /posts` واحد بمحتوى JSON قيمة `title` فيه "task two"، مع اختبار يتحقق من أن الحالة 201 وأن `title` يردد وأن `id` الجديد هو 101.

يعد منجزا حين:

```bash
npx newman run task2.postman_collection.json
```

المتوقع: يظهر الصف `assertions` `1` منفذا و`0` فاشلا، ويكون رمز الخروج 0.

### المهمة 3: شغل ثلاثة سيناريوهات من ملف بيانات

اكتب `task3.postman_collection.json` و`task3.csv`: طلب `GET /posts/{{id}}` يشغل مرة لكل صف من ملف البيانات. الصفوف هي المعرف 1 ويتوقع 200، والمعرف 2 ويتوقع 200، والمعرف 99999 ويتوقع 404؛ ويقارن الاختبار حالة الاستجابة بالحالة المتوقعة في الصف.

يعد منجزا حين:

```bash
npx newman run task3.postman_collection.json -d task3.csv
```

المتوقع: يظهر الصف `iterations` `3` منفذة و`0` فاشلة، ويظهر الصف `assertions` `3` منفذة و`0` فاشلة، ويكون رمز الخروج 0.

## 11. اختبر نفسك

ثلاثة أسئلة في `practice-ar/postman.md` تختبر المهام: Q-postman-01 (الهدف TASK-1) وQ-postman-02 (الهدف TASK-2) وQ-postman-03 (الهدف TASK-3). وسبعة أسئلة أخرى في البنك نفسه تغطي الأقسام من 2 إلى 6. أجب عنها دون الرجوع إلى المراجع؛ والمفتاح والأسباب في `practice-ar/postman.key.md`.

## 12. المصادر

1. newman npm registry: latest — https://registry.npmjs.org/newman/latest — تاريخ الاسترجاع 2026-10-15 — [KB#139]
2. newman README (GitHub raw) — https://raw.githubusercontent.com/postmanlabs/newman/develop/README.md — تاريخ الاسترجاع 2026-10-15 — [KB#140][KB#141][KB#147][KB#148][KB#149][KB#150][KB#151][KB#152][KB#153][KB#154]
3. newman LICENSE (GitHub raw) — https://raw.githubusercontent.com/postmanlabs/newman/develop/LICENSE.md — تاريخ الاسترجاع 2026-10-15 — [KB#142]
4. postman docs: Newman CLI integration — https://learning.postman.com/docs/reference/newman-cli/command-line-integration-with-newman/ — تاريخ الاسترجاع 2026-10-15 — [KB#143][KB#144][KB#145]
5. postman docs: Postman CLI installation — https://learning.postman.com/docs/postman-cli/postman-cli-installation/ — تاريخ الاسترجاع 2026-10-15 — [KB#146]
6. postman docs: Postman CLI reporters — https://learning.postman.com/docs/postman-cli/postman-cli-reporters/ — تاريخ الاسترجاع 2026-10-15 — [KB#155][KB#156]
7. postman docs: about plans — https://learning.postman.com/docs/billing/about-plans/ — تاريخ الاسترجاع 2026-10-15 — [KB#157][KB#158]
8. postman docs: test scripts — https://learning.postman.com/docs/tests-and-scripts/write-scripts/test-scripts/ — تاريخ الاسترجاع 2026-10-15 — [KB#159]
9. postman docs: intro to scripts — https://learning.postman.com/docs/tests-and-scripts/write-scripts/intro-to-scripts/ — تاريخ الاسترجاع 2026-10-15 — [KB#161]
10. postman docs: collection runs — https://learning.postman.com/docs/tests-and-scripts/running-collections/intro-to-collection-runs/ — تاريخ الاسترجاع 2026-10-15 — [KB#162]
11. postman docs: import a specification — https://learning.postman.com/docs/design-apis/specifications/import-a-specification/ — تاريخ الاسترجاع 2026-10-15 — [KB#163]
12. postman docs: mock servers overview — https://learning.postman.com/docs/design-apis/mock-apis/overview/ — تاريخ الاسترجاع 2026-10-15 — [KB#164]
13. postman docs: intro to monitors — https://learning.postman.com/docs/monitoring-your-api/intro-monitors/ — تاريخ الاسترجاع 2026-10-15 — [KB#165]
14. postman docs: Postman CLI agents and CI — https://learning.postman.com/docs/postman-cli/postman-cli-agents-and-ci/ — تاريخ الاسترجاع 2026-10-15 — [KB#166]
15. actions/upload-artifact README — https://github.com/actions/upload-artifact — تاريخ الاسترجاع 2026-10-15 — [KB#955]

غير مؤكد: ترتيب أسبقية نطاقات المتغيرات عبر كل النطاقات؛ والأمثلة الدقيقة على `pm.environment.set` و`pm.collectionVariables`؛ وأمر تسجيل الدخول في Postman CLI في CI؛ وPostman Flows؛ والأسعار الحالية خارج حقائق الخطة المجانية أعلاه.
