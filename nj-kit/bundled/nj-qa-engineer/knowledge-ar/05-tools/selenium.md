<!-- en-sha: a1f70014ccc48f75965c76dc266f9192b8d40d8b -->
# Selenium WebDriver — 4.51.0

> **الحالة:** حالي — وسم الإصدار `selenium-4.51.0` على GitHub معلم بأنه الأحدث (Latest) وصدر في 09 أكتوبر [KB#339]؛ ورفعت حزمة Python الإصدار 4.51.0 إلى PyPI في 2026-10-09 [KB#343]؛ والترخيص Apache 2.0 [KB#405].
> **المستوى:** أداة (أتمتة اختبار المتصفح) · **آخر مراجعة:** 2026-10-16 مقابل توثيق selenium.dev وإصدارات GitHub وPyPI؛ وقد شغلت شيفرة Python في هذه الصفحة في ذلك التاريخ (`samples/RESULTS.md`)

## 1. ما هي ومتى تستخدمها

يتحكم Selenium WebDriver في متصفح حقيقي من الشيفرة. يرسل اختبارك أوامر (افتح صفحة، ابحث عن عنصر، انقر، اقرأ نصا) إلى *مشغل* (driver) مثل ChromeDriver أو GeckoDriver أو EdgeDriver، فيتحكم هذا المشغل في المتصفح. WebDriver توصية صادرة عن W3C [KB#335]، ولذلك تنفذ كل المتصفحات الرئيسية البروتوكول نفسه. تتوفر ارتباطات (bindings) للغات Java وPython وC# وJavaScript وRuby؛ وتستخدم هذه الصفحة Python وJava.

**استخدم Selenium عندما** يكتب الفريق اختبارات بلغة Java أو C# أو Python أصلا؛ أو عندما عليك الاختبار على تركيبات كثيرة من المتصفحات وأنظمة التشغيل عبر Selenium Grid؛ أو عندما تملك الشركة أصلا منظومة Selenium قائمة. اختر Playwright أو Cypress لمجموعة اختبارات جديدة كليا بلغة JavaScript/TypeScript حين يهمك الانتظار التلقائي والأدوات المدمجة أكثر من اختيار اللغة (انظر صفحتيهما).

| | Selenium | Playwright | Cypress |
|---|---|---|---|
| اللغات | Java وPython وC# وJS وRuby | TS/JS (قاعدة المعرفة هذه) | JS/TS |
| الانتظار | تكتب أنت الانتظارات (انظر الانتظارات أدناه) | تلقائي | إعادة محاولة تلقائية |
| التوسع | Selenium Grid [KB#394] | تقسيم التشغيل (sharding) مدمج | تشغيل متواز عبر Cypress Cloud |
| الأدوات المدمجة | قليلة: أداة التشغيل من اختيارك (pytest وJUnit وTestNG) | أداة تشغيل وتقارير وأثر تنفيذ (trace) | أداة تشغيل وStudio |

يمنحك Selenium مشغل المتصفح ولا شيء غيره: التحقق (assertions) وتشغيل الاختبارات وإعداد التقارير والبيانات كلها من اختيارك. وهذه الحرية هي نفسها كلفته.

## 2. الإعداد

**الإصدار الذي فحص:** Selenium 4.51.0؛ وحزمة Python على PyPI هي 4.51.0 رفعت في 2026-10-09 وتتطلب Python 3.10 أو أحدث [KB#343]؛ ووسم الإصدار على GitHub معلم بأنه الأحدث (Latest) [KB#339].

**Python (نظام Windows).** الأمر الرسمي هو `pip install selenium` [KB#352]. وفي أسلوب قاعدة المعرفة هذه نستخدم uv بدلا منه:

```bash
uv init selenium-demo && cd selenium-demo
uv add selenium pytest
```

يثبت `uv add` حزمة PyPI نفسها، ولذلك ينطبق التوثيق الرسمي كما هو.

**Java.** صرح بالاعتماد في الملف `pom.xml` لأداة Maven، أو بسطر `testImplementation` في `build.gradle` لأداة Gradle [KB#348]:

```xml
<properties>
  <selenium.version>4.51.0</selenium.version>
</properties>
<dependency>
  <groupId>org.seleniumhq.selenium</groupId>
  <artifactId>selenium-java</artifactId>
  <version>${selenium.version}</version>
</dependency>
```

الحد الأدنى لإصدار Java المطلوب لإصدار العميل هذا غير مذكور في الصفحة التي جلبت (غير مؤكد). أما ملف jar الخاص بخادم Grid فيتطلب Java 11 أو أحدث [KB#397].

**المشغلات (drivers): Selenium Manager.** يأتي Selenium Manager مع كل إصدار ويعمل كحل احتياطي فقط، عندما لا يوفر مشغل [KB#356]. وهو يدير المتصفحات أيضا: Chrome منذ Selenium 4.11.0 وFirefox منذ 4.12.0 وEdge منذ 4.14.0 [KB#360]. وفي نظام Windows لا يمكنه تثبيت Edge تلقائيا إلا بصلاحيات المسؤول [KB#364]. ويخزن المشغلات التي نزلها في المسار `~/.cache/selenium` [KB#373]. **ملاحظة للبيئات المؤسسية:** إحصاءات الاستخدام مجهولة الهوية في Selenium Manager مفعلة افتراضيا؛ عطلها بضبط متغير البيئة `SE_AVOID_STATS=true` [KB#368].

```powershell
setx SE_AVOID_STATS true
```

**التكامل المستمر (CI).** استخدم منفذ تشغيل (runner) على Linux يتوفر عليه Chrome، وشغل الاختبار بلا واجهة (headless) بخيار Chrome `--headless=new` [KB#403] (خيارا التشغيل بلا واجهة في Firefox وEdge: غير مؤكد من الصفحات التي جلبت).

## 3. دليل خطوة بخطوة

**الهدف:** "السكربت الأول" الرسمي على نموذج Selenium التجريبي، ثم التدفق نفسه كاختبار pytest مع انتظار سليم. يصف الدليل الرسمي ثمانية مكونات أساسية للسكربت، منها: بدء جلسة، والانتقال إلى صفحة، وطلب معلومات المتصفح، وتحديد استراتيجية انتظار، وإيجاد عنصر وتنفيذ إجراء عليه [KB#377].

**الخطوة 1. شغل السكربت الأول الرسمي** (من دليل البدء في Selenium):

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

title = driver.title

driver.implicitly_wait(0.5)

text_box = driver.find_element(by=By.NAME, value="my-text")
submit_button = driver.find_element(by=By.CSS_SELECTOR, value="button")

text_box.send_keys("Selenium")
submit_button.click()

message = driver.find_element(by=By.ID, value="message")
text = message.text

driver.quit()
```

يبدأ `webdriver.Chrome()` جلسة؛ وعندما لا يوجد مشغل في `PATH` يجلب Selenium Manager واحدا [KB#356]. ينهي `driver.quit()` الجلسة ويجب أن يعمل دائما، وإلا بقيت عمليات المتصفح معلقة.

**الخطوة 2. حوله إلى اختبار.** أنشئ الملف `tests/conftest.py` وفيه تجهيزة المشغل، كي يحصل كل ملف اختبار على متصفح جديد:

```python
import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")   # default headless window is ~780x580: the Submit click is then intercepted
    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()                                        # always runs, even if the test fails
```

الوسيط `--headless=new` هو خيار Chrome للتشغيل بلا واجهة [KB#403]. ثم أنشئ الملف `tests/test_form.py`:

```python
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_submit_form_shows_message(driver):
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    driver.find_element(By.NAME, "my-text").send_keys("Selenium")
    driver.find_element(By.CSS_SELECTOR, "button").click()

    message = WebDriverWait(driver, timeout=5).until(
        EC.visibility_of_element_located((By.ID, "message"))
    )
    assert message.text == "Received!"
```

الشروط المتوقعة (Expected Conditions) مدعومة في Java وPython وJavaScript [KB#387]. أما نص الرسالة المتوقع `Received!` فهو ما عرضته الصفحة التجريبية في تاريخ التشغيل، وليس جزءا من قاعدة المعرفة، فأعد التحقق منه إذا تغيرت الصفحة.

**الخطوة 3. شغله.**

```bash
uv run pytest tests/test_form.py -q
```

**الخطوة 4. الاختبار نفسه في Java (JUnit 5).**

```java
import org.junit.jupiter.api.*;
import org.openqa.selenium.*;
import org.openqa.selenium.chrome.*;
import org.openqa.selenium.support.ui.*;
import java.time.Duration;

class FormTest {
    WebDriver driver;

    @BeforeEach void start() {
        ChromeOptions o = new ChromeOptions();
        o.addArguments("--headless=new");
        o.addArguments("--window-size=1920,1080");   // default headless window is small: the Submit click is intercepted
        driver = new ChromeDriver(o);
    }

    @AfterEach void stop() { driver.quit(); }

    @Test void submitShowsMessage() {
        driver.get("https://www.selenium.dev/selenium/web/web-form.html");
        driver.findElement(By.name("my-text")).sendKeys("Selenium");
        driver.findElement(By.cssSelector("button")).click();
        WebElement msg = new WebDriverWait(driver, Duration.ofSeconds(5))
            .until(ExpectedConditions.visibilityOfElementLocated(By.id("message")));
        Assertions.assertEquals("Received!", msg.getText());
    }
}
```

## 4. الميزات الأساسية مع أمثلة

### 4.1 محددات العناصر (Locators)
يدعم Selenium استراتيجيات المحددات التالية: id وname وclass name ومحدد CSS ونص الرابط (link text) ونص الرابط الجزئي (partial link text) واسم الوسم (tag name) وxpath [KB#390]. ترتيب التفضيل: `id`، ثم `name` ثابت، ثم CSS، ثم XPath فقط عندما تحتاج إلى الصعود في الشجرة. تجنب مسارات XPath المطلقة الطويلة مثل `/html/body/div[2]/...`.

```python
driver.get("https://www.selenium.dev/selenium/web/web-form.html")
driver.find_element(By.ID, "my-text-id")
driver.find_element(By.NAME, "my-password")
driver.find_element(By.CSS_SELECTOR, "input[type='checkbox'][name='my-check']")
driver.find_element(By.XPATH, "//label[contains(., 'Textarea')]/textarea")
```

تجد الأسطر الأربعة عناصرها في النموذج التجريبي الوارد في القسم 3: معرف id، واسم name، ومحدد CSS، ومسار XPath ينتقل من تسمية إلى حقلها.

**المحددات النسبية (Selenium 4)** هي `above` و`below` و`toLeftOf` و`toRightOf` و`near`؛ ويطابق `near` العناصر التي تبعد 50px على الأكثر عن محدد المرجع [KB#392]:

```python
from selenium.webdriver.support.relative_locator import locate_with
email_above_password = locate_with(By.TAG_NAME, "input").above({By.ID: "password"})
password_below_email = locate_with(By.TAG_NAME, "input").below({By.ID: "email"})
email_near_label = locate_with(By.TAG_NAME, "input").near({By.ID: "lbl-email"})
```

استخدمها عندما لا يملك العنصر id ولا معرف اختبار (test id) لكن تربطه علاقة بصرية ثابتة بعنصر آخر؛ فهي تنكسر عند تغير التخطيط.

### 4.2 الانتظارات (المصدر الأول للاختبارات غير المستقرة)
القيمة الافتراضية للانتظار الضمني هي 0، وبعد ضبطه ينطبق على كل استدعاء لتحديد موقع عنصر طوال الجلسة [KB#380]. أما الانتظار الصريح فيفحص شرطا بشكل متكرر حتى انتهاء المهلة؛ وافتراضيا ينتظر الصنف Wait وجود العنصر المحدد [KB#385]:

```python
from selenium.webdriver.support.wait import WebDriverWait

wait = WebDriverWait(driver, timeout=2)
wait.until(lambda _ : revealed.is_displayed())
```

**لا تخلط بين الانتظار الضمني والصريح:** يحذر التوثيق من أن ذلك قد يسبب أزمنة انتظار غير متوقعة [KB#382]. اختر الانتظارات الصريحة واترك الضمني عند 0. ولا تستخدم `time.sleep` أبدا أداة مزامنة.

### 4.3 نموذج كائن الصفحة (Page Object Model)
نموذج كائن الصفحة نمط تصميم يحسن صيانة الاختبارات ويقلل تكرار الشيفرة بتمثيل الصفحات ككائنات [KB#408].

```python
class WebFormPage:
    URL = "https://www.selenium.dev/selenium/web/web-form.html"

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)
        return self

    def fill_text(self, text):
        self.driver.find_element(By.NAME, "my-text").send_keys(text)
        return self

    def submit(self):
        self.driver.find_element(By.CSS_SELECTOR, "button").click()

    def message(self):
        return WebDriverWait(self.driver, timeout=5).until(
            EC.visibility_of_element_located((By.ID, "message"))
        ).text


def test_submit(driver):
    page = WebFormPage(driver).open().fill_text("Selenium")
    page.submit()
    assert page.message() == "Received!"
```

(الاستيرادات هي نفسها في `tests/test_form.py`.) في هذا المثال المختصر يعيد كائن الصفحة نص الرسالة، ويجري الاختبار التحقق. القاعدة: كائنات الصفحة تحتوي المحددات والإجراءات، والاختبارات تحتوي التحقق.

### 4.4 Selenium Grid
يشغل الوضع المستقل (Standalone) الشبكة كلها في عملية واحدة ويستمع افتراضيا على `http://localhost:4444` [KB#394]:

```shell
java -jar selenium-server-<version>.jar standalone
```

يبدأ وضع المحور والعقدة (Hub and Node) المحور بالأمر الفرعي `hub` وكل عقدة بالأمر الفرعي `node`؛ وتحتاج العقد الإضافية على الجهاز نفسه إلى قيم `--port` مختلفة مثل 5555 [KB#395]. ويجب كشف منفذي ناقل الأحداث (Event Bus) 4442 و4443 كي تسجل العقدة نفسها لدى المحور [KB#396]:

```shell
java -jar selenium-server-<version>.jar hub
java -jar selenium-server-<version>.jar node
java -jar selenium-server-<version>.jar node --port 5555
```

في Grid يكون الموجه (Router) نقطة الدخول: تذهب طلبات الجلسات الجديدة إلى طابور الجلسات الجديدة (New Session Queue)، وتوجه طلبات الجلسات القائمة إلى العقدة عبر خريطة الجلسات (Session Map) [KB#398]. ويتطلب خادم Grid الإصدار Java 11 أو أحدث [KB#397]. وللاستفادة منه، أنشئ مشغلا من النوع `webdriver.Remote(command_executor="http://localhost:4444", options=options)` بدلا من مشغل محلي.

### 4.5 Selenium IDE
Selenium IDE تطبيق مستقل يسجل إجراءات المستخدم في المتصفح ويعيد تشغيلها، ويتوفر لأنظمة Windows وmacOS وLinux من إصدارات GitHub [KB#399]. استخدمه للاستكشاف أو لتسليم إعادة إنتاج عيب إلى المطور؛ ولا تبن مجموعة اختبارات من التسجيلات.

### 4.6 BiDi وCDP
WebDriver BiDi هو معيار W3C للبروتوكول ثنائي الاتجاه، أنشأه مشروع Selenium مع موردي المتصفحات، ويوصف بأنه البديل العابر للمتصفحات لبروتوكول Chrome DevTools [KB#400]. في Python فعله بالسطر `options.enable_bidi = True` [KB#401]. أما بروتوكول Chrome DevTools فلم يصمم للاختبار وليست له واجهة برمجة مستقرة، ولذلك تعتمد وظائفه على إصدار المتصفح [KB#402]؛ فضل BiDi في الشيفرة الجديدة.

### 4.7 التشغيل بلا واجهة (Headless)
يقبل Chrome الوسيط `--headless=new` [KB#403] (انظر القسم 3).

## 5. أفضل الممارسات

1. **انتظارات صريحة فقط،** والضمني عند 0 [KB#380][KB#382].
2. **مشغل واحد لكل اختبار (أو لكل عامل)،** ينشأ في تجهيزة (fixture) وينهى دائما.
3. **كائنات الصفحة (Page Objects)** لكل صفحة فيها أكثر من اختبارين [KB#408].
4. **اتفق مع المطورين على معرفات الاختبار** (`data-testid`) وحدد العناصر بها أولا؛ ثم ارجع إلى id وname وCSS [KB#390].
5. **أبق الاختبارات مستقلة؛** أنشئ البيانات عبر واجهة API، لا بالنقر.
6. **شغل الاختبارات بالتوازي** باستخدام pytest-xdist أو التوازي في TestNG/JUnit، مع Grid عندما يتطلب الحجم ذلك [KB#394].
7. **التقط لقطة شاشة ومصدر الصفحة عند الفشل** (`driver.save_screenshot`) كي يمكن تشخيص فشل CI.
8. **ثبت الإصدارات** (`selenium==4.51.0` في ملف القفل) ووثق إصدار المتصفح في CI.
9. **عطل إحصاءات Selenium Manager** في البيئات المؤسسية [KB#368].
10. **اختبر ما تتحكم فيه.** النموذج التجريبي في selenium.dev للتعلم؛ ويمكن لطرف ثالث تغييره أو إزالته دون إنذار. وجه المجموعات الحقيقية إلى بيئتك أنت.

## 6. التكامل

**التكامل المستمر (GitHub Actions).**

```yaml
name: selenium
on: [push, pull_request]
jobs:
  ui:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v6
      - run: uv sync
      - run: uv run pytest -q --junitxml=results/junit.xml
        env:
          SE_AVOID_STATS: "true"
      - uses: actions/upload-artifact@v7
        if: ${{ !cancelled() }}
        with:
          name: results
          path: results/
```

تتبع إصدارات الإجراءات (actions) ملفات README الخاصة بها (انظر صفحة GitHub Actions [KB#955])؛ أما `astral-sh/setup-uv` فلا تغطيه مصادر قاعدة المعرفة هذه، فتأكد من إصداره الحالي قبل النسخ. وتتضمن منفذات Linux المستضافة عادة Chrome، ويمكن أن يستخدمه Selenium Manager (غير مؤكد من الصفحات التي جلبت).

**Jira / Azure DevOps.** يستورد ناتج `--junitxml` في pytest إلى Xray (انظر صفحة Jira) وينشر بالمهمة `PublishTestResults@2` في Azure Pipelines (انظر صفحة Azure DevOps).

**التقارير.** ناتج JUnit XML مع لقطات الشاشة عند الفشل؛ واستخدم Allure أو pytest-html إذا أردت تقرير HTML (أدوات طرف ثالث، ولا تغطيها هذه الصفحة).

## 7. المآزق الشائعة وكيف تتجنبها

| المأزق | سبب حدوثه | كيف تتجنبه | علامة الإنذار المبكر |
|---|---|---|---|
| `NoSuchElementException` مباشرة بعد النقر | العنصر لم يعرض بعد؛ ولا يوجد انتظار | انتظار صريح على العنصر التالي [KB#385] | ينجح عند إعادة التشغيل |
| مهلات عشوائية بعد إضافة `implicitly_wait` | الخلط بين الانتظار الضمني والصريح [KB#382] | الضمني = 0 [KB#380] | أزمنة انتظار أطول من المهلة التي ضبطتها |
| عمليات متصفح يتيمة | غياب `quit()` في مسارات الفشل | تجهيزة (fixture) تستخدم `yield` مع `quit()` | جهاز CI بطيء وعمليات chrome.exe كثيرة |
| عدم تطابق المشغل مع المتصفح | تنزيل المشغل يدويا | دع Selenium Manager يتولى الأمر [KB#356][KB#360] | `SessionNotCreatedException` |
| فشل Selenium Manager خلف وسيط (proxy) | لأنه ينزل المشغلات | وفر مشغلا أو اضبط الوسيط؛ واضبط الذاكرة المؤقتة [KB#373] | مهلات عند بدء الجلسة |
| إرسال الإحصاءات من شبكة مؤسسية | مفعلة افتراضيا [KB#368] | `SE_AVOID_STATS=true` | تنبيهات من جدار الحماية |
| استخدام CDP في شيفرة جديدة | يبدو مريحا | استخدم BiDi [KB#400][KB#402] | ينكسر عند ترقية المتصفح |
| `ElementClickInterceptedException` في وضع التشغيل بلا واجهة | نافذة التشغيل بلا واجهة الافتراضية صغيرة وعنصر آخر يغطي الزر | اضبط الوسيط `--window-size=1920,1080` | ينجح بواجهة ويفشل بلا واجهة |
| XPath أو محددات نسبية هشة | تعتمد على التخطيط | معرفات الاختبار؛ وCSS [KB#390][KB#392] | تفشل بعد تغيير تصميم الواجهة |
| تعذر تسجيل عقدة Grid | منفذا ناقل الأحداث محجوبان [KB#396] | افتح المنفذين 4442/4443 | العقدة غائبة عن واجهة Grid |

## 8. ملاحظات المرشد

**تعلم أولا:** شغل السكربت الأول [KB#377]، ثم أعد كتابته كاختبار pytest بتجهيزة وانتظار صريح واحد. افهم لماذا يفشل `find_element` عندما تكون الصفحة بطيئة.

**تدرب هذا الأسبوع:** اليوم 1 ثبت الأداة باستخدام uv وشغل السكربت الأول. اليوم 2 اكتب اختبارات النموذج بنمط كائن الصفحة [KB#408]. اليوم 3 استبدل كل `sleep` بانتظار صريح. اليوم 4 شغل الاختبار بلا واجهة [KB#403] والتقط لقطة شاشة عند الفشل. اليوم 5 شغل Grid مستقلا [KB#394] ووجه اختبارا واحدا إليه.

**خطأ يقع فيه المبتدئون:** إضافة `implicitly_wait(10)` عامة "لإصلاح" عدم الاستقرار، ثم إضافة انتظارات صريحة فوقها [KB#382].

**كيف تظهر المهارة في العمل:** حول مسار انحدار يدويا مؤلما واحدا إلى اختبار يعمل في CI ويرفق لقطة شاشة عند الفشل؛ وأظهر الفرق قبل التحويل وبعده في الزمن لكل تشغيل.

## 9. دراسة حالة توضيحية

*سيناريو توضيحي، وليس شركة حقيقية.*

**السياق.** تطبيق للمكتب الخلفي لشركة تأمين يستخدم على Chrome وEdge؛ وفريق الاختبار يعمل بلغة Java.

**المشكلة.** يختبر تدفق المطالبات المكون من 60 خطوة يدويا في كل إصدار (نحو ساعتين) وينكسر على Edge أكثر مما ينكسر على Chrome.

**ما طبق.** كتب الفريق التدفق باستخدام Selenium 4 مع JUnit 5 وكائنات الصفحة [KB#408] وانتظارات صريحة [KB#382]، وشغله على Selenium Grid بعقدة Chrome وعقدة Edge [KB#395]. وتولى Selenium Manager المشغلات على أجهزة المطورين [KB#356]؛ وعطلت الإحصاءات [KB#368]. ونشر ناتج JUnit XML في CI.

**النتيجة القابلة للقياس (أرقام السيناريو).** اكتمل تشغيل الانحدار في 14 دقيقة بالتوازي على المتصفحين؛ واكتشف عيبان يخصان Edge وحده قبل الإصدار.

**الدرس.** قوة Selenium في مصفوفة المتصفحات؛ والجهد يذهب إلى انتظارات منضبطة وكائنات صفحة.

## 10. افعلها بنفسك

ثلاث مهام على `https://www.selenium.dev/selenium/web/web-form.html`. اعمل في المشروع الوارد في القسم 2، ومعك `tests/conftest.py` من القسم 3 (وهو يوفر تجهيزة `driver`). لكل مهمة اختبار إنجاز واحد: شغل الأمر؛ ويجب أن يطبع ما هو متوقع. لا تعطى خطوات.

### المهمة 1: املأ مربع النص واقرأ التأكيد {#task-1}

اكتب `tests/test_task1.py`: افتح النموذج، واكتب "task one" في حقل النص، واضغط Submit، ثم باستخدام انتظار صريح تحقق من أن الرسالة هي "Received!" وأن عنوان الصفحة يحتوي الآن `my-text=task+one`.

يعد منجزا حين:

```bash
uv run pytest tests/test_task1.py -q
```

المتوقع: يبدأ السطر الأخير بالنص `1 passed` ويكون رمز الخروج 0.

### المهمة 2: اختر من قائمة منسدلة {#task-2}

اكتب `tests/test_task2.py`: افتح النموذج، واختر "Two" في القائمة المنسدلة (الصنف المساعد `Select` من `selenium.webdriver.support.ui` يتحكم في عنصر select)، واضغط Submit، وتحقق من أن عنوان الصفحة يحتوي `my-select=2`. يستطيع `Select` اختيار خيار بنصه المرئي بالدالة `select_by_visible_text` أو بقيمة سمة `value` بالدالة `select_by_value` [KB#2077].

يعد منجزا حين:

```bash
uv run pytest tests/test_task2.py -q
```

المتوقع: يبدأ السطر الأخير بالنص `1 passed` ويكون رمز الخروج 0.

### المهمة 3: اجعل انتظارا ينتهي بمهلة واقرأ الفشل {#task-3}

اكتب `tests/test_task3.py`: افتح النموذج وانتظر حتى 2 ثانية ليصبح العنصر الذي معرفه `does-not-exist` مرئيا. يجب أن يفشل الاختبار، ويجب أن يذكر الفشل اسم الاستثناء.

يعد منجزا حين:

```bash
uv run pytest tests/test_task3.py -q
```

المتوقع: يحتوي الناتج `TimeoutException`، ويبدأ السطر الأخير بالنص `1 failed` ويكون رمز الخروج 1.

## 11. اختبر نفسك

ثلاثة أسئلة في `practice-ar/selenium.md` تختبر المهام: Q-selenium-01 (الهدف TASK-1) وQ-selenium-02 (الهدف TASK-2) وQ-selenium-03 (الهدف TASK-3). وسبعة أسئلة أخرى في البنك نفسه تغطي الأقسام من 2 إلى 4. أجب عنها دون الرجوع إلى المراجع؛ والمفتاح والأسباب في `practice-ar/selenium.key.md`.

## 12. المصادر

1. selenium docs: WebDriver overview — https://www.selenium.dev/documentation/webdriver/ — تاريخ الاسترجاع 2026-10-15 — [KB#335]
2. selenium GitHub release 4.51.0 — https://github.com/SeleniumHQ/selenium/releases/tag/selenium-4.51.0 — تاريخ الاسترجاع 2026-10-15 — [KB#339]
3. pypi selenium JSON API — https://pypi.org/pypi/selenium/json — تاريخ الاسترجاع 2026-10-15 — [KB#343]
4. selenium docs: install library — https://www.selenium.dev/documentation/webdriver/getting_started/install_library/ — تاريخ الاسترجاع 2026-10-15 — [KB#348][KB#352]
5. selenium docs: Selenium Manager — https://www.selenium.dev/documentation/selenium_manager/ — تاريخ الاسترجاع 2026-10-15 — [KB#356][KB#360][KB#364][KB#368][KB#373]
6. selenium docs: first script — https://www.selenium.dev/documentation/webdriver/getting_started/first_script/ — تاريخ الاسترجاع 2026-10-15 — [KB#377]
7. selenium docs: waits — https://www.selenium.dev/documentation/webdriver/waits/ — تاريخ الاسترجاع 2026-10-15 — [KB#380][KB#382][KB#385][KB#387]
8. selenium docs: locators — https://www.selenium.dev/documentation/webdriver/elements/locators/ — تاريخ الاسترجاع 2026-10-15 — [KB#390][KB#392]
9. selenium docs: grid getting started — https://www.selenium.dev/documentation/grid/getting_started/ — تاريخ الاسترجاع 2026-10-15 — [KB#394][KB#395][KB#396][KB#397]
10. selenium docs: grid components — https://www.selenium.dev/documentation/grid/components/ — تاريخ الاسترجاع 2026-10-15 — [KB#398]
11. selenium docs: IDE — https://www.selenium.dev/documentation/ide/ — تاريخ الاسترجاع 2026-10-15 — [KB#399]
12. selenium docs: WebDriver BiDi — https://www.selenium.dev/documentation/webdriver/bidi/ — تاريخ الاسترجاع 2026-10-15 — [KB#400][KB#401]
13. selenium docs: CDP — https://www.selenium.dev/documentation/webdriver/bidi/cdp/ — تاريخ الاسترجاع 2026-10-15 — [KB#402]
14. selenium docs: Chrome browser options — https://www.selenium.dev/documentation/webdriver/browsers/chrome/ — تاريخ الاسترجاع 2026-10-15 — [KB#403]
15. selenium docs: about copyright — https://www.selenium.dev/documentation/about/copyright/ — تاريخ الاسترجاع 2026-10-15 — [KB#405]
16. selenium docs: page object models — https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/ — تاريخ الاسترجاع 2026-10-15 — [KB#408]
17. actions/upload-artifact README — https://github.com/actions/upload-artifact — تاريخ الاسترجاع 2026-10-15 — [KB#955]

غير مؤكد: الحد الأدنى لإصدار Java للعميل 4.51.0؛ وضع Grid "الموزع بالكامل" (fully distributed)؛ خيارات التشغيل بلا واجهة في Firefox وEdge؛ والقائمة الكاملة للشروط المتوقعة (Expected Conditions). نقطة التفتيش البحثية: `research/selenium.md`.
