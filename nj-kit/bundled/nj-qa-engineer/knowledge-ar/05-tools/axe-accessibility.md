<!-- en-sha: d83ac1804433b2ecc2fb9db4af5e9c8f2d152861 -->
# axe-core وLighthouse — الاختبار الآلي لإمكانية الوصول

> **الحالة:** حالي — axe-core 4.14.0 (MPL-2.0) [KB#837][KB#839]؛ وLighthouse 13.5.0 (Apache-2.0) [KB#868]؛ والمعيار WCAG 2.2 توصية من W3C مؤرخة في 12 ديسمبر 2024 [KB#873].
> **المستوى:** أداة (اختبار إمكانية الوصول) · **آخر مراجعة:** 2026-10-16 مقابل ملفي README الخاصين بالأداتين axe-core وLighthouse وسجل npm registry وموقع W3C وتوثيق Playwright؛ وقد شغلت شيفرة هذه الصفحة في ذلك التاريخ (`samples/RESULTS.md`)

## 1. ما هي ومتى تستخدمها

**اختبار إمكانية الوصول (accessibility testing)** يتحقق من أن الأشخاص ذوي الإعاقة يستطيعون استخدام المنتج: مستخدمو قارئ الشاشة (screen reader)، ومستخدمو لوحة المفاتيح فقط، وضعاف البصر، وغيرهم. والمقياس هو **WCAG** (إرشادات إمكانية الوصول إلى محتوى الويب، Web Content Accessibility Guidelines). ويقوم WCAG على أربعة مبادئ: قابل للإدراك وقابل للتشغيل وقابل للفهم ومتين (POUR) [KB#874].

أداتان تغطيان الجزء الآلي:

- **axe-core** محرك قواعد لإمكانية الوصول (من Deque) تشغله على صفحة معروضة. وهو المحرك داخل أدوات كثيرة أخرى. ويذكر ملف README الخاص به أن 57% في المتوسط من مشكلات WCAG يمكن اكتشافها آليا [KB#843].
- **Lighthouse** أداة التدقيق من Google؛ وتمنح فئة إمكانية الوصول فيها درجة للصفحة، بناء على تقييمات الأثر على المستخدم في axe [KB#871].

**استخدمهما عندما** تريد فحصا أول رخيصا وقابلا للتكرار على كل صفحة أو بناء: نص بديل مفقود، وتباين ألوان منخفض، وحقول نموذج بلا تسميات، وسمات ARIA خاطئة. **ولا تستخدمهما لاعتماد موقع.** فنسبة 57% تقريبا [KB#843] تعني أن نحو 43% من المشكلات تحتاج إلى إنسان [calc: 100-57]؛ كما يسرد Lighthouse فحوصا يدوية لا تغطيها التدقيقات الآلية، مثل "Interactive controls are keyboard-focusable" و"The page has a logical tab order" [KB#872].

| الحاجة | axe-core | إمكانية الوصول في Lighthouse |
|---|---|---|
| التشغيل داخل اختبارك (Playwright وCypress) | نعم، عبر `@axe-core/playwright` / `cypress-axe` [KB#857][KB#863] | لا، تشغيل منفصل |
| مخالفات مفصلة بالعنصر والقاعدة | نعم [KB#847] | نعم، لكن في تقرير موجه إلى الدرجة |
| رقم واحد للمتابعة | لا | نعم، درجة [KB#871] |
| تدقيق على مستوى الصفحة يشمل الأداء وSEO | لا | نعم [KB#870] |

## 2. الإعداد

**الإصدارات التي روجعت:** axe-core 4.14.0 [KB#837]؛ والحزمة `@axe-core/playwright` 4.14.0 بترخيص MPL-2.0 [KB#857]؛ والحزمة `cypress-axe` 1.7.0 بترخيص MIT [KB#863]؛ وLighthouse 13.5.0 بترخيص Apache-2.0 [KB#868].

**axe-core وحده:**

```bash
npm install axe-core --save-dev
```
هذا هو أمر التثبيت في README [KB#841].

**مع Playwright:**

```bash
npm install --save-dev @axe-core/playwright
```
اسم الحزمة وإصدارها من سجل npm registry [KB#857]؛ أما سطر التثبيت نفسه فليس في صفحة إمكانية الوصول في Playwright (غير مؤكد هناك). وتعرض الصفحة السطر `import AxeBuilder from '@axe-core/playwright'`.

**مع Cypress** (الإصدار Cypress v10 فما فوق) [KB#865]:

```bash
npm install --save-dev axe-core cypress cypress-axe
```
ثم أضف `import 'cypress-axe'` إلى `cypress/support/e2e.js`؛ وفي الاختبار استدع `cy.visit(...)` ثم `cy.injectAxe()` ثم `cy.checkA11y()`. ويجب استدعاء `cy.injectAxe()` بعد `cy.visit()` [KB#867].

**واجهة سطر الأوامر في Lighthouse:**

```bash
npm install -g lighthouse
lighthouse https://the-internet.herokuapp.com/login --only-categories=accessibility
```
أمر التثبيت [KB#869]؛ ويقبل الخيار `--only-categories` القيم accessibility وbest-practices وperformance وseo [KB#870]. وللحصول على مخرجات HTML استخدم صيغة README وهي `--output html --output-path ./report.html` (يعرض README صيغة المسافة لا الصيغة `--output=html`).

**Windows وCI:** كل ما سبق عبر npm، فيصلح PowerShell أو Git Bash؛ ويحتاج Lighthouse إلى تثبيت Chrome على الجهاز.

## 3. دليل خطوة بخطوة

**الهدف:** إضافة فحص لإمكانية الوصول إلى مجموعة اختبارات Playwright، وفهم النتيجة، وإصلاح مخالفة واحدة. والهدف هو العرض العام لتسجيل الدخول `https://the-internet.herokuapp.com/login`؛ وقد شغل كل ما يلي عليه في 2026-10-16.

**الخطوة 1. أضف الاعتمادية** (القسم 2).

**الخطوة 2. اكتب الاختبار.** يحصر نمط توثيق Playwright الفحص في قواعد WCAG من المستويين A وAA عبر `withTags` [KB#859]:

```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('login page has no automatically detectable WCAG A or AA violations', async ({ page }) => {
  await page.goto('https://the-internet.herokuapp.com/login');

  const accessibilityScanResults = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
    .analyze();

  expect(accessibilityScanResults.violations).toEqual([]);
});
```

**الخطوة 3. شغله:** `npx playwright test`. في هذه الصفحة ينجح الاختبار، لكن `incomplete` ليست فارغة (الخطوة 5). وفي منتج حقيقي يفشل التشغيل الأول عادة؛ وهذا هو المقصود.

**الخطوة 4. اقرأ مخالفة.** يضم كائن نتيجة axe أربعة مكونات: `passes` و`violations` و`incomplete` و`inapplicable` [KB#847]. وفي المخالفة يحمل كل إدخال معرف القاعدة `id` والأثر `impact` ووصفا ورابط مساعدة والعقد الفاشلة `nodes` (المحدد وHTML). والأثر واحد من minor أو moderate أو serious أو critical (ويكون null عند نجاح الفحص) [KB#851]. مثال على ما سترى (الشكل فقط؛ والقيم تتغير):

```json
{
  "id": "color-contrast",
  "impact": "serious",
  "help": "Elements must meet minimum color contrast ratio thresholds",
  "nodes": [{ "target": ["#submit"], "html": "<button id=\"submit\">Sign in</button>" }]
}
```

**الخطوة 5. تعامل مع `incomplete`.** يعيد axe العناصر التي لا يستطيع الجزم بشأنها على أنها غير مكتملة وتحتاج إلى مراجعة يدوية [KB#845]؛ ويصفها توثيق واجهة البرمجة بأنها نتائج "needs review" أجهضت وتتطلب مزيدا من الاختبار [KB#849]. في صفحة تسجيل الدخول أعلاه تكون `color-contrast` غير مكتملة. سجلها، ثم افحص كلا منها يدويا. ولا تعدها ناجحة.

**الخطوة 6. افحص في الحالة الصحيحة.** يفحص `analyze()` الصفحة في حالتها الراهنة، فيجب أن تكتمل تفاعلات الواجهة (استخدم `waitFor` أو تحققا) قبل استدعائه [KB#861]. ولفحص نافذة حوار مفتوحة، افتحها وانتظرها ثم حلل. هذا الاختبار كله يبني صفحته بنفسه، فيعمل في أي مكان:

```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('the open dialog has no violations', async ({ page }) => {
  await page.setContent(`<!doctype html><html lang="en"><head><title>Dialog</title></head><body><main>
    <button onclick="document.getElementById('d').showModal()">Add address</button>
    <dialog id="d" aria-label="New address"><p>Street</p></dialog></main></body></html>`);
  await page.getByRole('button', { name: 'Add address' }).click();
  await expect(page.getByRole('dialog')).toBeVisible();
  const results = await new AxeBuilder({ page }).include('dialog').analyze();
  expect(results.violations).toEqual([]);
});
```

(الدالة `include()` تحصر الفحص في محدد؛ راجع توثيق `@axe-core/playwright` لمعرفة الخيارات في إصدارك.)

**الخطوة 7. أصلح وأعد التشغيل.** في مخالفة تباين مثل التي في JSON أعلاه، عدل زوج الألوان ليحقق النسبة المطلوبة، وأعد التشغيل، وشاهد القاعدة تنتقل من `violations` إلى `passes`. (في العرض TodoMVC مخالفة حقيقية: تقرؤها المهمة 3 أدناه.)

**الخطوة 8. شغل Lighthouse للحصول على درجة على مستوى الصفحة:**

```bash
lighthouse https://the-internet.herokuapp.com/login --only-categories=accessibility --output html --output-path ./login-a11y.html
```

## 4. الميزات الأساسية مع أمثلة

### 4.1 كائن نتيجة axe
`passes` و`violations` و`incomplete` و`inapplicable` [KB#847]. وتسرد `inapplicable` القواعد التي لم تعمل لعدم وجود محتوى مطابق [KB#849]. فالصفحة التي لا فيديو فيها لها قاعدة تسميات فيديو غير قابلة للتطبيق، وهي ليست نجاحا ولا فشلا.

### 4.2 وسوم القواعد ومستويات WCAG
الوسم مثل `wcag111` يشير إلى معيار النجاح 1.1.1 في WCAG [KB#855]. ويضم جدول الوسوم `wcag2a` و`wcag2aa` و`wcag21aa` و`wcag22aa` و`best-practice` [KB#853]. اختر الوسوم بما يناسب هدفك:

| الهدف | الوسوم (كما في نمط توثيق Playwright [KB#859]) |
|---|---|
| WCAG 2.0/2.1 المستويان A وAA | `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa` |
| إضافة قواعد WCAG 2.2 AA | أضف `wcag22aa` [KB#853][KB#873] |
| نصائح إضافية | `best-practice` [KB#853] |

### 4.3 مستويات الأثر
minor وmoderate وserious وcritical [KB#851]. استخدمها لترتيب الأولويات: أفشل البناء عند `critical` و`serious`، وأبلغ عن الباقي.

```ts
const blocking = accessibilityScanResults.violations.filter(
  v => v.impact === 'critical' || v.impact === 'serious'
);
expect(blocking).toEqual([]);
```

### 4.4 Cypress
يوفر `cypress-axe` الأمرين `cy.injectAxe()` (بعد `cy.visit()`) و`cy.checkA11y()` [KB#867]:

```ts
it('login page has no WCAG A/AA violations', () => {
  cy.visit('https://the-internet.herokuapp.com/login');
  cy.injectAxe();
  cy.checkA11y(null, {
    runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] },
  });
});
```

من دون المعامل الثاني يشغل `cy.checkA11y()` كل القواعد، بما فيها قواعد الممارسات الفضلى؛ وقد أبلغ هذا التشغيل في صفحة تسجيل الدخول هذه عن 4 مخالفات (لوحظ في 2026-10-16)، بينما لا تبلغ وسوم A وAA أعلاه عن أي مخالفة. اختر الوسوم عن قصد، كما في 4.2.

### 4.5 احتساب درجة Lighthouse
درجة إمكانية الوصول متوسط مرجح لتدقيقات ناجح أو فاشل؛ ولا تحصل الصفحة على نقاط جزئية لأي تدقيق، وتستند الأوزان إلى تقييمات الأثر على المستخدم في axe [KB#871]. والدرجة الكاملة تعني أن كل تدقيق آلي محتسب قد نجح؛ ولا تعني أن الصفحة متاحة للجميع، لأن الفحوص اليدوية غير مغطاة [KB#872]. ولم تستخرج الأوزان الرقمية من صفحة الاحتساب (غير مؤكد).

### 4.6 معايير WCAG 2.2 التي ستقابلها
أضاف WCAG 2.2 معايير جديدة. المستوى A: المعيار 3.2.6 Consistent Help والمعيار 3.3.7 Redundant Entry [KB#877]. المستوى AA: المعيار 2.5.8 Target Size (Minimum) [KB#875]، والمعيار 2.4.11 Focus Not Obscured (Minimum)، والمعيار 2.5.7 Dragging Movements [KB#876]، والمعيار 3.3.8 Accessible Authentication (Minimum) [KB#877]. المستوى AAA: المعيار 2.4.12 Focus Not Obscured (Enhanced)، والمعيار 2.4.13 Focus Appearance، والمعيار 3.3.9 Accessible Authentication (Enhanced) [KB#876]. أما أي هذه المعايير يؤتمته axe فلا تغطيه قاعدة المعرفة هذه: افترض أن السحب والمساعدة المتسقة والإدخال المتكرر والمصادقة تحتاج إلى اختبار يدوي.

### 4.7 ما يجب اختباره يدويا
لا تستطيع الأتمتة الحكم على كون النص البديل ذا معنى، ولا على كون ترتيب القراءة منطقيا، ولا على قدرة مستخدم لوحة المفاتيح على إتمام الدفع. وتقول قائمة الفحوص اليدوية في Lighthouse إن عناصر التحكم التفاعلية يجب أن تكون قابلة لتلقي التركيز بلوحة المفاتيح، وإن للصفحة ترتيب تبويب منطقيا [KB#872]. مراجعة يدوية من خمس دقائق: (1) تنقل في الصفحة بمفتاح Tab دون فأرة وراقب التركيز؛ (2) كبر الصفحة إلى 200%؛ (3) شغل قارئ شاشة (NVDA على Windows) واستمع إلى بنية العناوين؛ (4) تأكد من أن النص البديل لكل صورة ذو معنى.

## 5. أفضل الممارسات

1. **أتمت الجزء الرخيص، واختبر الباقي يدويا** [KB#843][KB#872].
2. **افحص الصفحة في الحالة الصحيحة** (نوافذ الحوار مفتوحة، والأخطاء ظاهرة) [KB#861].
3. **اختر الوسوم بما يناسب الهدف القانوني أو التعاقدي** ودونه (مثلا قواعد WCAG 2.2 AA [KB#873]) [KB#853][KB#859].
4. **أفشل البناء عند critical وserious،** وتابع الباقي في قائمة [KB#851].
5. **أبق `incomplete` ظاهرة** وراجعها [KB#845].
6. **افحص القوالب الرئيسية لا الصفحة الرئيسية فقط:** تسجيل الدخول والبحث والمنتج والدفع وصفحات الأخطاء.
7. **أصلح السبب مرة واحدة** في نظام التصميم (لون زر) ثم افحص من جديد.
8. **تابع درجة Lighthouse اتجاها،** لا شهادة [KB#871].
9. **ثبت إصدارات** axe-core وLighthouse؛ فمجموعات القواعد تتغير بين الإصدارات [KB#837][KB#868].

## 6. التكامل

**Playwright / Cypress في CI.** اختبارات إمكانية الوصول اختبارات عادية: تعمل حيث تعمل المجموعة وتفشل خط الإنتاج الآلي (pipeline) حين لا تكون `violations` فارغة [KB#859][KB#867]. أرفق JSON المخالفات عبر `testInfo.attach` (في Playwright) ليعرض التقرير القاعدة والعنصر.

**Lighthouse في CI (GitHub Actions).**

```yaml
name: a11y
on: [pull_request]
jobs:
  lighthouse:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: lts/*
      - run: npm install -g lighthouse
      - run: lighthouse https://the-internet.herokuapp.com/login --only-categories=accessibility --output json --output-path ./lh.json --chrome-flags="--headless" 
      - uses: actions/upload-artifact@v7
        if: ${{ !cancelled() }}
        with:
          name: lighthouse
          path: lh.json
```

أمر التثبيت وخيار الفئة: [KB#869][KB#870]. أما الخيار `--chrome-flags` والمخرجات `json` فميزتان في واجهة سطر أوامر Lighthouse لم تؤكدا كل على حدة في قاعدة المعرفة هذه؛ راجع `lighthouse --help`. وإصدارات الإجراءات الرئيسية تتبع ملفات README الخاصة بها (صفحة GitHub Actions [KB#955]).

**Jira.** سم كل خلل (bug) باسم القاعدة والصفحة (`color-contrast on /login`)، وحدد الأولوية من أثر axe [KB#851]، وأرفق التقرير.

**إعداد التقارير.** JSON مخالفات axe للمطورين؛ وHTML من Lighthouse لأصحاب المصلحة [KB#871].

## 7. المآزق الشائعة وكيف تتجنبها

| المأزق | لماذا يحدث | كيف تتجنبه | علامة الإنذار المبكر |
|---|---|---|---|
| عد "لا مخالفات" بمعنى "متاح للجميع" | التغطية الآلية جزئية [KB#843] | أضف المراجعة اليدوية (4.7) | مستخدم قارئ شاشة لا يستطيع إتمام الدفع |
| الفحص قبل أن تجهز الصفحة | يفحص `analyze()` الحالة الراهنة [KB#861] | انتظر الحالة ثم حلل | نتائج غير مستقرة أو فارغة |
| تجاهل `incomplete` | تبدو ضجيجا | راجع كلا منها [KB#845][KB#849] | مشكلات تباين يكتشفها المستخدمون متأخرين |
| `cy.injectAxe()` قبل `cy.visit()` | خطأ في الترتيب | أدخله بعد الزيارة [KB#867] | خطأ بأن axe غير معرف |
| اختبار الصفحة الرئيسية فقط | الراحة | افحص القوالب الرئيسية والحالات | عيوب في الدفع والنماذج |
| مطاردة درجة كاملة | التركيز على المقياس [KB#871] | أصلح بحسب الأثر على المستخدم [KB#851] | إصلاحات شكلية بينما تبقى فخاخ لوحة المفاتيح |
| مجموعة وسوم خاطئة | النسخ واللصق | اختر إصدار WCAG ومستواه عن قصد [KB#853] | تدقيق يجد إخفاقات لم يختبرها الفحص |
| انجراف الإصدارات | تظهر قواعد جديدة | ثبت الإصدارات [KB#837] | ارتفاع مفاجئ في المخالفات بعد ترقية |
| عد معايير WCAG 2.2 آلية | افتراض التغطية | اختبر السحب والمساعدة والمصادقة يدويا [KB#876][KB#877] | إخفاقات في التدقيق عند هذه المعايير |

## 8. ملاحظات المرشد

**تعلم أولا:** POUR [KB#874]، وكيف تتنقل في الصفحة بمفتاح Tab، وماذا يعلن قارئ الشاشة لزر بلا تسمية. ثم اقرأ مخالفة axe واحدة من أولها إلى آخرها.

**تمرن هذا الأسبوع:** اليوم 1 شغل تدقيق إمكانية الوصول في Lighthouse على ثلاث صفحات [KB#869][KB#870]. اليوم 2 أضف اختبار `AxeBuilder` إلى ملف مواصفات Playwright واحد [KB#859]. اليوم 3 أصلح مخالفة واحدة مع مطور. اليوم 4 أجر مرور لوحة مفاتيح فقط على تسجيل الدخول والدفع عندك. اليوم 5 اكتب قائمة التحقق اليدوية لفريقك [KB#872].

**خطأ يقع فيه المبتدئون:** الإبلاغ بأن "الموقع متوافق مع WCAG AA" لأن اختبار axe أخضر. أبلغ بما اختبر وما لم يختبر.

**كيف تظهر المهارة في العمل:** أرفق نتيجة axe وتسجيلا قصيرا لقارئ الشاشة بالخلل؛ واقترح مجموعة الوسوم التي سيعتمدها الفريق بوابة؛ واطلب أسماء متاحة لعناصر التحكم في مراجعة التصميم، قبل الشيفرة.

## 9. دراسة حالة توضيحية

*سيناريو توضيحي، وليس شركة حقيقية.*

**السياق.** يجب أن يحقق الدفع عند أحد متاجر التجزئة المعيار WCAG 2.2 AA بحلول تاريخ في العقد.

**المشكلة.** ليس لدى الفريق اختبار لإمكانية الوصول، وقد وجد آخر تدقيق يدوي 60 مشكلة متأخرا في الإصدار.

**ما طبق.** أضاف مهندس ضمان الجودة (QA Engineer) فحوص `AxeBuilder` إلى مجموعة Playwright للدفع بوسوم AA [KB#859]، وتفشل عند critical وserious [KB#851]؛ وأبلغت مهمة Lighthouse عن اتجاه درجة الصفحة [KB#871]؛ وروجعت النتائج غير المكتملة كل سبرنت [KB#845]؛ وغطى مرور يدوي بلوحة المفاتيح وقارئ الشاشة ما لا تغطيه الأتمتة [KB#872]، بما فيه معايير 2.2 الجديدة [KB#875][KB#877].

**النتيجة القابلة للقياس (أرقام السيناريو).** انخفضت النتائج الآلية من 38 إلى 3 خلال سبرنتين؛ وكانت مشكلات التدقيق البالغة 60 في معظمها بنودا يدوية فقط (ترتيب التركيز ورسائل الأخطاء)، وتكتشفها قائمة التحقق اليدوية الآن أبكر.

**الدرس.** تزيل الأتمتة العيوب المتكررة بكلفة قليلة؛ أما الباقي فعمل بشري ويجب أن يبدأ مبكرا.

## 10. افعلها بنفسك

ثلاث مهام، تنفذ في مشروع مبني من القسمين 2 و3 (`@playwright/test` و`@axe-core/playwright`). لكل مهمة اختبار إنجاز واحد: شغل الأمر؛ ويجب أن يطبع ما هو متوقع. ولا تعطى خطوات.

### المهمة 1: افحص صفحة حقيقية وأبق `incomplete` ظاهرة

اكتب `tests/task1.spec.ts`: افتح `https://the-internet.herokuapp.com/login`، وافحصها بوسوم WCAG الأربعة للمستويين A وAA، واطبع معرفات نتائج `incomplete`، وتحقق من أن لا مخالفات.

يكتمل العمل حين:

```bash
npx playwright test tests/task1.spec.ts --reporter=list
```

المتوقع: تحوي المخرجات `incomplete: color-contrast`، ويقرأ السطر الأخير `1 passed`، ورمز الخروج 0.

### المهمة 2: اجعل axe يسمي عيبا

اكتب `tests/task2.spec.ts`: حمل صفحة تبنيها بالدالة `page.setContent` فيها `lang` صالح و`title` و`main` وصورة واحدة `<img src="logo.png">` بلا نص بديل. افحصها دون عامل تصفية للوسوم وتحقق من أن معرفات المخالفات تحوي `image-alt` وأن أثرها `critical`.

يكتمل العمل حين:

```bash
npx playwright test tests/task2.spec.ts --reporter=list
```

المتوقع: يقرأ السطر الأخير `1 passed`، ورمز الخروج 0.

### المهمة 3: أفشل البناء عند النتائج الخطيرة واقرأ الفشل

اكتب `tests/task3.spec.ts`: افتح `https://demo.playwright.dev/todomvc/`، وافحص بوسوم WCAG الأربعة للمستويين A وAA، واحتفظ بالمخالفات التي أثرها `critical` أو `serious` فقط، وتحقق من أن قائمة معرفات قواعدها فارغة. يجب أن يفشل الاختبار، وأن يسمي الفشل القاعدة.

يكتمل العمل حين:

```bash
npx playwright test tests/task3.spec.ts --reporter=list
```

المتوقع: تحوي المخرجات `"color-contrast"`، ويقرأ السطر الأخير `1 failed`، ورمز الخروج 1.

## 11. اختبر نفسك

ثلاثة أسئلة في `practice/axe-accessibility.md` تختبر المهام: Q-axe-accessibility-01 (الهدف TASK-1) وQ-axe-accessibility-02 (الهدف TASK-2) وQ-axe-accessibility-03 (الهدف TASK-3). وست أسئلة أخرى في البنك نفسه تغطي الأقسام من 1 إلى 6. أجب عنها دون كتاب؛ والمفتاح والأسباب في `practice/axe-accessibility.key.md`.

## 12. المصادر

1. axe-core npm registry: latest — https://registry.npmjs.org/axe-core/latest — تاريخ الاسترجاع 2026-10-15 — [KB#837]
2. axe-core README (GitHub raw) — https://raw.githubusercontent.com/dequelabs/axe-core/develop/README.md — تاريخ الاسترجاع 2026-10-15 — [KB#839][KB#841][KB#843][KB#845]
3. axe-core LICENSE (GitHub raw) — https://raw.githubusercontent.com/dequelabs/axe-core/develop/LICENSE — تاريخ الاسترجاع 2026-10-15 — [KB#839]
4. axe-core docs: API.md (GitHub raw) — https://raw.githubusercontent.com/dequelabs/axe-core/develop/doc/API.md — تاريخ الاسترجاع 2026-10-15 — [KB#847][KB#849][KB#851][KB#853][KB#855]
5. @axe-core/playwright npm registry: latest — https://registry.npmjs.org/@axe-core/playwright/latest — تاريخ الاسترجاع 2026-10-15 — [KB#857]
6. playwright docs: Accessibility testing — https://playwright.dev/docs/accessibility-testing — تاريخ الاسترجاع 2026-10-15 — [KB#859][KB#861]
7. cypress-axe npm registry: latest — https://registry.npmjs.org/cypress-axe/latest — تاريخ الاسترجاع 2026-10-15 — [KB#863]
8. cypress-axe README (GitHub raw) — https://raw.githubusercontent.com/component-driven/cypress-axe/master/README.md — تاريخ الاسترجاع 2026-10-15 — [KB#865][KB#867]
9. lighthouse npm registry: latest — https://registry.npmjs.org/lighthouse/latest — تاريخ الاسترجاع 2026-10-15 — [KB#868]
10. lighthouse README (GitHub raw) — https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/readme.md — تاريخ الاسترجاع 2026-10-15 — [KB#869][KB#870]
11. Lighthouse docs: Accessibility scoring — https://developer.chrome.com/docs/lighthouse/accessibility/scoring — تاريخ الاسترجاع 2026-10-15 — [KB#871][KB#872]
12. W3C WCAG 2.2 (TR) — https://www.w3.org/TR/WCAG22/ — تاريخ الاسترجاع 2026-10-15 — [KB#873][KB#874][KB#875][KB#876][KB#877]
13. actions/upload-artifact README — https://github.com/actions/upload-artifact — تاريخ الاسترجاع 2026-10-15 — [KB#955]

غير مؤكد: العدد الإجمالي لمعايير النجاح في WCAG 2.2؛ وأوزان تدقيقات Lighthouse؛ والإشارات إلى قانون إمكانية الوصول الأوروبي وغيره من الإشارات القانونية؛ وسطر تثبيت `@axe-core/playwright` في صفحة Playwright. نقطة التفتيش البحثية: `research/axe-accessibility.md`.
