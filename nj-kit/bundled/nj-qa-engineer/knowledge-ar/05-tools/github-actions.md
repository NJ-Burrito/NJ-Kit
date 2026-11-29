<!-- en-sha: c4beff1b5d90df326d08a660932ac6a4aa58b0f1 -->
# Git مع GitHub Actions لاختبارات CI — Git 2.56.0

> **الحالة:** حالي — Git 2.56.0 كما هو مذكور في صفحة التثبيت على git-scm.com [KB#926]. GitHub Actions خدمة مستضافة، ولا ينطبق عليها إصدار واحد. إصدارات الإجراءات المعروضة أدناه هي الإصدارات الواردة في ملف README الخاص بكل إجراء بتاريخ 2026-10-15: `actions/checkout@v7` [KB#963]، و`actions/setup-node@v7` [KB#964]، و`actions/upload-artifact@v7` [KB#955]، و`actions/cache@v6` [KB#954].
> **المستوى:** أداة (التحكم في الإصدارات والتكامل المستمر (CI)) · **آخر فحص:** 2026-10-15 مقابل git-scm.com وdocs.github.com

## 1. ما هو ومتى تستخدمه

**Git** يسجل تاريخ ملفاتك حتى يتمكن الفريق من العمل بالتوازي، ومراجعة التغييرات، والرجوع إلى الماضي. شيفرة الاختبار، وبيانات الاختبار، وخطط الاختبار بصيغة Markdown، وملفات CI كلها تنتمي إلى Git. **GitHub Actions** هي خدمة الأتمتة المرتبطة بمستودع GitHub: يبدأ *سير العمل (workflow)* (ملف YAML) عند *حدث (event)*، مثل الدفع (push) أو طلب السحب (pull request) أو جدول زمني، وينفذ *المهام (jobs)* على جهاز، ويبلغ عن النجاح أو الفشل في الإيداع.

**استخدمهما عندما** يجب أن تعمل اختباراتك تلقائيا مع كل تغيير، فيكتشف الاختبار المعطل أو المنتج المعطل خلال دقائق، والمؤلف ما زال يتذكر التغيير. بالنسبة لمهندس ضمان الجودة (QA Engineer) يعني ذلك: تدفع اختبارا، فيشغله خط الإنتاج الآلي على جهاز نظيف، ويمنع الفحص الأحمر الدمج عندما يجب أن يمنعه.

| الحاجة | GitHub Actions | Azure Pipelines | Jenkins (غير مشمول) |
|---|---|---|---|
| مكان وجود الشيفرة | GitHub | Azure Repos أو GitHub | أي مكان |
| ملف خط الإنتاج | `.github/workflows/*.yml` [KB#941] | `azure-pipelines.yml` | Jenkinsfile |
| الأجهزة المستضافة | أجهزة افتراضية: Ubuntu، Windows، macOS [KB#950] | مستضافة من Microsoft [KB#430] | تستضيفها بنفسك |

## 2. الإعداد

**Git على Windows.** ثبت Git for Windows (تذكر صفحة التثبيت على git-scm.com أن الإصدار الحالي هو 2.56.0 [KB#926])، ثم تحقق:

```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "you@company.example"
```

**المستودع.** أنشئ المستودع على GitHub، ثم نفذ `git clone <url>`: ينسخ هذا الأمر المستودع إلى مجلد جديد [KB#928].

**Actions.** لا يلزم تثبيت: يجب حفظ ملفات سير العمل في المجلد `.github/workflows` داخل المستودع [KB#941]. تتوفر منفذات التشغيل (runners) المستضافة من GitHub مع Ubuntu Linux أو Windows أو macOS؛ وكل منها جهاز افتراضي جديد تستضيفه GitHub [KB#950]، لذلك يبدأ كل تشغيل نظيفا. التسميات الموثقة في أمثلة سير العمل هي `ubuntu-latest` و`windows-latest` [KB#951].

**حدود الخطة (كما وردت في وثائق الفوترة).** استخدام منفذات التشغيل القياسية المستضافة من GitHub مجاني في المستودعات العامة [KB#961]. أما الحصة المسموحة من الدقائق ومساحة تخزين النواتج لكل خطة في المستودعات الخاصة، ومضاعفات الدقائق لمنفذات Windows وmacOS، فهي غير مؤكد هنا (تعذر ربط جدول الفوترة بصف خطة واحدة)؛ اقرأ صفحة الفوترة الخاصة بخطتك قبل تشغيل مجموعات اختبار ثقيلة على المستودعات الخاصة أو على Windows.

**الأسرار (secrets).** أضفها في إعدادات المستودع، واستدعها بالسياق `secrets` كما في `${{ secrets.NAME }}` [KB#958].

## 3. دليل خطوة بخطوة

**الهدف:** ضع مجموعة اختبارات Playwright (أو أي مجموعة npm) في Git، واعمل على فرع، وافتح طلب السحب (pull request)، واجعل سير العمل يشغل الاختبارات ويمنع الدمج عند الفشل.

**الخطوة 1. ابدأ من حالة نظيفة.**

```bash
git status                     # working tree status [KB#936]
git pull                       # fetch and integrate remote changes [KB#932]
```

**الخطوة 2. أنشئ فرعا.** ينشئ `git switch -c <new-branch-name>` فرعا جديدا وينتقل إليه [KB#927]:

```bash
git switch -c test/SHOP-231-coupon-checks
```

**الخطوة 3. اعمل تغييرا ثم نفذ الإيداع (commit).** يضع `git add` محتويات الملفات في الفهرس (index) [KB#929]، ويسجل `git commit` التغييرات في المستودع [KB#930]:

```bash
git add tests/coupon.spec.ts
git commit -m "SHOP-231: add coupon negative tests"
git log --oneline -5           # commit logs [KB#937]
```

**الخطوة 4. ادفع الفرع (push).** يحدث `git push` المراجع البعيدة مع الكائنات المرتبطة بها [KB#931]:

```bash
git push -u origin test/SHOP-231-coupon-checks
```

**الخطوة 5. أضف سير العمل** `.github/workflows/test-ci.yml` (مركب من أجزاء موثقة؛ فحصته أداة actionlint، ولم يشغل على GitHub):

```yaml
name: test-ci
on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: 24
      - run: npm ci
      - run: npx playwright install --with-deps
      - run: npx playwright test
        env:
          SHOP_PASSWORD: ${{ secrets.SHOP_PASSWORD }}
      - name: Upload test results
        if: ${{ !cancelled() }}
        uses: actions/upload-artifact@v7
        with:
          name: test-results
          path: playwright-report/
          retention-days: 5
      - name: Job summary
        if: ${{ !cancelled() }}
        run: echo "Tests finished for ${{ github.sha }}" >> $GITHUB_STEP_SUMMARY
```

ومعنى كل جزء: تسرد `on` الأحداث: push، وpull_request، و`workflow_dispatch`، وهذا الأخير يجب ضبطه تحت `on:` ليصبح ممكنا تشغيل سير العمل يدويا [KB#949]. يحدد `jobs.<id>.runs-on` نوع الجهاز [KB#942]. يلغي `concurrency` مع `cancel-in-progress: true` التشغيلات الجارية في المجموعة نفسها [KB#947]، فلا يضيع دفع قديم دقائق. يستخدم `if: ${{ !cancelled() }}` دالة فحص حالة داخل `if:`، وهذا مسموح لدوال مثل `always()` و`failure()` [KB#945]، وهنا لكي ترفع التقارير حتى عند فشل الاختبارات. لا يمكن أن تتجاوز `retention-days` الحد الذي يحدده المستودع أو المنظمة أو المؤسسة [KB#956]. يضيف `echo markdown >> $GITHUB_STEP_SUMMARY` نص Markdown إلى ملخص المهمة [KB#957]. تم تركيب الصيغة الحرفية `if: ${{ !cancelled() }}` من الدالة الموثقة، ولم تنسخ من مثال في الوثائق.

**الخطوة 6. افتح طلب السحب واقرأ الفحص.** تعرض صفحة PR نتيجة الفحص نجاحا أو فشلا؛ انقر *Details* لقراءة السجلات وتنزيل الناتج.

**الخطوة 7. اجعله بوابة.** يجب أن تنجح فحوصات الحالة المطلوبة (required status checks) في الفرع المحمي قبل أن يتمكن المتعاونون من دمج التغييرات فيه [KB#962]. في *Settings > Branches*، أضف قاعدة حماية للفرع `main`، واختر مهمة سير العمل كفحص مطلوب. ربط اسم المهمة بالاسم الدقيق للفحص المطلوب غير مؤكد في النص الذي تم جلبه: اختره من القائمة التي تعرضها GitHub بعد أول تشغيل.

**الخطوة 8. ادمج.** بعد المراجعة والفحوص الخضراء، ادمج التغييرات. ثم نفذ `git switch main && git pull` واحذف الفرع.

## 4. الميزات الأساسية مع أمثلة

### 4.1 أوامر Git التي يستخدمها QA يوميا
| الأمر | المعنى |
|---|---|
| `git clone <url>` | ينسخ مستودعا إلى مجلد جديد [KB#928] |
| `git status` | يعرض حالة شجرة العمل [KB#936] |
| `git add <file>` | يضع محتويات الملف في الفهرس [KB#929] |
| `git commit` | يسجل التغييرات في المستودع [KB#930] |
| `git switch -c <name>` | ينشئ فرعا جديدا وينتقل إليه [KB#927] |
| `git fetch` | ينزل الكائنات والمراجع من مستودع آخر دون دمج [KB#933] |
| `git pull` | يجلب من مستودع آخر أو من فرع محلي ويدمج التغييرات معه [KB#932] |
| `git push` | يحدث المراجع البعيدة مع الكائنات المرتبطة بها [KB#931] |
| `git merge` | يدمج تاريخين للتطوير أو أكثر معا [KB#934] |
| `git rebase` | يعيد تطبيق الإيداعات فوق رأس قاعدة أخرى [KB#935] |
| `git log` | يعرض سجلات الإيداع [KB#937] |
| `git stash` | يخزن التغييرات الموجودة في شجرة عمل غير نظيفة بعيدا مؤقتا [KB#938] |
| `git tag` | ينشئ الوسوم أو يعرضها أو يحذفها أو يتحقق منها [KB#939] |

**مثال محلول: أنت في منتصف تغيير، ويطلب منك أحد المطورين فحص خلل (bug) في `main`.**

```bash
git stash                      # park uncommitted work [KB#938]
git switch main
git pull
# ...reproduce the bug, write the failing test...
git switch test/SHOP-231-coupon-checks
git stash pop                  # bring the parked work back
```

**مثال محلول: فرعك متأخر عن `main`.** نفذ `git fetch`، ثم إما `git merge origin/main` (يدمج التاريخين ويحتفظ بإيداع الدمج)، أو `git rebase origin/main` (يعيد تطبيق إيداعاتك فوق رأس `main`، فيعطيك تاريخا خطيا). القاعدة: أعد الأساس (rebase) فقط للإيداعات التي لم يبن عليها أحد عملا آخر؛ ولا تعد الأساس أبدا لفرع مشترك.

**الوسوم (Tags)** تحدد الإصدارات: `git tag -a release-candidate -m "release candidate"`، ثم ادفع الوسم باسمه (صيغة مثال من الكتاب).

### 4.2 ملف `.gitignore`
تقرأ الأنماط من ملف `.gitignore` في المجلد نفسه الذي يوجد فيه المسار، أو في أي مجلد أب حتى المستوى الأعلى لشجرة العمل [KB#940]. لمشروع اختبار:

```
node_modules/
test-results/
playwright-report/
playwright/.auth/
.env
```

### 4.3 بنية سير العمل
الأسماء الأساسية: `name`، و`on`، و`jobs.<id>.runs-on` [KB#942]، و`steps` (`uses` للإجراءات، `run` للأوامر)، و`with`، و`env`. تسمي `jobs.<job_id>.needs` المهام التي يجب أن تكتمل بنجاح قبل تشغيل هذه المهمة [KB#943]؛ ومع `if: always()` تعمل المهمة حتى عندما لا تنجح المهمة التي تعتمد عليها [KB#944]. استخدم `needs` لتشغيل مهمة الاختبار الشامل (end-to-end) بعد نجاح مهمة اختبار الوحدة فقط.

```yaml
jobs:
  unit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npm run test:unit
  e2e:
    needs: unit
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npx playwright install --with-deps && npx playwright test
  report:
    needs: [unit, e2e]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    steps:
      - run: echo "report step"
```

### 4.4 الأحداث
تعلن سير العمل المجدولة باستخدام `on: schedule` مع تعبير `cron:`؛ وتعمل بتوقيت UTC افتراضيا، وأقصر فترة هي مرة كل 5 دقائق [KB#948]. يجب ضبط `workflow_dispatch` تحت `on:` للسماح بالتشغيل اليدوي [KB#949]:

```yaml
on:
  schedule:
    - cron: '0 3 * * 1-5'     # 03:00 UTC on weekdays
  workflow_dispatch:
```

### 4.5 المصفوفة (matrix)
يعرف `strategy.matrix` تنويعات للمهمة، ويتحكم كل من `strategy.fail-fast` و`continue-on-error` في طريقة التعامل مع فشل المهام [KB#952]، ويلغي `fail-fast: true` كل المهام الجارية في المصفوفة إذا فشلت أي مهمة [KB#966]. اضبط `fail-fast: false` إذا أردت الإبلاغ عن كل التركيبات:

```yaml
jobs:
  test:
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        node: [22, 24]
    runs-on: ${{ matrix.os }}
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ matrix.node }}
      - run: npm ci && npm test
```

### 4.6 الذاكرة المؤقتة (cache)
الذاكرة المؤقتة في setup-node مفعلة افتراضيا مع اكتشاف مدير الحزم، عندما لا يتم تمرير مدخل `cache` [KB#953]. للمجلدات الأخرى استخدم `actions/cache` (إصدار README هو v6 [KB#954]):

```yaml
- uses: actions/cache@v6
  with:
    path: ~/.cache/ms-playwright
    key: ${{ runner.os }}-playwright-${{ hashFiles('package-lock.json') }}
```

(المسار ومفتاح `hashFiles` مثال توضيحي فقط؛ ويستخدم مثال README الخاصيتين `path` و`key` [KB#954].)

### 4.7 النواتج (artifacts)
يخزن `actions/upload-artifact` الملفات من تشغيل [KB#955]؛ وتقيد `retention-days` بإعداد المستودع أو المنظمة أو المؤسسة [KB#956]. مساحة تخزين النواتج تحتسب أيضا ضمن خطتك (الحدود غير مؤكد هنا؛ راجع صفحة الفوترة).

### 4.8 الأسرار (secrets)
يشار إليها بالسياق `secrets`، مثلا `${{ secrets.SuperSecret }}` [KB#958]. لا تمرر الأسرار إلى منفذ التشغيل في سير العمل المشغل من مستودع متفرع (fork)، باستثناء `GITHUB_TOKEN` [KB#959]: لا تستطيع طلبات السحب من المتفرعات استخدام أسرارك، لذلك صمم مسارا لها (مثلا شغل اختبارات الوحدة فقط).

### 4.9 حاويات الخدمة
تعلن حاويات الخدمة تحت `jobs.<job_id>.services`؛ ويجب أن يستخدم سير العمل الذي يستعملها منفذ تشغيل Linux [KB#946]:

```yaml
services:
  redis:
    image: redis
    ports:
      - 6379:6379
```

(صورة Redis هي خدمة المثال في الوثائق؛ كيفها مع قاعدة البيانات التي يستخدمها تطبيقك.)

### 4.10 التزامن وملخص المهمة
يلغي `concurrency` مع `cancel-in-progress: true` المهام أو سير العمل الجارية في المجموعة نفسها [KB#947]. تعرض صفحة ملخص المهمة نص Markdown من `$GITHUB_STEP_SUMMARY` [KB#957]، وهي مكان مناسب لعبارة مثل "N passed, M failed, link to report". يكون سياق `job.status` إما success أو failure أو cancelled [KB#965].

## 5. أفضل الممارسات

1. **فروع صغيرة وطلبات سحب صغيرة،** تسمى بمفتاح التذكرة.
2. **لا تودع الأسرار إطلاقا،** استخدم السياق `secrets`، أي `${{ secrets.NAME }}` [KB#958]، وأضف إلى `.gitignore` بيانات الاعتماد وحالة المصادقة [KB#940].
3. **شغل الاختبارات مع كل طلب سحب،** واشترط الفحص قبل الدمج [KB#962].
4. **ارفع التقرير دائما** باستخدام `if: ${{ !cancelled() }}` [KB#945].
5. **ألغ التشغيلات القديمة** باستخدام `concurrency` [KB#947].
6. **خزن الاعتماديات في الذاكرة المؤقتة** [KB#953][KB#954]، لكن لا تخزن نتائج الاختبار مؤقتا أبدا.
7. **ثبت الإجراءات على إصدار رئيسي،** واقرأ ملف README لكل إجراء عند الترقية [KB#955][KB#963].
8. **استخدم المصفوفة لما يهم فقط،** مع `fail-fast: false` للتشخيص [KB#952].
9. **أبق منفذات Windows لاختبارات Windows الخاصة،** واستخدم Linux للعدد الأكبر (مضاعفات الفوترة غير مؤكد هنا؛ راجع صفحة الفوترة).
10. **جدول تشغيلا كاملا ليليا** [KB#948]، وأبق تشغيلات طلبات السحب سريعة.

## 6. التكامل

**Playwright، Cypress، Selenium، k6، ZAP، axe.** لكل أداة صفحة فيها مهمة CI جاهزة؛ وكلها تستخدم الهيكل نفسه في الخطوة 5: سحب الشيفرة (checkout)، والإعداد، والتشغيل، ورفع التقرير.

**Jira.** ضع مفتاح التذكرة في أسماء الفروع ورسائل الإيداع (`SHOP-7: ...`): يربط Jira الإيداعات وطلبات السحب بعنصر العمل (work item) (لوحة التطوير في Jira؛ يعتمد الإعداد على موقع Jira لديك، وهذا غير مؤكد هنا). انشر نتائج JUnit إلى Xray من خطوة CI (صفحة Jira).

**Azure DevOps.** إذا كانت الشيفرة على GitHub لكن التتبع في Azure Boards، فإن تسمية الفروع والإيداعات نفسها تصلح؛ وتعرض صفحة Azure DevOps مكافئات خط الإنتاج الآلي.

**إعداد التقارير.** ملخص المهمة [KB#957]، والتقرير المرفوع [KB#955]، والفحص على طلب السحب [KB#962].

## 7. المآزق الشائعة وكيف تتجنبها

| مأزق شائع | سبب الحدوث | كيف تتجنبه | علامة الإنذار المبكر |
|---|---|---|---|
| التقارير مفقودة عند فشل الاختبارات | خطوة الرفع تتخطى بعد الفشل | `if: ${{ !cancelled() }}` [KB#945] | الناتج غائب في التشغيلات الحمراء |
| الأسرار فارغة في طلبات السحب من المتفرعات | لا تمرر الأسرار للمتفرعات [KB#959] | مهمة منفصلة بلا أسرار للمتفرعات | أخطاء المصادقة في طلبات السحب الخارجية فقط |
| دقائق مهدرة | دفعات كثيرة يبدأ كل منها تشغيلا | `concurrency` مع `cancel-in-progress` [KB#947] | طابور طويل من التشغيلات القديمة |
| نفاد الدقائق المضمنة | الاستخدام المجاني موثق للمستودعات العامة فقط [KB#961]؛ وحصص المستودعات الخاصة تختلف بحسب الخطة (غير مؤكد هنا) | مجموعة ليلية ثقيلة، ومجموعة سريعة لطلبات السحب، وتفضيل Linux | تحذير الفوترة |
| الدمج مع فحص أحمر | لا توجد حماية للفرع | فحوصات الحالة المطلوبة [KB#962] | `main` معطل |
| تشغيل مجدول في ساعة غير متوقعة | Cron بتوقيت UTC [KB#948] | حول من التوقيت المحلي | تشغيلات في ساعات غريبة |
| حاوية الخدمة تفشل على Windows | Linux فقط [KB#946] | استخدم منفذ تشغيل Linux | "Services are not supported" |
| تتخطى مهمة `needs` بعد الفشل | السلوك الافتراضي [KB#943][KB#944] | `if: always()` في مهمة التقرير | لا يوجد تقرير عند فشل الاختبارات |
| إعادة أساس فرع مشترك | إعادة كتابة التاريخ [KB#935] | ادمج الفروع المشتركة؛ وأعد الأساس لفروعك أنت | يبلغ الزملاء عن "diverged" |
| إيداع `.env` أو حالة المصادقة | لا يوجد `.gitignore` [KB#940] | استبعده قبل أول إيداع | تنبيه ماسح الأسرار |
| تغير الإصدار الرئيسي للإجراء دون علمك | وسوم متحركة أو قديمة | ثبت وراجع [KB#955] | أخطاء مفاجئة في سير العمل |

## 8. ملاحظات المرشد

**تعلم أولا:** حلقة العمل اليومية: `status`، و`switch -c`، و`add`، و`commit`، و`push`، و`pull` [KB#936][KB#927][KB#929][KB#930][KB#931][KB#932]، وكيف تقرأ سجل Actions الفاشل من الأسفل إلى الأعلى.

**تدرب هذا الأسبوع:** اليوم 1 استنساخ (clone)، وفرع، وإيداع، ودفع. اليوم 2 افتح طلب سحب. اليوم 3 أضف سير عمل الخطوة 5 واقرأ التشغيل. اليوم 4 اكسر اختبارا عمدا وانظر إلى الفحص الأحمر والناتج. اليوم 5 أضف حماية الفرع مع فحص مطلوب [KB#962] وجرب المصفوفة [KB#952].

**خطأ يقع فيه المبتدئون:** الإيداع مباشرة في `main`، أو الدفع بالقوة (force-push) لإصلاح التاريخ. اعمل على فروع، واسأل قبل أي إعادة كتابة للتاريخ.

**كيف تظهر المهارة في العمل:** اجعل خط الإنتاج الآلي تعريف الإنجاز لدى الفريق: قالب لطلب السحب يربط التذكرة، والفحص الذي يشغل الاختبارات، وملخص المهمة [KB#957] الذي يخبر المراجع بما تم اختباره.

## 9. دراسة حالة توضيحية

*سيناريو توضيحي، وليس شركة حقيقية.*

**السياق.** يحتفظ فريق من سبعة أشخاص بمجموعة Playwright الخاصة به في مستودع التطبيق، وتجرى الاختبارات يدويا قبل الإصدار.

**المشكلة.** تكتشف الاختبارات المعطلة بعد أيام من التغيير، وتنتظر الإصدارات أن يشغل QA المجموعة.

**ما الذي تم تطبيقه.** شغل سير عمل `test-ci` مع كل طلب سحب [KB#941]؛ ثم مهمتا `unit` و`e2e` باستخدام `needs` [KB#943]؛ ورفعت التقارير حتى عند الفشل [KB#945][KB#955]؛ وشغل جدول ليلي المصفوفة الكاملة على Linux وWindows [KB#948][KB#952]؛ وألغى `concurrency` التشغيلات التي حل محلها غيرها [KB#947]؛ وألزم `main` بالفحص [KB#962]؛ وجاءت الأسرار من أسرار المستودع [KB#958].

**النتيجة القابلة للقياس (أرقام السيناريو).** انخفض الزمن من التغيير المعطل إلى الفحص الأحمر من أيام إلى دقائق؛ وبقيت الدقائق الشهرية ضمن حصة الخطة (رقم من السيناريو) بعد التخزين المؤقت وإلغاء التشغيلات القديمة.

**الدرس.** خط الإنتاج الآلي هو مشغل الاختبارات المشترك؛ وحماية الفرع تحوله من معلومة إلى بوابة.

## 10. طبق بنفسك

ثلاث مهام. اعمل في المجلد `samples/github-actions/tasks` من هذا المشروع، مع وجود أداة فحص سير العمل `actionlint` (أداة فحص ساكن لملفات سير العمل) في مسار PATH؛ والسكربت `check_task.py` هو فحص البنية. لكل مهمة اختبار إنجاز واحد: نفذ الأمر، ويجب أن يطبع ما هو متوقع. لا تعطى خطوات. تثبت الفحوص أن الملف سليم التكوين وموصول كما طلب؛ ولا تعمل على GitHub.

### المهمة 1: سير عمل يشغل اختباراتك

اكتب `task1.yml`: يبدأ عند الدفع إلى `main`، ومع كل طلب سحب، وعند التشغيل اليدوي، وفيه مهمة واحدة على منفذ تشغيل Ubuntu تسحب الشيفرة، وتعد Node (أي إصدار LTS)، وتشغل `npm ci` ثم `npm test`.

تكتمل المهمة عندما:

```bash
actionlint task1.yml && python check_task.py 1 task1.yml
```

المتوقع: لا تطبع actionlint شيئا، ثم يطبع السكربت `ok`؛ ورمز الخروج 0.

### المهمة 2: رتب المهام واحتفظ بالتقرير

اكتب `task2.yml` لطلبات السحب بثلاث مهام: `unit`؛ و`e2e` التي تعمل فقط بعد نجاح `unit` وترفع المجلد `playwright-report/` حتى عند فشل الاختبارات؛ و`summary` التي تعمل بعد المهمتين وكذلك عند فشل إحداهما، وتكتب نتائجهما في ملخص المهمة.

تكتمل المهمة عندما:

```bash
actionlint task2.yml && python check_task.py 2 task2.yml
```

المتوقع: لا تطبع actionlint شيئا، ثم يطبع السكربت `ok`؛ ورمز الخروج 0.

### المهمة 3: اكسر سير عمل واقرأ الخطأ

اكتب `task3.yml` بمهمتين، `unit` و`e2e`، حيث تحتاج `e2e` إلى اسم مهمة غير موجود (خطأ إملائي في `needs`). يجب أن ترفضه أداة الفحص، وأن تسمي رسالتها المهمة المفقودة.

تكتمل المهمة عندما:

```bash
actionlint task3.yml
```

المتوقع: يحتوي المخرج على `job "e2e" needs job "uint" which does not exist in this workflow` وعلى `[job-needs]` (استخدم الخطأ الإملائي `uint`)، ورمز الخروج 1.

## 11. اختبر نفسك

ثلاثة أسئلة في `practice/github-actions.md` تختبر المهام، سؤال لكل مهمة:

```text
Q-github-actions-01  TASK-1
Q-github-actions-02  TASK-2
Q-github-actions-03  TASK-3
```

تغطي الأسئلة الأخرى في بنك الأسئلة نفسه الدليل خطوة بخطوة والميزات والتكامل. أجب عنها دون الرجوع إلى المراجع؛ والمفتاح مع الأسباب في `practice/github-actions.key.md`.

## 12. المصادر

1. Azure DevOps docs: pool YAML — https://learn.microsoft.com/en-us/azure/devops/pipelines/yaml-schema/pool — تاريخ الاسترجاع 2026-10-15 — [KB#430]
2. git-scm install page (latest version) — https://git-scm.com/install/ — تاريخ الاسترجاع 2026-10-15 — [KB#926]
3. git-scm docs: git-switch — https://git-scm.com/docs/git-switch — تاريخ الاسترجاع 2026-10-15 — [KB#927]
4. git-scm docs: git-clone — https://git-scm.com/docs/git-clone — تاريخ الاسترجاع 2026-10-15 — [KB#928]
5. git-scm docs: git-add — https://git-scm.com/docs/git-add — تاريخ الاسترجاع 2026-10-15 — [KB#929]
6. git-scm docs: git-commit — https://git-scm.com/docs/git-commit — تاريخ الاسترجاع 2026-10-15 — [KB#930]
7. git-scm docs: git-push — https://git-scm.com/docs/git-push — تاريخ الاسترجاع 2026-10-15 — [KB#931]
8. git-scm docs: git-pull — https://git-scm.com/docs/git-pull — تاريخ الاسترجاع 2026-10-15 — [KB#932]
9. git-scm docs: git-fetch — https://git-scm.com/docs/git-fetch — تاريخ الاسترجاع 2026-10-15 — [KB#933]
10. git-scm docs: git-merge — https://git-scm.com/docs/git-merge — تاريخ الاسترجاع 2026-10-15 — [KB#934]
11. git-scm docs: git-rebase — https://git-scm.com/docs/git-rebase — تاريخ الاسترجاع 2026-10-15 — [KB#935]
12. git-scm docs: git-status — https://git-scm.com/docs/git-status — تاريخ الاسترجاع 2026-10-15 — [KB#936]
13. git-scm docs: git-log — https://git-scm.com/docs/git-log — تاريخ الاسترجاع 2026-10-15 — [KB#937]
14. git-scm docs: git-stash — https://git-scm.com/docs/git-stash — تاريخ الاسترجاع 2026-10-15 — [KB#938]
15. git-scm docs: git-tag — https://git-scm.com/docs/git-tag — تاريخ الاسترجاع 2026-10-15 — [KB#939]
16. git-scm docs: gitignore — https://git-scm.com/docs/gitignore — تاريخ الاسترجاع 2026-10-15 — [KB#940]
17. github docs: workflow syntax — https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions — تاريخ الاسترجاع 2026-10-15 — [KB#941][KB#942][KB#943][KB#944][KB#945][KB#946][KB#947][KB#951]
18. github docs: events that trigger workflows — https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows — تاريخ الاسترجاع 2026-10-15 — [KB#948][KB#949]
19. github docs: about GitHub-hosted runners — https://docs.github.com/en/actions/using-github-hosted-runners/using-github-hosted-runners/about-github-hosted-runners — تاريخ الاسترجاع 2026-10-15 — [KB#950]
20. github docs: running variations of jobs (matrix) — https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/running-variations-of-jobs-in-a-workflow — تاريخ الاسترجاع 2026-10-15 — [KB#952]
21. actions/setup-node README — https://github.com/actions/setup-node — تاريخ الاسترجاع 2026-10-15 — [KB#953][KB#964]
22. actions/cache README — https://github.com/actions/cache — تاريخ الاسترجاع 2026-10-15 — [KB#954]
23. actions/upload-artifact README — https://github.com/actions/upload-artifact — تاريخ الاسترجاع 2026-10-15 — [KB#955]
24. github docs: storing and sharing data (artifacts) — https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/storing-and-sharing-data-from-a-workflow — تاريخ الاسترجاع 2026-10-15 — [KB#956]
25. github docs: workflow commands (job summary) — https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/workflow-commands-for-github-actions — تاريخ الاسترجاع 2026-10-15 — [KB#957]
26. github docs: using secrets in GitHub Actions — https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions — تاريخ الاسترجاع 2026-10-15 — [KB#958][KB#959]
27. github docs: billing for GitHub Actions — https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions — تاريخ الاسترجاع 2026-10-15 — [KB#961]
28. github docs: about protected branches — https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches — تاريخ الاسترجاع 2026-10-15 — [KB#962]
29. actions/checkout README — https://github.com/actions/checkout — تاريخ الاسترجاع 2026-10-15 — [KB#963]
30. github docs: accessing contextual information (contexts) — https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/accessing-contextual-information-about-workflow-runs — تاريخ الاسترجاع 2026-10-15 — [KB#965][KB#966]

غير مؤكد: الدقائق ومساحة تخزين النواتج المضمنة في كل خطة (تعذر ربط جدول الفوترة بصف خطة واحدة)؛ مضاعفات دقائق منفذات Windows وmacOS؛ ربط اسم المهمة بفحص الحالة المطلوب؛ نص حرفي في الوثائق للشرط `if: ${{ !cancelled() }}` (مركب من الدالة الموثقة)؛ إعداد لوحة التطوير في Jira. نقطة تحقق البحث: `research/github-actions.md`.
