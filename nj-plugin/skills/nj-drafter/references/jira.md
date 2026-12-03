# Jira: Bugs, Tasks, comments

Jira wiki markup, in Arabic. A developer must know what is wrong after the first line.

**Priority, severity, labels, assignee, links and environment are fields.** They never appear as lines in a Bug. No «Verdict» or «Source» label lines in any ticket.

If `nj-jira` is installed, its `references/bug-template.md` is the filing standard and wins on any difference.

## Bug

**Summary:** `<service name as the system shows it now>: <the defect actually found>`. Title it from the test result, never from the first guess.

```
h3. ❌ المشكلة
* <what happens and where: side → page → request number>

h3. 🔁 الخطوات
# <step>
# <step>

h3. ✅ المتوقع
* <what the screen must do>

h3. ❌ الفعلي
* <what it does now; the on-screen message copied exactly in «»>

h3. 🖼️ الدليل
!<screenshot>.png|width=900!

h3. 📄 المرجع
* *الوثيقة:* <document name>
* *الموقع:* صفحة <n> · البند <item>
* *نص الملاحظة كما ورد:*
{quote}<the note, word for word>{quote}
```

- This order, always. Three bullets at most in المشكلة, المتوقع and الفعلي.
- A finding with no document behind it cites the test session and its evidence file in المرجع.
- One screenshot per fact: the visible screen, never the full page, with a red ring on the exact point.
- One defect, one Bug. The same defect on several services is one Bug that lists them.

## Task (own work only)

Two or three short blocks. One line per ticket: `* ABC-101: <result in a few words>`. No test counts by agents, no reports attached.

```
h3. إعادة اختبار البلاغات على staging (طلب جديد)
* ABC-101: تم الإصلاح
* ABC-102: ما زال موجوداً
```

## Comment after a retest

Every tested ticket gets one, whatever the result. The heading is the verdict.

```
h3. ✅ نتيجة إعادة الاختبار (<date>): تم الإصلاح
* *البيئة:* <environment> · الإصدار <build> · الطلب <number> (جديد، قُدّم اليوم).

h3. 🧪 ما فعلناه
* <one line: what was filed and pressed>

h3. 👀 ما رأيناه
||المعيار||النتيجة||
|<criterion>|(/) <what the screen showed>|

h3. 📎 الدليل
* !<screenshot>.png|thumbnail!
```

| Result | Heading |
|---|---|
| fixed | `✅ نتيجة إعادة الاختبار (<date>): تم الإصلاح` |
| still there | `❌ أُعيد فتحها: الخلل ما زال موجوداً بعد إعادة الاختبار (<date>)`, then `🎯 المطلوب` |
| blocked | `⛔ محجوب`, what passed, what stopped it, what is next |
| scope note | `🔎 نطاق المشكلة (<date>)`: where it happens, where it does not, and `👉` what to reproduce |
| follow-up | `📌 للمتابعة`, the people mentioned, one line on what is needed from each |

A partly fixed ticket says so in one line: what works ✅ and what does not ❌. Wording stays neutral: what the screen shows, never whose fault it is.
