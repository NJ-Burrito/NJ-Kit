<!-- en-sha: d4b8e8f3c60ada161dfe2a73e27952a641c76137 -->
# Cypress — 16.2.0

> **الحالة:** حالي — أحدث إصدار على npm هو 16.2.0 [KB#246]، وصدر بتاريخ Oct 13, 2026 وفق سجل التغييرات في Cypress [KB#247]؛ والتطبيق مرخص بموجب MIT [KB#303]. أما Cypress Cloud (الخدمة المدفوعة) فهي منفصلة.
> **المستوى:** أداة (اختبار الويب الشامل من البداية إلى النهاية واختبار المكونات) · **آخر مراجعة:** 2026-10-16 مقابل docs.cypress.io؛ وقد شغلت شيفرة هذه الصفحة في ذلك التاريخ مع Cypress 16.2.0 (`samples/RESULTS.md`)

## 1. ما هي ومتى تستخدمها

Cypress مشغل اختبارات (test runner) بلغة JavaScript/TypeScript مبني لتطبيقات الويب. يثبت من npm، ويفتح تطبيقا تفاعليا يعرض صفحتك إلى جانب سجل الأوامر، ويعيد تشغيل الاختبارات عند حفظ ملف. وفكرته المميزة هي **قابلية إعادة المحاولة (retry-ability)**: فكل أمر يعيد المحاولة يفعل ذلك حتى 4 ثوان افتراضيا (`defaultCommandTimeout`) [KB#261]، فنادرا ما تكتب انتظارات. كما ينفذ اختبار المكونات، فيركب المكونات في متصفح حقيقي لا في نموذج كائن المستند (DOM) محاكى [KB#297].

**استخدم Cypress عندما** يعمل الفريق بلغة JavaScript/TypeScript، وسيكتب المطورون الاختبارات ويقرؤونها معك، والتطبيق تطبيق ويب ذو أصل (origin) واحد. والتغذية الراجعة السريعة في المتصفح أثناء الكتابة هي قوته.

**اعرف حدوده قبل اختياره:** لا يدعم Cypress التحكم في أكثر من متصفح مفتوح واحد في وقت واحد [KB#283]؛ ويرتبط كل اختبار بنطاق رئيسي واحد (superdomain)، ويتطلب التنقل بين الأصول داخل اختبار الأمر `cy.origin` [KB#285][KB#288]؛ وقد أهمل Electron ودعم WebKit تجريبي [KB#292].

| | Cypress | Playwright | Selenium |
|---|---|---|---|
| اللغات | JS/TS | TS/JS (+ غيرها) | كثيرة |
| أصول متعددة في اختبار واحد | يلزم `cy.origin` [KB#288] | عادي | عادي |
| متصفحات/علامات تبويب متعددة في آن واحد | لا [KB#283] | نعم | نعم |
| اختبار المكونات | نعم [KB#297] | غير مغطى في قاعدة المعرفة هذه | لا |
| سحابة مدفوعة | Cypress Cloud | لا يلزم شيء | موردون |

## 2. الإعداد

**الإصدار الذي روجع:** 16.2.0 [KB#246].

**المتطلبات.** Windows 10 و11 (x64) وWindows Server 2019 و2022 و2025 (x64) [KB#251]. وNode.js بالإصدارات 22.x و24.x و>=26.x [KB#253]. ويلزم npm >=10.1.0؛ وتدعم أيضا Yarn Classic >=1.22.22 وYarn Modern >=4.x وpnpm >=8.x [KB#255].

**التثبيت:**

```bash
mkdir cypress-demo && cd cypress-demo
npm init -y
npm install cypress --save-dev
npx cypress open
```

الأمر `npm install cypress --save-dev` هو التثبيت الموثق [KB#248]؛ ويفتح `npx cypress open` تطبيق Cypress، ويشغل `npx cypress run` الاختبارات حتى تنتهي، بلا واجهة افتراضيا [KB#249]. وإذا حجب وكيل (proxy) تنزيل الملف الثنائي بعد التثبيت، فإن التوثيق يعطي `npx cypress install` بديلا. وعلى Windows، إن توقف `npx cypress run` مع الرسالة `bad option: --smoke-test` فمتغير البيئة `ELECTRON_RUN_AS_NODE` مضبوط في صدفتك (تضبطه بعض المحررات والوكلاء)؛ ألغ ضبطه وأعد التشغيل (لوحظ في 2026-10-16).

**ملف التهيئة.** تهيأ Cypress بالدالة `defineConfig` من `cypress`، مع كائني تهيئة `e2e` و`component`؛ والخيار `devServer` مطلوب في كائن تهيئة المكونات [KB#266]:

```ts
// cypress.config.ts
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'https://example.cypress.io',
    specPattern: 'cypress/e2e/**/*.cy.{js,jsx,ts,tsx}',
  },
});
```

القيمة الافتراضية للخيار `baseUrl` هي null، والقيمة الافتراضية للخيار `e2e.specPattern` هي `cypress/e2e/**/*.cy.{js,jsx,ts,tsx}` [KB#264].

**المتصفحات.** يدعم Cypress رسميا آخر 3 إصدارات رئيسية من Chrome وFirefox وEdge [KB#290].

**CI.** انظر القسم 6.

## 3. دليل خطوة بخطوة

**الهدف:** اختبار تطبيق المهام النموذجي من Cypress: أضف مهمة، وأكمل واحدة، وصف القائمة؛ وشغله تفاعليا وبلا واجهة ومع تقرير JUnit. والهدف هو التطبيق العام `https://example.cypress.io/todo` (وبالتهيئة أعلاه يكون `baseUrl` له `https://example.cypress.io`). يبدأ بعنصرين هما "Pay electric bill" و"Walk the dog". وقد شغل كل ما يلي عليه في 2026-10-16.

**الخطوة 1. أنشئ ملف المواصفات** `cypress/e2e/todo.cy.ts`:

```ts
describe('todo', () => {
  beforeEach(() => {
    cy.visit('/todo');
  });

  it('starts with two items', () => {
    cy.get('.todo-list li').should('have.length', 2);
  });

  it('a new todo appears in the list and the counter', () => {
    cy.get('[data-test=new-todo]').type('buy milk{enter}');
    cy.get('.todo-list li').should('have.length', 3).last().should('contain.text', 'buy milk');
    cy.get('.todo-count').should('contain.text', '3 items left');
  });

  it('a completed todo leaves the Active filter', () => {
    cy.contains('.todo-list li', 'Pay electric bill').find('.toggle').check();
    cy.contains('a', 'Active').click();
    cy.get('.todo-list li').should('have.length', 1);
  });
});
```

يبدأ كل اختبار بالأمر `cy.visit('/todo')`، فينطلق من العنصرين نفسيهما ولا تعتمد الاختبارات بعضها على بعض. وفي تطبيقك أنت، غير `baseUrl` والمحددات، واطلب من المطورين سمات `data-test`.

**الخطوة 2. افتحه.** `npx cypress open`، واختر E2E testing، واختر متصفحا، وانقر ملف المواصفات. يعرض سجل الأوامر على اليسار كل خطوة؛ ومرر المؤشر لترى الصفحة في تلك اللحظة.

**الخطوة 3. شغله بلا واجهة.** `npx cypress run` [KB#249]. وأضف `--browser chrome` أو `--spec cypress/e2e/login.cy.ts` للتضييق.

**الخطوة 4. أضف تقريرا.** بمراسل JUnit المدمج [KB#294]:

```bash
npx cypress run --reporter junit --reporter-options "mochaFile=results/my-test-output-[hash].xml,toConsole=true"
```

ينبه التوثيق إلى أنه مع عدة ملفات مواصفات يكتب كل ملف فوق اسم `mochaFile` الثابت؛ فاستخدم العنصر النائب `[hash]` كما في الأعلى.

**الخطوة 5. أودع وشغل في CI** (القسم 6).

## 4. الميزات الأساسية مع أمثلة

### 4.1 الأوامر وقابلية إعادة المحاولة والمهلات
`cy.get` و`cy.contains` و`.type` و`.click` و`.should` تكون سلاسل؛ والأوامر التي تستعلم عن DOM تعيد المحاولة. القيمة الافتراضية للخيار `defaultCommandTimeout` هي 4000 ms [KB#257]، وهي الزمن الذي ينتظره Cypress حتى تنتهي مهلة معظم الأوامر المبنية على DOM. قيم افتراضية أخرى: `pageLoadTimeout` 60000 ms، `requestTimeout` 5000 ms، `responseTimeout` 30000 ms، `taskTimeout` 60000 ms [KB#259]. وتنطبق إعادة المحاولة على آخر استعلام مع تحققاته؛ والفخ المعتاد هو خلط نتائج `cy.get` داخل دوال `then`، وهي لا تعيد المحاولة.

```ts
cy.visit('/todo');
cy.get('.todo-list li').should('have.length', 2);   // retries up to the timeout
cy.get('.todo-count').should('contain.text', '2 items left');
```

### 4.2 التحكم في الشبكة بالأمر `cy.intercept`
الأمر `cy.intercept(method, url, staticResponse)` يراقب الطلبات المطابقة أو يستبدلها ببديل ثابت [KB#271]:

```ts
cy.intercept('GET', '**/comments/*', { statusCode: 500 }).as('getComment');
cy.visit('/commands/network-requests');
cy.get('.network-btn').click();
cy.wait('@getComment').its('response.statusCode').should('eq', 500);
```

يتيح لك البديل الثابت اختبار حالات الخطأ (خطأ في الخادم، ومهلة، وقائمة فارغة) التي يصعب إثارتها في بيئة حقيقية. ويستخدم المثال صفحة Cypress النموذجية لطلبات الشبكة، التي يطلق زرها الطلب.

### 4.3 استدعاءات API بالأمر `cy.request`
يرسل `cy.request` طلب HTTP من Node.js، فلا ينطبق CORS، ويشارك ملفات تعريف الارتباط مع المتصفح [KB#273]. استخدمه لإنشاء البيانات أو لتسجيل الدخول بسرعة:

```ts
cy.request('POST', 'https://jsonplaceholder.typicode.com/posts', { title: 'buy milk', userId: 1 })
  .its('status').should('eq', 201);
```

### 4.4 الجلسات
الأمر `cy.session(id, setup)` يخزن مؤقتا الجلسة التي أنشأتها `setup` ويستعيدها، مع الخيار `validate` اختياريا [KB#268]:

يسجل المثال الدخول إلى العرض العام `https://the-internet.herokuapp.com/login` (وهو ينشر مستخدمه التجريبي `tomsmith` وكلمة مروره في صفحة الدخول). وتمرر كلمة المرور بوصفها متغير بيئة، حتى لا تضمن مجموعاتك كلمة مرور في الشيفرة أبدا. وفي Cypress 16 لم يعد `Cypress.env()` موجودا ويرمي خطأ (لوحظ في 2026-10-16)؛ فاقرأ القيمة بالأمر `cy.env()`.

```ts
// cypress/support/commands.ts
Cypress.Commands.add('login', (user: string, pw: string) => {
  cy.session([user], () => {
    cy.visit('https://the-internet.herokuapp.com/login');
    cy.get('#username').type(user);
    cy.get('#password').type(pw, { log: false });
    cy.contains('button', 'Login').click();
    cy.url().should('include', '/secure');
  });
});
```

```ts
// in a test; run with CYPRESS_DEMO_PASSWORD set
cy.env(['DEMO_PASSWORD']).then(({ DEMO_PASSWORD }) => {
  cy.login('tomsmith', DEMO_PASSWORD);
});
cy.visit('https://the-internet.herokuapp.com/secure');
cy.contains('h2', 'Secure Area').should('be.visible');
```

### 4.5 الأوامر المخصصة
الأمر `Cypress.Commands.add(name, callbackFn)` يضيف أمرا مخصصا؛ و`Cypress.Commands.overwrite(name, callbackFn)` يستبدل أمرا موجودا [KB#275]. وأمر تسجيل الدخول أعلاه مثال على ذلك. وفي TypeScript صرح بنوع الأمر في ملف `cypress/support/index.d.ts` (انظر توثيق TypeScript في Cypress).

### 4.6 ملفات البيانات الثابتة (Fixtures)
الأمر `cy.fixture` يحمل بيانات من `fixturesFolder`، وقيمته الافتراضية `cypress/fixtures` [KB#277]:

مع ملف `cypress/fixtures/orders.json` الذي يحوي مصفوفة من ثلاثة كائنات:

```ts
cy.fixture('orders.json').then((orders) => {
  expect(orders).to.have.length(3);
});
```

### 4.7 عزل الاختبارات
يشغل Cypress افتراضيا كل اختبار في سياق متصفح نظيف؛ ويتحكم في هذا السلوك الخيار `testIsolation` [KB#281]. لا تعطله لتشارك الحالة بين الاختبارات؛ استخدم `cy.session`.

### 4.8 عبور الأصول
تتطلب الأصول المختلفة داخل اختبار واحد الأمر `cy.origin()`؛ وبدونه يعطي زيارة أصلين في اختبار واحد خطأ [KB#288]. ومن الحالات المعتادة تسجيل الدخول عند مزود هوية؛ ويعبر المثال من موقع Cypress النموذجي إلى عرض تسجيل الدخول:

```ts
cy.visit('/');
cy.origin('https://the-internet.herokuapp.com', () => {
  cy.visit('/login');
  cy.get('#username').type('tomsmith');
});
```

### 4.9 اختبار المكونات
تركب المكونات في متصفح حقيقي [KB#297]، وتهيأ عبر كائن تهيئة المكونات الذي يلزم فيه الخيار `devServer` [KB#266]. استخدم اختبارات المكونات للتحقق من النماذج وفرز الجداول ومعالجة التركيز في النوافذ المنبثقة؛ واستخدم E2E للرحلات.

### 4.10 Cypress Cloud
الخيار `--parallel` يتطلب `--record`، ويستطيع Cypress تشغيل الاختبارات المسجلة بالتوازي عبر عدة أجهزة [KB#299]. وهذا يحتاج إلى حساب Cypress Cloud ومفتاح تسجيل، فلم يشغل (`not run: needs a Cypress Cloud account`):

```bash
cypress run --record --key=abc123 --parallel
```

التجربة المجانية 30 يوما مع 50,000 نتيجة اختبار و50 مستخدما؛ ولم تجد الصفحات المجلوبة حدود الخطة المجانية الدائمة [KB#301]. والسحابة اختيارية؛ ويمكنك تشغيل Cypress مجانا دونها.

## 5. أفضل الممارسات

1. **اختر بسمة مخصصة** (`data-test` كما يفعل التطبيق النموذجي، أو `data-testid`)، لا بفئات CSS.
2. **لا تستخدم `cy.wait(ms)` ثابتا.** سم الطلب بالاسم المستعار وانتظر `cy.wait('@alias')` [KB#271]، أو تحقق من العنصر [KB#257].
3. **سجل الدخول عبر API أو `cy.session`،** لا عبر الواجهة في كل اختبار [KB#268][KB#273].
4. **أبق كل اختبار مستقلا؛** واعتمد على عزل الاختبارات [KB#281].
5. **استبدل بالبدائل الثابتة ما يلزم فقط.** استخدم `cy.intercept` لحالات الأخطاء وأطراف ثالثة بطيئة [KB#271]؛ وأبق اختبارات المسار السعيد على الخادم الخلفي الحقيقي.
6. **استخدم الأوامر المخصصة للإجراءات المتكررة،** لا للتحققات التي يجب أن تظهر في الاختبار [KB#275].
7. **أصل واحد لكل اختبار حين يمكن؛** واستخدم `cy.origin` عن قصد [KB#285][KB#288].
8. **أسماء ملفات تقارير فريدة** بالعنصر `[hash]` عند استخدام مراسل JUnit.
9. **ثبت إصدار Cypress** في `package.json` وطابق نطاق Node في CI [KB#253].

## 6. التكامل

**GitHub Actions.** يستخدم الإعداد الأساسي في التوثيق الإجراء الرسمي [KB#305]:

```yaml
name: Cypress Tests
on: push
jobs:
  cypress-run:
    runs-on: ubuntu-24.04
    steps:
      - name: Checkout
        uses: actions/checkout@v7
      - name: Cypress run
        uses: cypress-io/github-action@v7
        with:
          build: npm run build
          start: npm start
```

يبني الإجراء التطبيق ويشغله وينفذ `cypress run`. وارفع مجلد JUnit وأي لقطات شاشة أو مقاطع فيديو بالإجراء `actions/upload-artifact` (انظر صفحة GitHub Actions [KB#955]).

**المراسلات.** يستخدم Cypress مراسل spec افتراضيا؛ و`junit` و`teamcity` مدمجان في Cypress بوصفهما مراسلين من الطرف الثالث (3rd party) في Mocha [KB#294].

**Jira / Azure DevOps.** أنتج JUnit واستورده في Xray (صفحة Jira) أو انشره بالمهمة `PublishTestResults@2` (صفحة Azure DevOps). ضع مفتاح التذكرة في عنوان الاختبار.

**التوازي.** `--record --parallel` مع Cypress Cloud [KB#299]، أو قسم ملفات المواصفات بنفسك على مهام CI (مصفوفة بحسب المجلد) حين لا تستخدم Cloud.

## 7. المآزق الشائعة وكيف تتجنبها

| المأزق | لماذا يحدث | كيف تتجنبه | علامة الإنذار المبكر |
|---|---|---|---|
| الاختبار يحتاج موقعين أو علامتي تبويب | حد المتصفح الواحد والنطاق الرئيسي الواحد [KB#283][KB#285] | `cy.origin` [KB#288]؛ أو اختر أداة أخرى للرحلة | أخطاء "Cross origin" |
| بحث غير مستقر عن العناصر | التحققات الموضوعة داخل `.then` لا تعيد المحاولة | أبق `.should` مسلسلا بالاستعلام [KB#257] | ينجح في التشغيل الثاني |
| `cy.wait(ms)` ثابت في الشيفرة | نسخ أمثلة قديمة | سم الطلب وانتظر الشبكة [KB#271] | يزداد زمن المجموعة |
| تسجيل الدخول عبر الواجهة في كل اختبار | الراحة | `cy.session` [KB#268] | مجموعة بطيئة ومصادقة محدودة المعدل |
| ملفات JUnit تكتب فوق بعضها | `mochaFile` ثابت | العنصر النائب `[hash]` | آخر ملف مواصفات فقط في التقرير |
| `Cypress.env()` يرمي خطأ في Cypress 16 | الأمثلة القديمة تقرأ المتغيرات هكذا | استخدم `cy.env([...])` (القسم 4.4) | خطأ "`Cypress.env()` was removed" |
| `bad option: --smoke-test` على Windows | `ELECTRON_RUN_AS_NODE` مضبوط في الصدفة | ألغ ضبطه قبل `npx cypress run` | لا يبدأ Cypress |
| إصدار Node/npm خاطئ | قواعد التثبيت [KB#253][KB#255] | طابق إصدار Node في CI | أخطاء في التثبيت |
| الاعتماد على Electron/WebKit | مهمل/تجريبي [KB#292] | اختبر Chrome وFirefox وEdge [KB#290] | إخفاقات خاصة بمتصفح |
| توقع التوازي دون Cloud | `--parallel` يحتاج `--record` [KB#299] | قسم ملفات المواصفات في CI | أخطاء في الخيارات |
| مشاركة الحالة بين الاختبارات | تعطيل العزل | أبق القيمة الافتراضية للخيار `testIsolation` [KB#281] | إخفاقات تعتمد على الترتيب |

## 8. ملاحظات المرشد

**تعلم أولا:** `cy.visit` و`cy.get` و`cy.contains` و`.type` و`.click` و`.should`، ولماذا لا يشبه سجل أوامر Cypress سكربتا عاديا (تصطف الأوامر وتعمل لاحقا). وتعلم `cy.intercept` ثانيا [KB#271].

**تمرن هذا الأسبوع:** اليوم 1 ثبت وشغل ملف مواصفات في `cypress open` [KB#249]. اليوم 2 اختبارات تسجيل الدخول بمعرفات الاختبار. اليوم 3 استبدل فشل API ببديل ثابت بالأمر `cy.intercept`. اليوم 4 انقل تسجيل الدخول إلى `cy.session` [KB#268]. اليوم 5 شغل في GitHub Actions مع تقرير JUnit [KB#294][KB#305].

**خطأ يقع فيه المبتدئون:** افتراض أن Cypress يستطيع قيادة أي مسار في أي متصفح. اعرف حدود الأصل الواحد والمتصفح الواحد قبل أن تعد بتغطية رحلة OAuth أو رحلة متعددة النوافذ [KB#283][KB#285].

**كيف تظهر المهارة في العمل:** أضف اختبار مكون للنموذج الذي يسبب معظم الخلل، وملف README قصيرا يعرض `npx cypress open` والأوامر الثلاثة التي يحتاجها المطور.

## 9. دراسة حالة توضيحية

*سيناريو توضيحي، وليس شركة حقيقية.*

**السياق.** فريق واجهة أمامية بلغة React من خمسة مطورين ليس لديه فحوص آلية للواجهة؛ وينضم مهندس ضمان الجودة.

**المشكلة.** تظهر انحدارات الواجهة في نموذج الطلب كل سبرنت، ويتردد المطورون في صيانة اختبارات في أداة أو لغة منفصلة.

**ما طبق.** استخدم مهندس ضمان الجودة Cypress ليشغل المطورون الاختبارات بالأمر `npx cypress open` [KB#249]؛ وركبت اختبارات المكونات النموذج في متصفح حقيقي [KB#297]؛ ومحاكى `cy.intercept` أخطاء الخادم [KB#271]؛ وسجل الدخول بالأمر `cy.session` [KB#268]؛ وشغل GitHub Actions المجموعة عند كل دفع [KB#305].

**النتيجة القابلة للقياس (أرقام السيناريو).** انخفضت انحدارات نموذج الطلب من نحو أربعة في السبرنت إلى واحد؛ وأضاف المطورون 12 اختبارا من أصل 35 بأنفسهم.

**الدرس.** الأداة الصحيحة هي التي سيبقيها الفريق كله حية؛ وقد جعل ملاءمة JavaScript في Cypress ذلك ممكنا.

## 10. افعلها بنفسك

ثلاث مهام على تطبيق المهام النموذجي من Cypress `https://example.cypress.io/todo`. اعمل في مشروع مبني من القسمين 2 و3 (وقيمة `baseUrl` فيه `https://example.cypress.io`). لكل مهمة اختبار إنجاز واحد: شغل الأمر؛ ويجب أن يطبع ما هو متوقع. ولا تعطى خطوات.

### المهمة 1: أضف مهمة وتحقق من العداد

اكتب `cypress/e2e/task1.cy.ts`: افتح التطبيق، وأضف المهمة "task one"، وتحقق من أن القائمة صارت فيها ثلاثة عناصر، وأن الأخير هو "task one"، وأن العداد يقرأ "3 items left".

يكتمل العمل حين:

```bash
npx cypress run --spec cypress/e2e/task1.cy.ts
```

المتوقع: تحوي المخرجات `1 passing` و`All specs passed!`، ورمز الخروج 0.

### المهمة 2: أكمل مهمة وصف القائمة

اكتب `cypress/e2e/task2.cy.ts`: علم "Walk the dog"، وافتح عامل التصفية Completed، وتحقق من أن عنصرا واحدا بالضبط معروض وأنه "Walk the dog".

يكتمل العمل حين:

```bash
npx cypress run --spec cypress/e2e/task2.cy.ts
```

المتوقع: تحوي المخرجات `1 passing` و`All specs passed!`، ورمز الخروج 0.

### المهمة 3: استبدل طلبا فاشلا ببديل ثابت

اكتب `cypress/e2e/task3.cy.ts`: استبدل كل طلب `GET` ينتهي عنوانه بالمسار `/comments/<id>` ببديل ثابت برمز الحالة 500، وافتح `/commands/network-requests`، وانقر زر الشبكة، وانتظر الطلب ذا الاسم المستعار، وتحقق من أن رمز حالة استجابته 500.

يكتمل العمل حين:

```bash
npx cypress run --spec cypress/e2e/task3.cy.ts
```

المتوقع: تحوي المخرجات `1 passing` و`All specs passed!`، ورمز الخروج 0.

## 11. اختبر نفسك

ثلاثة أسئلة في `practice/cypress.md` تختبر المهام: Q-cypress-01 (الهدف TASK-1) وQ-cypress-02 (الهدف TASK-2) وQ-cypress-03 (الهدف TASK-3). وسبعة أسئلة أخرى في البنك نفسه تغطي الأقسام من 1 إلى 6. أجب عنها دون كتاب؛ والمفتاح والأسباب في `practice/cypress.key.md`.

## 12. المصادر

1. cypress npm registry: cypress latest — https://registry.npmjs.org/cypress/latest — تاريخ الاسترجاع 2026-10-15 — [KB#246]
2. cypress docs: changelog (16.2.0) — https://docs.cypress.io/app/releases/changelog — تاريخ الاسترجاع 2026-10-15 — [KB#247]
3. cypress docs: install — https://docs.cypress.io/app/get-started/install-cypress — تاريخ الاسترجاع 2026-10-15 — [KB#248][KB#251][KB#253][KB#255]
4. cypress docs: command line (cypress run / open) — https://docs.cypress.io/app/run-tests/command-line — تاريخ الاسترجاع 2026-10-15 — [KB#249]
5. cypress docs: configuration (timeouts, baseUrl, specPattern) — https://docs.cypress.io/app/configure/configuration — تاريخ الاسترجاع 2026-10-15 — [KB#257][KB#259][KB#264]
6. cypress docs: retry-ability — https://docs.cypress.io/app/core-concepts/retry-ability — تاريخ الاسترجاع 2026-10-15 — [KB#261]
7. cypress docs: advanced installation — https://docs.cypress.io/app/get-started/advanced-installation — تاريخ الاسترجاع 2026-10-15 — [KB#266]
8. cypress docs: cy.session — https://docs.cypress.io/api/commands/session — تاريخ الاسترجاع 2026-10-15 — [KB#268]
9. cypress docs: cy.intercept — https://docs.cypress.io/api/commands/intercept — تاريخ الاسترجاع 2026-10-15 — [KB#271]
10. cypress docs: cy.request — https://docs.cypress.io/api/commands/request — تاريخ الاسترجاع 2026-10-15 — [KB#273]
11. cypress docs: Cypress.Commands custom commands — https://docs.cypress.io/api/cypress-api/custom-commands — تاريخ الاسترجاع 2026-10-15 — [KB#275]
12. cypress docs: cy.fixture — https://docs.cypress.io/api/commands/fixture — تاريخ الاسترجاع 2026-10-15 — [KB#277]
13. cypress docs: test isolation — https://docs.cypress.io/app/core-concepts/test-isolation — تاريخ الاسترجاع 2026-10-15 — [KB#281]
14. cypress docs: trade-offs — https://docs.cypress.io/app/core-concepts/trade-offs — تاريخ الاسترجاع 2026-10-15 — [KB#283][KB#285]
15. cypress docs: cross-origin testing — https://docs.cypress.io/app/write-tests/cross-origin-testing — تاريخ الاسترجاع 2026-10-15 — [KB#288]
16. cypress docs: launching browsers — https://docs.cypress.io/app/run-tests/launching-browsers — تاريخ الاسترجاع 2026-10-15 — [KB#290][KB#292]
17. cypress docs: reporters — https://docs.cypress.io/app/run-tests/reporters — تاريخ الاسترجاع 2026-10-15 — [KB#294]
18. cypress docs: component testing get started — https://docs.cypress.io/app/write-tests/component-testing/get-started — تاريخ الاسترجاع 2026-10-15 — [KB#297]
19. cypress docs: Cloud parallelization — https://docs.cypress.io/cloud/features/smart-orchestration/parallelization — تاريخ الاسترجاع 2026-10-15 — [KB#299]
20. cypress docs: Cloud free trial — https://docs.cypress.io/cloud/get-started/free-trial — تاريخ الاسترجاع 2026-10-15 — [KB#301]
21. cypress app LICENSE (github cypress-io/cypress) — https://raw.githubusercontent.com/cypress-io/cypress/develop/LICENSE — تاريخ الاسترجاع 2026-10-15 — [KB#303]
22. cypress docs: GitHub Actions CI — https://docs.cypress.io/app/run-tests/continuous-integration/github-actions — تاريخ الاسترجاع 2026-10-15 — [KB#305]
23. actions/upload-artifact README — https://github.com/actions/upload-artifact — تاريخ الاسترجاع 2026-10-15 — [KB#955]

غير مؤكد: حدود الخطة المجانية الدائمة وأسعار Cypress Cloud؛ والتغييرات الجذرية في Cypress 16 مقارنة بالإصدار 15؛ والجداول الشاملة لخيارات `cy.visit` و`cy.get` و`cy.contains`. نقطة التفتيش البحثية: `research/cypress.md`.
