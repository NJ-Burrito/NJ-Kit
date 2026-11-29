<!-- en-sha: a805f4b89cad03c4e238d636538187c4d9b119e5 -->
# ZAP (formerly OWASP ZAP) — 2.17.0

> **الحالة:** حالي — آخر إصدار من ZAP ليس نسخة تجريبية هو 2.17.0، نشر في 2025-12-15 [KB#547][KB#548]. **اختلاف في الاسم يجب أن تعرفه:** الأداة التي قد تسميها "OWASP ZAP" أصبحت الآن "ZAP by Checkmarx": مشروع مفتوح المصدر مستقل يتحكم فيه فريق ZAP الأساسي وتدعمه Checkmarx [KB#544]. أخرج ZAP من OWASP في سبتمبر 2023 للحصول على تمويل كاف لمواصلة صيانة البرنامج؛ ويقول الفريق إنه ما زال يدعم OWASP [KB#545]. استخدم "ZAP" في الوثائق الجديدة. الترخيص Apache-2.0 [KB#595][KB#597].
> **المستوى:** أداة (اختبار أمان التطبيقات الديناميكي، DAST) · **آخر مراجعة:** 2026-10-16 مقابل zaproxy.org (أعيد التحقق من المدخلات بالاقتباسات في اليوم نفسه؛ وشغلت عمليات الفحص في هذه الصفحة داخل Docker في 2026-10-16)

## 1. ما هي ومتى تستخدمها

ZAP ماسح أمان مجاني للويب. يقف بينك وبين تطبيق الويب بصفته وسيطا (proxy)، أو توجهه إلى عنوان URL أو تعريف API، فيكتشف الصفحات ويبحث عن الثغرات بفحص الحركة (الفحص السلبي) وبإرسال طلبات مصنوعة (الفحص النشط). ويجد أصنافا من المشكلات مثل غياب ترويسات الأمان وعيوب ملفات تعريف الارتباط والحقن والبرمجة النصية عبر المواقع.

**استخدم ZAP عندما** تريد فحصا أمنيا أساسيا في خط الإنتاج الآلي مع كل نشر، أو أول محاولة لمهندس ضمان الجودة في اختبار الأمان قبل الاستعانة بمختبر اختراق. ويوثق فحص خط الأساس بأنه مخصص لبيئات CI/CD حتى على مواقع الإنتاج، لأنه لا ينفذ هجمات نشطة [KB#556].

**اعرف حدوده.** يربط دليل ZAP "ZAPping the OWASP Top 10 (2021)" كل فئة من القائمة العشرة الأولى لعام 2021 بمكونات ZAP وبقواعد فحص موسومة من `OWASP_2021_A01` فصاعدا، ويقول إنه لا توجد أداة آلية بالكامل تستطيع اختبار كل مخاطر القائمة العشرة [KB#588]. يجد ZAP أشياء كثيرة؛ لكنه لا يحل محل المراجعة الأمنية اليدوية ولا اختبار الاختراق.

**نقطة قانونية.** افحص فقط الأنظمة المصرح لك باختبارها. يقول تعليق إطار الأتمتة نفسه عن الفحص النشط إنه يهاجم الهدف فعليا ولا يستخدم إلا بإذن [KB#567]. ولم يعثر على بيان قانوني مستقل في صفحات التوثيق التي فحصت (غير مؤكد)، فاحصل على إذن مكتوب من مالك النظام أولا. ولا تشغل الفحص الكامل أو النشط على بيئة الإنتاج دون اتفاق.

| الحاجة | الأداة |
|---|---|
| فحص أمني أساسي في CI دون هجمات | فحص خط الأساس في ZAP [KB#556] |
| فحص عميق لتطبيق ويب في بيئة التجهيز | الفحص الكامل في ZAP [KB#560] |
| فحص واجهة API من ملف OpenAPI الخاص بها | فحص API في ZAP [KB#561] |
| الاختبار الوظيفي واختبار الواجهة | Playwright وSelenium وCypress (في صفحات أخرى) |
| إمكانية الوصول | axe-core وLighthouse (في صفحة axe) |

## 2. الإعداد

**الإصدار الذي فحص:** ZAP 2.17.0 [KB#548].

**سطح مكتب Windows.** تتطلب نسختا Windows وLinux تشغيل Java 17 أو أعلى؛ أما نسخة macOS فتضم Java 17 [KB#549]. شغل المثبت الذي نزلته، ووافق على اتفاقية الترخيص، واختر التثبيت "Standard" أو "Custom"، ثم انقر "Finish" [KB#551]. حجم مثبت Windows بمعمارية 64 بت نحو 244 MB، وتذكر صفحة التنزيل أن إصدارات ZAP غير موقعة حاليا، فيعرض Windows تحذير "isn't commonly downloaded" (تحقق من تجزئة الملف من صفحة الإصدار قبل قبول التحذير) [KB#550].

**Docker (المفضل في CI).** الصورة المستقرة هي `ghcr.io/zaproxy/zaproxy:stable` أو `zaproxy/zap-stable`؛ وتوصف الصورة المجردة `zaproxy/zap-bare` بأنها دنيا ومثالية لبيئة CI [KB#552]. والصور موجودة على Docker Hub وGitHub Container Registry ويمكن استخدام إحداهما بدل الأخرى؛ وتحدث الصورة الأسبوعية عادة كل يوم اثنين بآخر تغييرات النواة والإضافات [KB#553]. ولم تؤكد الأسماء الدقيقة ولا السجلات لوسمي الصورة الأسبوعية والليلية لهذه الصفحة (غير مؤكد؛ اقرأ صفحة Docker about قبل أن تثبت أحدهما). استخدم `stable` في CI قابل للتكرار.

```powershell
docker pull ghcr.io/zaproxy/zaproxy:stable
```

**التكامل المستمر (CI).** كل ما يحتاج إليه خط الإنتاج هو Docker وعنوان URL للهدف؛ أو استخدم إجراء GitHub (القسم 6).

## 3. دليل خطوة بخطوة

**الهدف:** تشغيل فحص خط أساس على موقع تجريبي، وقراءة النتيجة، وضبط القواعد، وجعله بوابة في خط الإنتاج الآلي. الهدف هو `https://demo.playwright.dev/todomvc/`، وهو عرض TodoMVC العام الذي تنشره Playwright للاختبار؛ وفي أنظمتك أنت افحص فقط المواقع المصرح لك بفحصها.

**الخطوة 1. شغل فحص خط الأساس.** الأمر الموثق مع تغيير الهدف [KB#556]:

```bash
docker run -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://demo.playwright.dev/todomvc/
```

يشغل فحص خط الأساس الزاحف (spider) على الهدف لمدة دقيقة واحدة افتراضيا، ثم ينتظر اكتمال الفحص السلبي، ولا ينفذ هجمات نشطة [KB#556].

**الخطوة 2. احفظ التقارير.** اربط مجلدا ومرر أعلام التقارير: `-r` لتقرير HTML، و`-w` لتقرير Markdown، و`-x` لتقرير XML، و`-J` لتقرير JSON؛ ويضبط `-m` دقائق الزاحف (الافتراضي 1) ويضبط `-T` أقصى دقائق الانتظار لبدء ZAP والفحص السلبي [KB#559]. صيغة التوثيق (Linux/macOS؛ وعلى Windows صيغة الربط في صفحة ZAP Docker):

```bash
docker run -v $(pwd):/zap/wrk/:rw -t ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py -t https://demo.playwright.dev/todomvc/ -r baseline.html -J baseline.json -m 3
```

**الخطوة 3. اقرأ ملخص وحدة التحكم.** انتهى التشغيل التجريبي على الموقع بسطر بالصيغة `FAIL-NEW: 0  FAIL-INPROG: 0  WARN-NEW: 7  WARN-INPROG: 0  INFO: 0  IGNORE: 0  PASS: 59`؛ وتغيرت أعداد WARN وPASS بين التشغيلات لأن الزاحف وصل إلى عناوين مختلفة، فاحكم بعدد FAIL وأسماء القواعد لا بالمجاميع. وكانت قواعد WARN المذكورة هناك غياب ترويسات مكافحة اختطاف النقرات و`X-Content-Type-Options` وسياسة أمان المحتوى. وافتراضيا يبلغ سكربت خط الأساس عن كل تنبيه بصفته WARN [KB#557].

**الخطوة 4. افرز.** لكل WARN قرر: مشكلة حقيقية (افتح عيبا)، أو مخاطرة مقبولة (IGNORE مع سبب مكتوب)، أو واجب الإصلاح (FAIL). افتح `baseline.html`؛ يعرض كل تنبيه مستوى مخاطرة من Informational أو Low أو Medium أو High [KB#580] (مثلا Directory Browsing متوسط وPrivate IP Disclosure منخفض)، ونوعا (نشط أو سلبي) ومعرفات CWE/WASC [KB#583].

**الخطوة 5. اضبط بملف تهيئة.** ولد ملف تهيئة افتراضيا بالخيار `-g gen.conf` ثم حرره؛ والملف الممرر بالخيار `-c` (أو `-u` لعنوان URL) يستطيع تغيير القواعد إلى INFO أو IGNORE أو FAIL [KB#557]. في الملف المولد يحمل السطر معرف القاعدة والإجراء واسم القاعدة مفصولة بعلامات جدولة، مثل `10021` و`WARN` و`(X-Content-Type-Options Header Missing)`؛ غير `WARN` إلى `FAIL` لقاعدة لا تتسامح معها، أو إلى `IGNORE` لإيجابي كاذب موثق. وفي التشغيل التجريبي جعل ضبط القاعدة 10021 على `FAIL` الملخص يبدأ بالنص `FAIL-NEW: 1` ورمز الخروج 1.

**الخطوة 6. استخدم رمز الخروج.** يخرج `zap-baseline.py` بالرمز 0 عند النجاح، و1 عند وجود FAIL واحد على الأقل، و2 عند وجود WARN واحد على الأقل دون FAIL، و3 لأي فشل آخر [KB#558]. في CI اعتبر 1 إفشالا للبناء وقرر هل يفشله 2 أيضا (تبدأ فرق كثيرة بالتسامح مع 2 ثم تشدد).

**الخطوة 7. افتح العيوب.** افتح عيبا واحدا لكل مشكلة مستقلة، مع عنوان URL واسم التنبيه والدليل الذي التقطه ZAP ومستوى المخاطرة وإشارة إلى فئة OWASP Top 10 المعنية (انظر 4.6).

## 4. الميزات الأساسية مع أمثلة

### 4.1 أنواع الفحص
| السكربت | ماذا يفعل | المصدر |
|---|---|---|
| `zap-baseline.py` | الزاحف (دقيقة واحدة افتراضيا) ثم الفحص السلبي؛ دون هجمات نشطة [KB#556] | |
| `zap-full-scan.py` | الزاحف (دون حد زمني افتراضيا)، والزاحف الحديث اختياريا، ثم فحص نشط كامل؛ ينفذ هجمات حقيقية وقد يعمل وقتا طويلا [KB#560] | |
| `zap-api-scan.py -t <target> -f openapi\|soap\|graphql` | يستورد تعريف API ويشغل فحصا نشطا مضبوطا لواجهات API؛ وتذكر الوثائق أنه لا يبحث عن أشياء مثل XSS [KB#561] | |

يتخطى الخيار `-S` (الوضع الآمن) في فحص API الفحص النشط وينفذ فحص خط أساس بدلا منه؛ وأكواد الخروج مطابقة لخط الأساس [KB#562]. يستورد هذا المثال تعريف Swagger Petstore العام الموجود للاختبار بالوضع الآمن:

```bash
docker run -v $(pwd):/zap/wrk/:rw -t ghcr.io/zaproxy/zaproxy:stable \
  zap-api-scan.py -t https://petstore.swagger.io/v2/swagger.json -f openapi -S -r api.html
```

(صيغتا الخيارين `-f openapi` و`-t` من توثيق فحص API [KB#561]؛ وعلم التقرير `-r` هو نفسه في خط الأساس [KB#559]. وانتهى التشغيل التجريبي برمز الخروج 2، أي WARN دون FAIL.)

### 4.2 الزواحف
يبدأ الزاحف التقليدي من عناوين URL أولية، ويجلب كل مورد، ويحدد الروابط التشعبية ويضيف الموارد الجديدة للزيارة بشكل تكراري [KB#563]. وتدمج إضافة AJAX Spider الزاحف Crawljax؛ وتقول الوثائق إنها لم تعد الخيار الموصى به لتطبيقات الويب الحديثة وتوصي بالزاحف Client Spider بدلا منها [KB#564]. وفي التطبيق ذي الصفحة الواحدة لا يجد الزاحف التقليدي إلا القليل: استخدم خيارات الزاحف الحديث أو زاحف العميل.

### 4.3 الفحص السلبي والفحص النشط
افتراضيا يفحص ZAP سلبيا كل الرسائل (HTTP وWebSocket) المرسلة إلى التطبيق؛ والفحص السلبي لا يغير الرسائل وهو آمن [KB#565]. أما قواعد الفحص النشط فترسل سلاسل هجوم إلى الهدف وتفحص الاستجابات؛ فمثلا ترسل قاعدة Code Injection سلاسل هجوم PHP وASP قيما لمعاملات عنوان URL [KB#566]. ولهذا يحتاج الفحص النشط إلى إذن وإلى بيئة اختبار يمكن التخلي عنها.

### 4.4 السياقات والمصادقة
السياق (context) مجموعة تعابير نمطية تطبق على كل عناوين URL في شجرة المواقع؛ ويجب أن تطابق التعابير عنوان URL كاملا، وتوصي الوثائق بسياق واحد لكل تطبيق ويب قيد الاختبار [KB#568]. وطرق المصادقة المتاحة لسياق في إطار الأتمتة هي manual وhttp وform وjson وscript وautodetect وbrowser وclient [KB#569]. استخدم مستخدم اختبار مخصصا، لا حساب مسؤول أبدا، واستثن عناوين الخروج والحذف عبر `excludePaths` كي لا يخرج الفحص نفسه من الجلسة أو يحذف بيانات.

### 4.5 إطار الأتمتة (خطط YAML)
عنصر `env` في أعلى الخطة إلزامي ويحمل قائمة إلزامية من سياق واحد أو أكثر، لكل منها `name` وقائمة `urls` [KB#570]؛ والحقلان `includePaths` و`excludePaths` اختياريان في السياق. وتضبط مهمة `exitStatus` أكواد الخروج من النتائج: يقبل `errorLevel` و`warnLevel` القيم Informational أو Low أو Medium أو High؛ والقيم الافتراضية هي 0 للمفتاح `okExitValue`، و1 للمفتاح `errorExitValue`، و2 للمفتاح `warnExitValue` [KB#575]. وترسل مهمة `requestor` قائمة طلبات (url وname وmethod الافتراضي GET وhttpVersion الافتراضي HTTP/1.1)، مثلا لطلبات موثقة [KB#577].

```yaml
env:
  contexts:
    - name: todomvc
      urls:
        - https://demo.playwright.dev/todomvc/
jobs:
  - type: spider
  - type: passiveScan-wait
  # - type: activeScan        # attacks the target: own staging, written permission only [KB#567]
  - type: exitStatus
    parameters:
      errorLevel: High
      warnLevel: Medium
```

ولم تؤكد معاملات مهمتي `spider` و`passiveScan-wait` من الصفحات التي جلبت (غير مؤكد؛ تستخدم الخطة أعلاه قيمهما الافتراضية)، فراجع صفحات المهام قبل الاعتماد عليها. وقد وجد التشغيل التجريبي 97 عنوان URL وانتهى بالتحذير "An alert has been raised with a risk of at least: Medium" ورمز الخروج 2. احفظها باسم `zap.yaml` وشغل الخطة في Docker بالأمر [KB#573]:

```bash
docker run -v $(pwd):/zap/wrk/:rw -t zaproxy/zap-stable zap.sh -cmd -autorun /zap/wrk/zap.yaml
```

### 4.6 العلاقة بقائمة OWASP Top 10
تحمل قواعد ZAP وسوما تربطها بفئات القائمة العشرة (من `OWASP_2021_A01` فصاعدا) [KB#588]. عندما تكتب تقريرك اذكر الفئة كي يتعرف عليها المطورون والمدققون. ولا تدع «ZAP نظيف» يعني «آمن أمام القائمة العشرة»: فالدليل نفسه يقول إنه لا توجد أداة آلية بالكامل تستطيع اختبار كل مخاطر القائمة العشرة [KB#588].

### 4.7 HUD
تجلب HUD معلومات ZAP ووظائفه إلى المتصفح؛ وهي معطلة افتراضيا في وضع daemon لأن كثيرين يستخدمون هذا الوضع للاختبار الآلي، وتعمل في وضعي سطح المكتب وdaemon [KB#585]. وهي طريقة جيدة لاستكشاف موقع يدويا بينما يسجل ZAP سلبيا.

### 4.8 التقارير
تقارير خط الأساس والفحص الكامل وفحص API: `-r` و`-w` و`-x` و`-J` [KB#559]. وتتضمن تقارير ZAP تقرير "Risk and Confidence HTML" وقسم "Alert Counts by Risk and Confidence" [KB#593]. ولم تجد تعريفات مستويات الثقة High/Medium/Low في النص الذي جلب (غير مؤكد): لا تشرح الثقة بأكثر من «درجة يقين ZAP نفسه بأن التنبيه حقيقي».

## 5. أفضل الممارسات

1. **احصل على تفويض مكتوب** وافحص بيئة اختبار [KB#567].
2. **فحص خط الأساس مع كل بناء، والفحص الكامل ليليا أو مع كل إصدار** في بيئة التجهيز [KB#556][KB#560].
3. **استخدم سياقا واحدا لكل تطبيق ومستخدم اختبار مخصصا** [KB#568].
4. **استثن عناوين URL المدمرة** (الخروج والحذف والدفع).
5. **اضبط ولا تكتم.** انقل القواعد إلى IGNORE بسبب مكتوب فقط [KB#557].
6. **افشل بحسب المخاطرة لا الضجيج:** اضبط FAIL لقواعد مختارة واستخدم أكواد الخروج [KB#558].
7. **ثبت الصورة** (وسم `stable` في تاريخ معروف أو وسم إصدار) كي تكون النتائج قابلة للمقارنة [KB#552].
8. **احفظ التقارير نواتج للبناء** [KB#559].
9. **اقرن الفحص بمراجعة يدوية؛** وسجل أي فئات من القائمة العشرة يغطيها الفحص وأيها تحتاج إلى إنسان [KB#588].

## 6. التكامل

**إجراء GitHub.** يشغل الإجراء `zaproxy/action-baseline` فحص خط الأساس على هدف ويحافظ على بلاغ (issue) في مستودع GitHub؛ ومن مدخلاته `target` و`docker_name` و`cmd_options` و`allow_issue_writing` و`fail_action` [KB#590]. وترخيصه Apache-2.0 [KB#600].

```yaml
name: zap-baseline
on:
  workflow_dispatch:
  schedule:
    - cron: '0 3 * * *'
jobs:
  zap:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - name: ZAP baseline
        uses: zaproxy/action-baseline@v0.15.0
        with:
          target: 'https://demo.playwright.dev/todomvc/'
          docker_name: 'ghcr.io/zaproxy/zaproxy:stable'
          cmd_options: '-a'
```

وجه `target` إلى موقع التجهيز الخاص بك بعد حصولك على الإذن. والتثبيت `v0.15.0` هو الإصدار في مثال README الخاص بالإجراء ولم يفحص مقابل أحدث وسم: تأكد منه قبل الاستخدام. أو شغل أمر Docker من الخطوة 1 في خطوة `run:` عادية وارفع التقرير بالإجراء `actions/upload-artifact` (صفحة GitHub Actions [KB#955]).

**Azure Pipelines.** شغل فحص خط الأساس في Docker ضمن خطوة `script:`؛ وانشر `baseline.html` ناتجا لخط الإنتاج (صفحة Azure DevOps).

**Jira.** سجل كل نتيجة مؤكدة عيبا (Bug) مع اسم تنبيه ZAP وعنوان URL والمخاطرة ووسم القائمة العشرة؛ واربطه بالقصة قيد الاختبار.

**التقارير.** HTML للناس، وJSON/XML للأدوات [KB#559].

## 7. المآزق الشائعة وكيف تتجنبها

| المأزق | سبب حدوثه | كيف تتجنبه | علامة الإنذار المبكر |
|---|---|---|---|
| الفحص دون إذن | الحماس | تفويض مكتوب [KB#567] | تذكرة حادثة أمنية |
| فحص كامل على الإنتاج | الخلط بين خط الأساس والفحص الكامل | خط الأساس فقط على الإنتاج [KB#556][KB#560] | بيانات أنشأها الفحص أو غيرها |
| الفحص يخرج من الجلسة أو يحذف بيانات | لا استثناءات | استثن مسارات الخروج والحذف [KB#570] | يجد الزاحف صفحات قليلة بعد الدخول |
| «أخضر» لأن الزاحف لم يجد شيئا | لم يزحف على تطبيق الصفحة الواحدة | الزاحف الحديث أو زاحف العميل [KB#564] | عناوين URL قليلة جدا في التقرير |
| قراءة WARN على أنه FAIL (أو العكس) | القيم الافتراضية [KB#557] | اعرف أكواد الخروج [KB#558] | خط الإنتاج أحمر دائما أو لا يحمر أبدا |
| تجاهل كل شيء للحصول على الأخضر | إرهاق الضجيج | IGNORE مع الأسباب؛ ومراجعة شهرية | قائمة التجاهل تنمو |
| ادعاء تغطية القائمة العشرة | صياغة تسويقية | قل ما اختبر فعلا [KB#588] | أسئلة المدققين |
| تجاهل تحذير المثبت غير الموقع | العادة [KB#550] | تحقق من المجموع الاختباري في صفحة الإصدار [KB#548] | مثبت من موقع مرآة |
| اسم قديم في الوثائق | عادة قديمة | "ZAP (by Checkmarx)" [KB#544][KB#545] | نتائج بحث غير متطابقة |

## 8. ملاحظات المرشد

**تعلم أولا:** الفرق بين الاختبار السلبي والنشط، ولماذا يهم الإذن، وما الذي يفعله فحص خط الأساس وما الذي لا يفعله [KB#556][KB#565][KB#566].

**تدرب هذا الأسبوع:** اليوم 1 ثبت ZAP أو اسحب صورة Docker [KB#552]. اليوم 2 شغل خط الأساس على موقع تدريب مسموح لك بفحصه، مثل عرض TodoMVC في القسم 3. اليوم 3 اقرأ كل WARN وصنفه. اليوم 4 أنشئ ملف تهيئة يفشل عند قاعدة واحدة [KB#557][KB#558]. اليوم 5 شغله في CI وأرفق تقرير HTML.

**خطأ يقع فيه المبتدئون:** تشغيل فحص نشط كامل على بيئة اختبار مشتركة في ساعات العمل، فيغرقها ببيانات عديمة القيمة. اتفق على نافذة زمنية وعلى تنظيف بعدها.

**كيف تظهر المهارة في العمل:** أر الفريق نتيجة ترويسات أمان أصلحت في عصر واحد لأن خط الأساس التقطها، مع التقرير مرفقا بطلب السحب (pull request). وانتبه للصياغة: «لم يجد فحص ZAP لخط الأساس مشكلات» عبارة عن فحص خط الأساس وحده.

## 9. دراسة حالة توضيحية

*سيناريو توضيحي، وليس شركة حقيقية.*

**السياق.** بوابة حجز موجهة للجمهور تنشر كل أسبوع. ويجري الاختبار الأمني مرة في السنة على يد شركة خارجية.

**المشكلة.** بين الاختبارات السنوية تصل ترويسات ناقصة وعلامات ملفات تعريف الارتباط الناقصة إلى الإنتاج مرارا.

**ما طبق.** أضاف مهندس ضمان الجودة فحص خط أساس من ZAP على نشر بيئة التجهيز بعد كل إصدار [KB#556]، مع ملف تهيئة يضبط FAIL لعلامات ملفات تعريف الارتباط الناقصة وترويسات الأمان الناقصة [KB#557]، واستخدم أكواد الخروج بوابة [KB#558]، وحفظ تقرير HTML [KB#559]. وشغل فحص كامل شهريا على نسخة من بيئة التجهيز، بإذن [KB#560][KB#567]. ووسمت النتائج بفئات القائمة العشرة [KB#588].

**النتيجة القابلة للقياس (أرقام السيناريو).** انخفضت نتائج الترويسات وملفات تعريف الارتباط التي تصل إلى الإنتاج من تسع في ربع سنة إلى واحدة؛ وكان في تقرير الاختبار الخارجي السنوي نتائج مكررة أقل.

**الدرس.** فحص أساسي رخيص وقابل للتكرار ينقل عيوب الأمان السهلة إلى مرحلة البناء، حيث تكلف دقائق لا أسابيع.

## 10. افعلها بنفسك

ثلاث مهام على أهداف تجريبية عامة مبنية للاختبار: `https://demo.playwright.dev/todomvc/` وتعريف Swagger Petstore `https://petstore.swagger.io/v2/swagger.json`. تستخدم Docker (القسم 2) وفحوصا سلبية فقط؛ ولا توجه هذه الأوامر أبدا إلى موقع قد لا يحق لك فحصه. اعمل في مجلد فارغ. لكل مهمة اختبار إنجاز واحد: شغل الأمر؛ ويجب أن يطبع ما هو متوقع. ولا تعطى خطوات.

### المهمة 1: فحص خط أساس مع تقرير JSON

شغل فحص خط الأساس على عرض TodoMVC واكتب تقرير JSON باسم `task1.json` في مجلدك.

يتم الإنجاز عندما:

```powershell
docker run --rm -v "${PWD}:/zap/wrk/:rw" -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://demo.playwright.dev/todomvc/ -J task1.json
"exit $LASTEXITCODE"
```

المتوقع: يبدأ سطر الملخص بالنص `FAIL-NEW: 0`، ويوجد الملف `task1.json`، ورمز الخروج المطبوع هو 2، لأن الفحص يبلغ عن تنبيهات WARN ولا يبلغ عن FAIL [KB#558].

### المهمة 2: حول قاعدة واحدة إلى فشل

اجعل فحص خط الأساس يفشل عند قاعدة واحدة: ولد ملف قواعد بالخيار `-g`، وغير إجراء القاعدة 10021 (X-Content-Type-Options Header Missing) من `WARN` إلى `FAIL`، وسمه `task2.conf`. ثم شغل الفحص نفسه بهذا الملف.

يتم الإنجاز عندما:

```powershell
docker run --rm -v "${PWD}:/zap/wrk/:rw" -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://demo.playwright.dev/todomvc/ -c task2.conf
"exit $LASTEXITCODE"
```

المتوقع: يحتوي المخرج على السطر `FAIL-NEW: X-Content-Type-Options Header Missing [10021]`، ويبدأ الملخص بالنص `FAIL-NEW: 1`، ورمز الخروج المطبوع هو 1 [KB#558].

### المهمة 3: فحص API بالوضع الآمن

افحص تعريف Petstore بصيغة OpenAPI بفحص API في الوضع الآمن، الذي ينفذ خط أساس بدلا من هجوم نشط، واحفظ تقرير HTML باسم `task3.html`.

يتم الإنجاز عندما:

```powershell
docker run --rm -v "${PWD}:/zap/wrk/:rw" -t ghcr.io/zaproxy/zaproxy:stable zap-api-scan.py -t https://petstore.swagger.io/v2/swagger.json -f openapi -S -r task3.html
"exit $LASTEXITCODE"
```

المتوقع: يبدأ الملخص بالنص `FAIL-NEW: 0`، ويوجد الملف `task3.html`، ورمز الخروج المطبوع هو 2 [KB#562].

## 11. اختبر نفسك

ثلاثة أسئلة في `practice-ar/owasp-zap.md` تختبر المهام: Q-owasp-zap-01 (الهدف TASK-1) وQ-owasp-zap-02 (الهدف TASK-2) وQ-owasp-zap-03 (الهدف TASK-3). وسبعة أسئلة أخرى في البنك نفسه تغطي الأقسام 2 إلى 6. أجب عنها دون النظر إلى المراجع؛ والمفتاح والأسباب في `practice-ar/owasp-zap.key.md`.

## 12. المصادر

1. zaproxy docs: ZAP ownership — https://www.zaproxy.org/docs/zap-ownership/ — تاريخ الاسترجاع 2026-10-15 — [KB#544][KB#545]
2. zaproxy GitHub: latest release API — https://api.github.com/repos/zaproxy/zaproxy/releases/latest — تاريخ الاسترجاع 2026-10-15 — [KB#547]
3. zaproxy docs: download page — https://www.zaproxy.org/download/ — تاريخ الاسترجاع 2026-10-15 — [KB#548][KB#549][KB#550][KB#551][KB#552]
4. zaproxy docs: Docker about — https://www.zaproxy.org/docs/docker/about/ — تاريخ الاسترجاع 2026-10-15 — [KB#553][KB#573]
5. zaproxy docs: Docker baseline scan — https://www.zaproxy.org/docs/docker/baseline-scan/ — تاريخ الاسترجاع 2026-10-15 — [KB#556][KB#557][KB#558][KB#559]
6. zaproxy docs: Docker full scan — https://www.zaproxy.org/docs/docker/full-scan/ — تاريخ الاسترجاع 2026-10-15 — [KB#560]
7. zaproxy docs: Docker API scan — https://www.zaproxy.org/docs/docker/api-scan/ — تاريخ الاسترجاع 2026-10-15 — [KB#561][KB#562]
8. zaproxy docs: Spider add-on — https://www.zaproxy.org/docs/desktop/addons/spider/ — تاريخ الاسترجاع 2026-10-15 — [KB#563]
9. zaproxy docs: AJAX Spider add-on — https://www.zaproxy.org/docs/desktop/addons/ajax-spider/ — تاريخ الاسترجاع 2026-10-15 — [KB#564]
10. zaproxy docs: Passive Scanner add-on — https://www.zaproxy.org/docs/desktop/addons/passive-scanner/ — تاريخ الاسترجاع 2026-10-15 — [KB#565]
11. zaproxy docs: Active Scan Rules add-on — https://www.zaproxy.org/docs/desktop/addons/active-scan-rules/ — تاريخ الاسترجاع 2026-10-15 — [KB#566]
12. zaproxy docs: Automation Framework activeScan job — https://www.zaproxy.org/docs/desktop/addons/automation-framework/job-ascan/ — تاريخ الاسترجاع 2026-10-15 — [KB#567]
13. zaproxy docs: Contexts — https://www.zaproxy.org/docs/desktop/start/features/contexts/ — تاريخ الاسترجاع 2026-10-15 — [KB#568]
14. zaproxy docs: Automation Framework environment — https://www.zaproxy.org/docs/desktop/addons/automation-framework/environment/ — تاريخ الاسترجاع 2026-10-15 — [KB#569][KB#570]
15. zaproxy docs: Automation Framework exitStatus job — https://www.zaproxy.org/docs/desktop/addons/automation-framework/job-exitstatus/ — تاريخ الاسترجاع 2026-10-15 — [KB#575]
16. zaproxy docs: Automation Framework requestor job — https://www.zaproxy.org/docs/desktop/addons/automation-framework/job-requestor/ — تاريخ الاسترجاع 2026-10-15 — [KB#577]
17. zaproxy docs: Alert details (risk levels) — https://www.zaproxy.org/docs/alerts/ — تاريخ الاسترجاع 2026-10-15 — [KB#580][KB#583]
18. zaproxy docs: HUD add-on — https://www.zaproxy.org/docs/desktop/addons/hud/ — تاريخ الاسترجاع 2026-10-15 — [KB#585]
19. zaproxy docs: ZAPping the Top 10 2021 — https://www.zaproxy.org/docs/guides/zapping-the-top-10-2021 — تاريخ الاسترجاع 2026-10-15 — [KB#588]
20. zaproxy GitHub: action-baseline README — https://api.github.com/repos/zaproxy/action-baseline/contents/README.md — تاريخ الاسترجاع 2026-10-15 — [KB#590]
21. zaproxy docs: Report risk and confidence — https://www.zaproxy.org/docs/desktop/addons/report-generation/report-risk-confidence/ — تاريخ الاسترجاع 2026-10-15 — [KB#593]
22. zaproxy GitHub: repo metadata (license) — https://api.github.com/repos/zaproxy/zaproxy — تاريخ الاسترجاع 2026-10-15 — [KB#595]
23. zaproxy GitHub: LICENSE — https://github.com/zaproxy/zaproxy/blob/main/LICENSE — تاريخ الاسترجاع 2026-10-15 — [KB#597]
24. zaproxy/action-baseline GitHub: repo metadata (license) — https://api.github.com/repos/zaproxy/action-baseline — تاريخ الاسترجاع 2026-10-15 — [KB#600]
25. actions/upload-artifact README — https://github.com/actions/upload-artifact — تاريخ الاسترجاع 2026-10-15 — [KB#955]

غير مؤكد: تعريفات مستويات الثقة؛ وبيان قانوني مستقل للاختبار المصرح به؛ ومعاملات مهام الزاحف وانتظار الفحص السلبي والتقرير في إطار الأتمتة؛ وأحدث وسم المستودع `zaproxy/action-baseline`. نقطة التفتيش البحثية: `research/owasp-zap.md`.
