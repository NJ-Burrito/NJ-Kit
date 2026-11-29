<!-- en-sha: 754b0a37fa35d400aeaaf639a3a49895cbf2f4db -->
# Playwright (TypeScript) — @playwright/test 1.64.1

> **الحالة:** حالي — سجل npm registry للحزمة `@playwright/test` هو الإصدار 1.64.1 [KB#92]، والترخيص Apache-2.0 [KB#94].
> **المستوى:** أداة (أتمتة الاختبار، واجهة ويب وAPI) · **آخر تحقق:** 2026-10-16 مقابل توثيق playwright.dev؛ وقد شغلت شيفرة هذه الصفحة في ذلك التاريخ (`samples/RESULTS.md`)

## 1. ما هي ومتى تستخدمها

Playwright Test هو مشغل الاختبارات (test runner) الذي يأتي مع مكتبة Playwright لأتمتة المتصفحات. يتحكم في Chromium وWebKit وFirefox على Windows وLinux وmacOS، مع محاكاة أصلية للهاتف المحمول لمتصفح Chrome على Android وMobile Safari [KB#108]. تكتب الاختبارات بلغة TypeScript (أو JavaScript)، ويمنحك تثبيت واحد المشغل والتحققات والتنفيذ المتوازي ومولدات التقارير وعارض الأثر (trace viewer) ومولد الشيفرة، فلا يضطر مهندس ضمان الجودة إلى تجميع خمس مكتبات قبل كتابة أول اختبار.

**استخدمه عندما** يجب أن تؤتمت فحوصا شاملة من البداية إلى النهاية لتطبيق ويب، وتريد أن تستدعي الأداة نفسها واجهة API الخاصة بالتطبيق (انظر القسم 4)، وتقدر الاختبارات المستقرة على الاختبارات الذكية. ويأتي استقراره من قرار تصميمي واحد: المحددات (locators) هي القطعة المركزية في الانتظار التلقائي وإعادة المحاولة، فنادرا ما تكتب أوامر نوم [KB#125].

| الحاجة | Playwright | Selenium WebDriver | Cypress |
|---|---|---|---|
| اللغة | TypeScript/JavaScript (هذه الصفحة)؛ وتوجد ارتباطات أخرى | لغات كثيرة | JavaScript/TypeScript |
| الانتظار | تلقائي للمحددات والتحققات الموجهة للويب [KB#125][KB#126] | تكتب أنت الانتظارات الصريحة | إعادة محاولة تلقائية (retry-ability) |
| المتصفحات في تشغيل واحد | Chromium وWebKit وFirefox عبر `projects` [KB#108] | أي متصفح له مشغل (driver) | متصفح واحد مفتوح في كل مرة (انظر صفحة Cypress) |
| الأنسب في | مجموعات E2E وAPI جديدة للويب | مجموعات Java/C#/Python القائمة ومنظومات Grid | فرق الواجهة الأمامية التي تريد مشغلا داخل المتصفح |

اختر Selenium عندما تملك الشركة منظومة Selenium/Grid كبيرة أو فريقا لا يعمل بلغة JavaScript. واختر Playwright لمجموعة اختبارات جديدة. ولا تستخدم أي أداة أتمتة لواجهة المستخدم في اختبار الحمل (استخدم k6 أو JMeter) ولا لإثبات إمكانية الوصول (فهي لا تجد إلا جزءا منها، انظر صفحة axe).

## 2. الإعداد

**الإصدار الذي فحص:** `@playwright/test` 1.64.1، جلب في 2026-10-16 [KB#92].

**متطلبات النظام.** يذكر التوثيق Node.js بالإصدارات الأحدث 22.x أو 24.x أو 26.x [KB#104]. وتقول بيانات npm الوصفية للإصدار نفسه `engines: node >=20` [KB#97]. وهذان المصدران متعارضان. اعتبر التوثيق هو البيان المعتمد للدعم واستخدم Node 22 أو 24 LTS؛ ولا تعتمد على Node 20. أنظمة التشغيل المدعومة: Windows 11 أو أحدث، أو Windows Server 2019 أو أحدث، أو WSL؛ وmacOS 14 (Sonoma) أو أحدث؛ وDebian 12/13 وUbuntu 22.04/24.04/26.04 على معمارية x86-64 أو arm64 [KB#106].

**التثبيت على Windows (PowerShell أو Git Bash):**

```bash
mkdir todo-e2e && cd todo-e2e
npm init playwright@latest
```

يهيئ الأمر مشروعا جديدا أو يضيف Playwright إلى مشروع قائم؛ ويعمل أيضا `yarn create playwright` و`pnpm create playwright` [KB#99]. وهو ينشئ `playwright.config.ts` و`package.json` وملف قفل ومجلد `tests/` فيه `example.spec.ts`، وينزل الملفات التنفيذية للمتصفحات [KB#101]. جرت هذه الصفحة وعيناتها على `@playwright/test@1.64.1`؛ ويثبت `npm init playwright@latest` أحدث إصدار يوم التنفيذ، فلاتباع الصفحة تماما نفذ `npm install -D @playwright/test@1.64.1` ثم `npx playwright install`. وللترقية لاحقا نفذ `npm install -D @playwright/test@latest` ثم `npx playwright install` لتنزيل المتصفحات المطابقة (أضف `--with-deps` على Linux في CI، إذ يثبت مكتبات نظام التشغيل).

**التثبيت في CI:** تشغل مهمة GitHub Actions في التوثيق الأمر `npm ci` ثم `npx playwright install --with-deps` ثم `npx playwright test` [KB#131]. أو شغل الاختبارات في صورة الحاوية (container) الواردة في التوثيق، مثل `mcr.microsoft.com/playwright:v1.64.0-noble` [KB#132]؛ وثبت وسم الصورة على الإصدار نفسه الموجود في `package.json`.

## 3. دليل خطوة بخطوة

**الهدف:** أول اختبار حقيقي على تطبيق عام، ثم تشغيله محليا وفي وضع الواجهة (UI mode) وقراءة تقرير HTML. الهدف هو العرض التجريبي TodoMVC على `https://demo.playwright.dev/todomvc/` (وهو العرض نفسه الذي يستخدمه توثيق Playwright مع codegen [KB#123]). وقد شغل كل ما يلي عليه في 2026-10-16. ولاستخدام تطبيقك أنت عدل `baseURL` والمحددات.

**الخطوة 1. اضبط التهيئة.** حرر `playwright.config.ts`. في ملف التهيئة النموذجي بالتوثيق تقع خيارات المشغل في المستوى الأعلى (`testDir` و`fullyParallel` و`forbidOnly` و`retries` و`workers` و`globalTimeout` و`reporter` و`projects` و`webServer`)، ويحمل `use` القيمتين `baseURL` و`trace` [KB#111].

```ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: 'tests',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,          // fail CI if someone left test.only
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: 'html',
  use: {
    baseURL: 'https://demo.playwright.dev/todomvc/',
    trace: 'on-first-retry',
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
  ],
});
```

سبب هذه القيم: القيمة الافتراضية في سطر الأوامر هي لا إعادة محاولة [KB#114]، فتختارها أنت؛ ويستخدم مثال التوثيق `retries: process.env.CI ? 2 : 0` [KB#1124]. ويوصي توثيق CI بعامل واحد في CI طلبا للاستقرار وقابلية إعادة الإنتاج [KB#1130]. والخيار `trace: 'on-first-retry'` هو الإعداد الذي يوصي به التوثيق لتشغيل CI [KB#122]. ينتهي `baseURL` بشرطة مائلة وتفتح الاختبارات `'./'`، لأن التطبيق يقع تحت `/todomvc/`؛ أما مسار يبدأ بشرطة مائلة فيحل مقابل جذر المضيف.

**الخطوة 2. اكتب الاختبار** في `tests/todos.spec.ts`:

```ts
import { test, expect } from '@playwright/test';

test.describe('todos', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('./');
  });

  test('a new todo appears in the list', async ({ page }) => {
    await page.getByPlaceholder('What needs to be done?').fill('buy milk');
    await page.getByPlaceholder('What needs to be done?').press('Enter');
    await expect(page.getByTestId('todo-title')).toHaveText('buy milk');
    await expect(page.getByTestId('todo-count')).toContainText('1 item left');
  });

  test('a completed todo leaves the Active filter', async ({ page }) => {
    await page.getByPlaceholder('What needs to be done?').fill('buy milk');
    await page.getByPlaceholder('What needs to be done?').press('Enter');
    await page.getByRole('checkbox', { name: 'Toggle Todo' }).check();
    await page.getByRole('link', { name: 'Active' }).click();
    await expect(page.getByTestId('todo-item')).toHaveCount(0);
  });
});
```

يعمل `test.beforeEach` داخل `test.describe` قبل كل اختبار في المجموعة، فيبدأ كل اختبار على صفحة جديدة. وينشئ كل اختبار بياناته بنفسه، فيمكن تشغيل الاثنين بالتوازي.

**الخطوة 3. شغله.**

```bash
npx playwright test                 # headless, all projects
npx playwright test --headed        # watch the browser
npx playwright test --ui            # UI mode: time travel with a watch mode [KB#128]
npx playwright test -g "completed todo"   # run by title
npx playwright test --debug         # PWDEBUG=1, no timeout, headed, one worker [KB#117]
npx playwright show-report          # open the HTML report [KB#129]
```

خيارات سطر الأوامر `--ui` و`--headed` و`--project` و`-g/--grep` موثقة في مرجع سطر الأوامر [KB#118]؛ ويوقف `-x` أو `--max-failures` التشغيل بعد أول الإخفاقات، ويشغل `--shard` جزءا واحدا من المجموعة [KB#1127][KB#1126].

**الخطوة 4. اقرأ فشلا.** يفتح تقرير HTML نفسه تلقائيا عندما يفشل بعض الاختبارات (الخيار `open`: القيم `always` أو `never` أو `on-failure`) [KB#129]. افتح الاختبار الفاشل، وافحص سطر الخطأ، ثم الأثر (trace). يفتح الأثر بالأمر `npx playwright show-trace path/to/trace.zip` [KB#122]. ويعرض الأثر كل إجراء ولقطة من DOM قبله وبعده ومكالمات الشبكة ومخرجات وحدة التحكم. ويطبع التحقق الفاشل القيمة المتوقعة والقيمة المستلمة، فأول ما تقرؤه هو ذلك الزوج (تجعلك المهمة 3 أدناه تقرأ واحدا).

**الخطوة 5. سجل لتتعلم لا لتسلم.** يسجل الأمر `npx playwright codegen demo.playwright.dev/todomvc` نقراتك ويولد شيفرة الاختبار [KB#123]. استخدمه لاكتشاف أسماء الأدوار والتسميات، ثم أعد كتابة الناتج يدويا وفق قواعد القسم 5.

## 4. الميزات الأساسية مع أمثلة

تعمل أمثلة هذا القسم على صفحة TodoMVC نفسها (ويستخدم المثال 4.5 واجهة API وهمية عامة، والمثال 4.4 عرض تسجيل دخول عاما). وقد شغلت كل كتلة في 2026-10-16.

### 4.1 المحددات والانتظار التلقائي

يسرد التوثيق هذه المحددات المدمجة الموصى بها: `getByRole` و`getByText` و`getByLabel` و`getByPlaceholder` و`getByAltText` و`getByTitle` و`getByTestId`؛ وتقرأ الأخيرة السمة `data-testid` افتراضيا ويمكن ضبط أسماء سمات أخرى [KB#124]. تطابق `getByRole` ما يراه المستخدم والتقنيات المساعدة، فهي نقطة البداية. المحددات هي القطعة المركزية في الانتظار التلقائي وإعادة المحاولة [KB#125].

```ts
await page.getByRole('listitem').filter({ hasText: 'call mum' }).getByRole('checkbox').check();
await page.getByPlaceholder('What needs to be done?').fill('walk dog');
await expect(page.getByTestId('todo-title').first()).toBeVisible();
```

التسلسل (عنصر قائمة مصفى بنصه، ثم مربع الاختيار داخله) هو طريقة استهداف عنصر تحكم واحد من عناصر متطابقة كثيرة دون فهرس.

### 4.2 التحققات الموجهة للويب (Web-first assertions)

يعيد `await expect(locator).toBeVisible()` المحاولة حتى يتحقق الشرط أو تنتهي مهلة التحقق؛ ومن الدوال المعيدة للمحاولة تلقائيا `toBeVisible` و`toHaveText` و`toHaveCount` و`toHaveURL` و`toHaveTitle` [KB#126]. ومهلة التحقق منفصلة عن مهلة الاختبار وقيمتها الافتراضية 5 ثوان [KB#1128]. والتحقق اللين الفاشل (`expect.soft`) لا يوقف الاختبار لكنه يسجله فاشلا [KB#127]، وهذا مفيد لفحص حقول كثيرة في صفحة واحدة ضمن تشغيل واحد.

```ts
await expect(page.getByTestId('todo-item')).toHaveCount(3);          // retries until 3 items
await expect.soft(page.getByTestId('todo-count')).toContainText('3 items left');
await expect.soft(page.getByTestId('todo-title').first()).toHaveText('buy milk');
```

لا تكتب `expect(await locator.isVisible()).toBe(true)`: فهو يقرأ مرة واحدة ولا ينتظر.

### 4.3 التجهيزات (Fixtures) والإعداد المشترك

تمنح التجهيزة كل اختبار ما يحتاجه بالضبط وتنظفه بعده. تنشأ التجهيزات المخصصة بالدالة `test.extend()` التي ينشئ كائن `test` جديدا يتضمن التجهيزة [KB#133].

```ts
import { test as base, expect, type Page } from '@playwright/test';

class TodoPage {
  constructor(private page: Page) {}
  async open() { await this.page.goto('./'); }
  async add(title: string) {
    const box = this.page.getByPlaceholder('What needs to be done?');
    await box.fill(title);
    await box.press('Enter');
  }
}

export const test = base.extend<{ todoPage: TodoPage }>({
  todoPage: async ({ page }, use) => {
    const todoPage = new TodoPage(page);
    await todoPage.open();
    await use(todoPage);
  },
});
export { expect };
```

ثم يستورد الاختبار `test` من هذا الملف بدلا من `@playwright/test`: `import { test, expect } from './fixtures';`.

### 4.4 المصادقة مرة واحدة وإعادة استخدامها

سجل الدخول مرة واحدة في *مشروع إعداد* (setup project) واحفظ الحالة. يعلن ملف التهيئة في التوثيق عن مشروع الإعداد مع `testMatch` للملفات `*.setup.ts`؛ وتعلن مشاريع المتصفحات `dependencies: ['setup']` وتستخدم `storageState: 'playwright/.auth/user.json'`، فتبدأ الاختبارات وهي مصادق عليها [KB#135]. ولمجموعة واحدة فقط استدع `test.use({ storageState: ... })` داخل `test.describe` [KB#136]. أضف `playwright/.auth` إلى `.gitignore`: فهو يحمل ملفات تعريف ارتباط حية للجلسة. يسجل المثال الدخول إلى العرض العام `https://the-internet.herokuapp.com/login` (وهو ينشر مستخدمه التجريبي `tomsmith` وكلمة مروره في صفحة الدخول)، وتمرر كلمة المرور عبر متغير بيئة كي لا تضع مجموعاتك الخاصة كلمة مرور ثابتة في الشيفرة.

```ts
// playwright.auth.config.ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: 'tests-auth',
  use: { baseURL: 'https://the-internet.herokuapp.com' },
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    { name: 'chromium',
      use: { ...devices['Desktop Chrome'], storageState: 'playwright/.auth/user.json' },
      dependencies: ['setup'] },
  ],
});
```

```ts
// tests-auth/auth.setup.ts
import { test as setup, expect } from '@playwright/test';

const authFile = 'playwright/.auth/user.json';

setup('authenticate', async ({ page }) => {
  await page.goto('/login');
  await page.getByLabel('Username').fill('tomsmith');
  await page.getByLabel('Password').fill(process.env.DEMO_PASSWORD ?? '');
  await page.getByRole('button', { name: 'Login' }).click();
  await expect(page.getByText('You logged into a secure area!')).toBeVisible();
  await page.context().storageState({ path: authFile });
});
```

```ts
// tests-auth/secure.spec.ts
import { test, expect } from '@playwright/test';

test('the saved login opens the secure area directly', async ({ page }) => {
  await page.goto('/secure');
  await expect(page.getByRole('heading', { name: 'Secure Area', exact: true })).toBeVisible();
});
```

لاحظ `exact: true`: فبدونه طابق محدد الدور عنوانين في تلك الصفحة، ويرفض Playwright التنفيذ على محدد ملتبس (ما يسمى «strict mode violation»).

### 4.5 اختبار API بالتجهيزة `request`

تحترم التجهيزة المدمجة `request` خيارات التهيئة مثل `baseURL` و`extraHTTPHeaders` [KB#134]. استخدمها لإنشاء بيانات الاختبار بسرعة ثم التحقق منها في الواجهة، وهذا أسرع بكثير من النقر عبر نموذج. يرسل المثال طلب POST إلى واجهة API وهمية عامة (`jsonplaceholder.typicode.com`) تعيد ما ترسله ولا تخزن شيئا.

```ts
import { test, expect } from '@playwright/test';

test.use({ baseURL: 'https://jsonplaceholder.typicode.com' });

test('POST /posts echoes what we send', async ({ request }) => {
  const res = await request.post('/posts', { data: { title: 'buy milk', userId: 1 } });
  expect(res.status()).toBe(201);
  const body = await res.json();
  expect(body.title).toBe('buy milk');
});
```

### 4.6 التوازي والمهلات وإعادة المحاولة

تعمل ملفات الاختبار بالتوازي افتراضيا؛ وتعمل الاختبارات داخل الملف الواحد بالترتيب في العامل (worker) نفسه ما لم يضبط `fullyParallel` [KB#115]، أو يستخدم `test.describe.configure({ mode: 'parallel' })` [KB#137]. يقبل الخيار `--workers` في سطر الأوامر عددا أو نسبة من أنوية المعالج المنطقية، ويشغل 1 عاملا واحدا، والقيمة الافتراضية 50% [KB#116]؛ ويقبل خيار ملف التهيئة أيضا نسبة مثل `'50%'` [KB#112]. ولتعطيل التوازي حدد العمال بواحد [KB#1125]. والمهلة الافتراضية للاختبار الواحد 30 ثانية، وتشمل الزمن المستغرق في التجهيزات وخطافات `beforeEach` [KB#120]؛ والمهلة الكلية افتراضيا غير محدودة [KB#138]، فاضبط `globalTimeout` في CI شبكة أمان.

### 4.7 تقسيم التشغيل (Sharding)

لتقسيم مجموعة إلى أربعة أجزاء يشغل كل منها ربع الاختبارات، شغل `npx playwright test --shard=1/4` حتى `--shard=4/4`؛ ويمكن تشغيل الأجزاء بالتوازي على مهام مختلفة [KB#121]. والصيغة `current/all` والترقيم يبدأ من 1 [KB#1126]. استخدمه عندما يتجاوز التشغيل الكامل الميزانية الزمنية لخط الإنتاج الآلي.

### 4.8 مولدات التقارير

القيمة الافتراضية للخيار `--reporter` هي `list` محليا و`dot` في CI [KB#119]؛ وتوثق صفحة مولدات التقارير مولدات Line وDot وHTML وBlob وJSON وJUnit وملاحظات GitHub Actions [KB#1129]. ويمكن الجمع بين مولدات التقارير في ملف التهيئة [KB#130]:

```ts
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: 'tests',
  use: { baseURL: 'https://demo.playwright.dev/todomvc/' },
  reporter: [['list'], ['junit', { outputFile: 'results/junit.xml' }], ['html', { open: 'never' }]],
});
```

JUnit XML هو ما تستورده Jira/Xray وAzure DevOps (انظر القسم 6).

## 5. أفضل الممارسات

1. **حدد العناصر بالدور والتسمية لا بمسارات CSS.** يصمد `getByRole('button', { name: 'Sign in' })` أمام إعادة تصميم الواجهة؛ أما `div:nth-child(3) > button` فلا [KB#124].
2. **لا تستخدم `waitForTimeout` أبدا.** اعتمد على الانتظار التلقائي والتحققات الموجهة للويب [KB#125][KB#126]. النوم الثابت بطيء حين يكون التطبيق سريعا وغير مستقر حين يكون بطيئا.
3. **أبق الاختبارات مستقلة.** ينشئ كل اختبار ما يحتاجه (مثلا عبر التجهيزة `request` [KB#134]) ولا يعتمد على بقايا اختبار آخر. والاستقلال هو ما يتيح تشغيل الملفات بالتوازي [KB#115].
4. **سجل الدخول مرة واحدة** بمشروع إعداد و`storageState` [KB#135]، لا في كل اختبار.
5. **استخدم `forbidOnly` في CI** كي يفشل خط الإنتاج الآلي حين يبقى `test.only` بدلا من أن يتخطى المجموعة بصمت.
6. **إعادة المحاولة أداة تشخيص لا علاج.** استخدم قيمة التوثيق لإعادة المحاولة في CI [KB#1124] مع `trace: 'on-first-retry'` [KB#122]، وعامل كل اختبار احتاج إلى إعادة محاولة بوصفه تقرير عيب في الاختبار أو في المنتج. ويميز التقرير مثل هذه الاختبارات بأنها غير مستقرة (flaky).
7. **هدف تحقق واحد لكل اختبار، وتحققات لينة لفحص الحقول** [KB#127].
8. **الأسرار من متغيرات البيئة** لا من المستودع أبدا. أضف `playwright/.auth` و`test-results/` إلى `.gitignore`.
9. **ثبت الإصدارات.** اقفل `@playwright/test` في `package-lock.json` واستخدم وسم الحاوية المطابق [KB#132] كي لا يغير تحديث المتصفح النتائج يوم ثلاثاء.
10. **اختبر ما تتحكم فيه.** وجه المجموعات إلى بيئتك أنت أو إلى بديل؛ فالعروض العامة في هذه الصفحة للتعلم، وقد يغيرها طرف ثالث أو يوقفها دون إنذار.

## 6. التكامل

**GitHub Actions.** يسحب سير العمل في التوثيق الشيفرة ويعد Node (`lts/*`) وينفذ `npm ci` وينزل المتصفحات بالخيار `--with-deps` ويشغل الاختبارات ويرفع `playwright-report/` لمدة 30 يوما [KB#131]. ويثبت مثال التوثيق `checkout@v6` و`setup-node@v6` و`upload-artifact@v5`؛ ويعرض README الخاص بإجراء upload-artifact حاليا إصدارا رئيسيا أحدث [KB#955]؛ فراجع README الإجراءين الآخرين قبل النسخ.

```yaml
name: e2e
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-node@v6
        with:
          node-version: lts/*
      - run: npm ci
      - run: npx playwright install --with-deps
      - run: npx playwright test
        env:
          DEMO_PASSWORD: ${{ secrets.DEMO_PASSWORD }}
      - uses: actions/upload-artifact@v5
        if: ${{ !cancelled() }}
        with:
          name: playwright-report
          path: playwright-report/
          retention-days: 30
```

**تقسيم التشغيل في CI.** أضف `matrix: shard: [1, 2, 3, 4]` وشغل `npx playwright test --shard=${{ matrix.shard }}/4` [KB#121]. ينتج كل جزء تقريره الخاص؛ ومولد التقارير `blob` موجود لدمجها [KB#1129] إذا احتجت إلى تقرير واحد.

**Jira / Azure DevOps.** أصدر JUnit بمولد التقارير المذكور في 4.8 واستورده: تقبل Xray Cloud نتائج JUnit عبر واجهة الاستيراد الخاصة بها، وتنشرها Azure Pipelines بالمهمة `PublishTestResults@2` (انظر صفحتي Jira وAzure DevOps). وسم الاختبارات بمفتاح التذكرة، مثل `test('PROJ-231 completed todo leaves the Active filter', ...)`، كي ترتبط النتائج بالمتطلب.

**التقارير.** يفتح الأمر `npx playwright show-report` تقرير HTML [KB#129]؛ وفي CI ارفعه ناتجا (artifact).

## 7. المآزق الشائعة وكيف تتجنبها

| المأزق | سبب حدوثه | كيف تتجنبه | علامة الإنذار المبكر |
|---|---|---|---|
| تنجح الاختبارات محليا وتفشل في CI | إصدارات Node أو المتصفح مختلفة، أو جهاز أبطأ، أو عمال متوازون يتشاركون البيانات | صورة الحاوية نفسها [KB#132]، وعامل واحد أثناء التنقيح [KB#1125]، وبيانات اختبار فريدة لكل اختبار | إخفاقات في الأجزاء أو CI فقط، وتزول بإعادة التشغيل |
| نوم ثابت (`waitForTimeout`) | ينسخ المختبر التوقيت اليدوي | تحققات موجهة للويب [KB#126] | يزداد زمن المجموعة خطيا مع عدد الاختبارات |
| حالة الدخول المشتركة تتعدل بفعل الاختبارات | استخدم `storageState` واحد لاختبارات تغير الحساب | `test.use` لكل مجموعة [KB#136] أو مستخدم منفصل لكل مشروع | إخفاقات تعتمد على الترتيب |
| محددات CSS/XPath هشة | سجلها codegen ولم تنظف | محددات الدور والتسمية [KB#124]؛ ومعرفات اختبار متفق عليها مع المطورين | إخفاقات كثيرة بعد إعادة هيكلة الواجهة الأمامية |
| محدد يطابق عنصرين | اسم فضفاض مثل `Secure Area` يطابق أيضا جملة تحتويه | محدد أضيق، أو `exact: true` | يقول الخطأ «strict mode violation ... resolved to 2 elements» |
| إيداع `test.only` | بقايا تنقيح | `forbidOnly` في CI | تشغيل «أخضر» لاختبار واحد فقط |
| إعادة المحاولة تخفي عدم الاستقرار | ترفع الفرق `retries` حتى يتحول الأحمر إلى أخضر | راجع قائمة الاختبارات غير المستقرة أسبوعيا؛ والتزم بقيمة التوثيق في CI [KB#1124] | يرتفع عدد «flaky» في التقرير |
| قراءة القيم مرة واحدة ثم التحقق لاحقا | `expect(await el.textContent())` لا يعيد المحاولة | `await expect(el).toHaveText(...)` [KB#126] | إخفاقات متقطعة بعد التنقل مباشرة |
| إيداع الأسرار أو `.auth` | الراحة | `.gitignore` وأسرار CI | يبلغ فحص أمني عن ملفات تعريف ارتباط في المستودع |
| الوثوق ببيانات Node 20 الوصفية | تسمح بها `engines` في npm ولا يسمح بها التوثيق [KB#97][KB#104] | شغل على إصدار Node مذكور في التوثيق | تحذيرات تثبيت أو أخطاء تشغيل غريبة |

## 8. ملاحظات المرشد

**تعلم أولا (الأسبوع 1):** نفذ `npm init playwright@latest`، ثم أعد كتابة الاختبار النموذجي على العرض TodoMVC. تعلم المحددات الأربعة التي ستستخدمها أكثر من غيرها (`getByRole` و`getByLabel` و`getByText` و`getByTestId`) و`expect(...).toBeVisible/toHaveText`. أجل التجهيزات وتقسيم التشغيل حتى يصبح عندك 20 اختبارا.

**تدرب هذا الأسبوع:** اليوم 1 ثبت الأداة وشغل `--ui`. اليوم 2 نفذ المهمتين 1 و2 من القسم 10. اليوم 3 أضف اختبارا ينشئ البيانات عبر التجهيزة `request`. اليوم 4 نفذ المهمة 3، ثم اكسر محددا عمدا وابحث عنه بعارض الأثر [KB#122]. اليوم 5 ضع المجموعة في GitHub Actions ونزل التقرير.

**خطأ يقع فيه المبتدئون:** التسجيل باستخدام codegen وإيداع الناتج. تستخدم الشيفرة المولدة أي محدد كان في المتناول وليس فيها تحققات ذات معنى. اعتبرها مسودة.

**جد العيب.** يسلمك زميل هذا الاختبار ويقول إنه غير مستقر: `await page.click('.new-todo'); await page.waitForTimeout(2000); expect(await page.locator('.todo-list li').count()).toBe(1);`. سم ثلاث مشكلات وأعد كتابته. الجواب الجيد يرفض النوم الثابت والقراءة لمرة واحدة ومسار CSS، ويستخدم محدد دور أو نص بديل مع تحقق موجه للويب [KB#126].

**كيف تظهر المهارة في العمل:** أحضر طلب سحب يضيف اختبارا مستقرا واحدا لعيب أفلت في السبرنت (sprint) الماضي، مع أثر مرفق من تشغيل فاشل عمدا ومن تشغيل أخضر. واطلب من المطورين الاتفاق على أسماء `data-testid` لعنصري التحكم أو ثلاثة التي تحتاجها أكثر من غيرها.

## 9. دراسة حالة توضيحية

*سيناريو توضيحي، وليس شركة حقيقية.*

**السياق.** فريق من أربعة أشخاص يصدر تطبيق ويب للتجزئة كل أسبوع. والانحدار قائمة تحقق يدوية مدتها 90 دقيقة تنفذ قبل كل إصدار.

**المشكلة.** تتأخر الإصدارات لأن قائمة التحقق تنفذ متأخرة، ووصل عيب في القسائم إلى الإنتاج مرتين.

**ما طبق.** أتمت مهندس ضمان الجودة أعلى عشر رحلات مخاطرة (تسجيل الدخول والبحث والسلة والقسيمة والدفع وإلغاء الطلب) باستخدام Playwright. أنشئت البيانات عبر التجهيزة `request` [KB#134]؛ واستخدم تسجيل الدخول مشروع إعداد مع `storageState` [KB#135]؛ وعملت المجموعة في GitHub Actions مع قيم التوثيق لإعادة المحاولة في CI و`trace: 'on-first-retry'` ورفع تقرير HTML ناتجا (artifact) [KB#131]. وأبقت أربعة أجزاء [KB#121] خط الإنتاج الآلي ضمن حده الزمني.

**النتيجة القابلة للقياس (أرقام السيناريو).** انخفض زمن الانحدار من 90 دقيقة يدويا إلى 12 دقيقة آليا مع كل طلب سحب؛ واكتشفت فئة عيوب القسائم على الفرع قبل الدمج في السبرنتين التاليين. وتتبعت الاختبارات غير المستقرة من قائمة الاختبارات غير المستقرة في التقرير وأصلحت خلال الأسبوع.

**الدرس.** أتمت بحسب المخاطرة لا بحسب عدد الصفحات؛ وأبق المجموعة الأولى صغيرة ومستقلة وظاهرة في طلب السحب.

## 10. افعلها بنفسك

ثلاث مهام على `https://demo.playwright.dev/todomvc/`. اعمل في مشروع مبني من القسمين 2 و3 (وعنوان `baseURL` فيه هو عنوان العرض). لكل مهمة اختبار إنجاز واحد: شغل الأمر؛ ويجب أن يطبع ما هو متوقع. ولا تعطى خطوات.

### المهمة 1: أضف مهمة وتحقق من العداد

اكتب `tests/task1.spec.ts`: افتح التطبيق، وأضف المهمة "task one"، وتحقق من أن القائمة تعرضها وأن العداد يقرأ "1 item left".

يتم الإنجاز عندما:

```bash
npx playwright test tests/task1.spec.ts --reporter=list
```

المتوقع: يحتوي الخرج على `1 passed` ويكون رمز الخروج 0.

### المهمة 2: أكمل مهمة وجرب المرشح

اكتب `tests/task2.spec.ts`: أضف المهمتين "write" و"ship"، وعلم "ship" وحدها، وافتح مرشح Completed وتحقق من أن عنصرا واحدا بالضبط معروض وأنه "ship".

يتم الإنجاز عندما:

```bash
npx playwright test tests/task2.spec.ts --reporter=list
```

المتوقع: يحتوي الخرج على `1 passed` ويكون رمز الخروج 0.

### المهمة 3: اجعل اختبارا يفشل واقرأ الفشل

اكتب `tests/task3.spec.ts`: أضف مهمة واحدة، ثم تحقق من وجود عنصرين. يجب أن يفشل الاختبار، ويجب أن يذكر الفشل الرقمين.

يتم الإنجاز عندما:

```bash
npx playwright test tests/task3.spec.ts --reporter=list
```

المتوقع: يحتوي الخرج على `Expected: 2` و`Received: 1` و`1 failed`، ويكون رمز الخروج 1.

## 11. اختبر نفسك

ثلاثة أسئلة في `practice-ar/playwright.md` تختبر المهام: Q-playwright-01 (الهدف TASK-1) وQ-playwright-02 (الهدف TASK-2) وQ-playwright-03 (الهدف TASK-3). وسبعة أسئلة أخرى في البنك نفسه تغطي الأقسام 3 إلى 6. أجب عنها دون النظر إلى المراجع؛ والمفتاح والأسباب في `practice-ar/playwright.key.md`.

## 12. المصادر

1. npm registry: @playwright/test latest — https://registry.npmjs.org/@playwright/test/latest — تاريخ الاسترجاع 2026-10-16 — [KB#92][KB#94][KB#97]
2. playwright docs: Introduction — https://playwright.dev/docs/intro — تاريخ الاسترجاع 2026-10-16 — [KB#99][KB#101][KB#104][KB#106][KB#108]
3. playwright docs: Test configuration — https://playwright.dev/docs/test-configuration — تاريخ الاسترجاع 2026-10-16 — [KB#111][KB#112][KB#1124]
4. playwright docs: Command line — https://playwright.dev/docs/test-cli — تاريخ الاسترجاع 2026-10-16 — [KB#113][KB#114][KB#116][KB#117][KB#118][KB#119][KB#138][KB#1126][KB#1127]
5. playwright docs: Parallelism — https://playwright.dev/docs/test-parallel — تاريخ الاسترجاع 2026-10-16 — [KB#115][KB#137][KB#1125]
6. playwright docs: Timeouts — https://playwright.dev/docs/test-timeouts — تاريخ الاسترجاع 2026-10-16 — [KB#120][KB#1128]
7. playwright docs: Sharding — https://playwright.dev/docs/test-sharding — تاريخ الاسترجاع 2026-10-16 — [KB#121]
8. playwright docs: Trace viewer — https://playwright.dev/docs/trace-viewer — تاريخ الاسترجاع 2026-10-16 — [KB#122]
9. playwright docs: Codegen — https://playwright.dev/docs/codegen — تاريخ الاسترجاع 2026-10-16 — [KB#123]
10. playwright docs: Locators — https://playwright.dev/docs/locators — تاريخ الاسترجاع 2026-10-16 — [KB#124][KB#125]
11. playwright docs: Assertions — https://playwright.dev/docs/test-assertions — تاريخ الاسترجاع 2026-10-16 — [KB#126][KB#127]
12. playwright docs: UI mode — https://playwright.dev/docs/test-ui-mode — تاريخ الاسترجاع 2026-10-16 — [KB#128]
13. playwright docs: Reporters — https://playwright.dev/docs/test-reporters — تاريخ الاسترجاع 2026-10-16 — [KB#129][KB#130][KB#1129]
14. playwright docs: CI — https://playwright.dev/docs/ci — تاريخ الاسترجاع 2026-10-16 — [KB#131][KB#132][KB#1130]
15. playwright docs: Fixtures — https://playwright.dev/docs/test-fixtures — تاريخ الاسترجاع 2026-10-16 — [KB#133]
16. playwright docs: API testing — https://playwright.dev/docs/api-testing — تاريخ الاسترجاع 2026-10-16 — [KB#134]
17. playwright docs: Authentication — https://playwright.dev/docs/auth — تاريخ الاسترجاع 2026-10-16 — [KB#135][KB#136]
18. actions/upload-artifact README — https://github.com/actions/upload-artifact — تاريخ الاسترجاع 2026-10-15 — [KB#955]

غير مؤكد: القيمة الافتراضية للخيار `workers` في ملف التهيئة؛ فلم يذكرها التوثيق الذي جلب لهذه الصفحة. نقطة التفتيش البحثية: `research/playwright.md`.
