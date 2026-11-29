# القاموس الموحد ومواصفات الترجمة — الإصدار العربي لقاعدة معرفة مهندس الجودة

> Status: authoritative for all five translators of the Arabic edition. Version 2, 2026-10-16. If a term is missing, choose the closest rule below and add the pair to your own report; do not invent a second Arabic word for a term that already has a row.

## 0. Style rules (every translator follows all of them)

1. **Register.** Modern Standard Arabic, professional and plain. No dialect, no slang, no literary ornament. Short sentences. Where the English addresses the reader as "you", write the second person singular masculine to the reader: «يمكنك»، «عليك»، «تحقق من». Never switch to «نحن» or «يجب على المهندس» unless the English does.
2. **Digits.** Western digits 0-9 everywhere: text, tables, headings, dates, versions, percentages. Never the Eastern Arabic-Indic digits (U+0660 to U+0669).
3. **Stays exactly as in English** (never translated, never transliterated, never respelled): tool and product names (Playwright, Selenium, Jira, Postman, k6, JMeter, Cypress, OWASP ZAP, Axe, Azure DevOps, GitHub Actions, Xray), certification codes (CTFL, CTAL-TM, CT-AI, CT-GenAI and the rest), commands, code, flags, API names, HTTP verbs and status codes, file paths, URLs, JQL, environment variables, and every `[KB#n]` marker. These are Latin runs inside Arabic text; keep them unchanged and do not add spaces inside them.
4. **Headings.** Every `## N.` heading keeps its number and its position. Translate the words after the number only. Heading levels, order and count do not change.
5. **Structure 1:1.** Tables keep the same columns and rows, lists keep the same items and nesting, code fences keep the same content and are never translated (comments inside code stay English unless the English page already treats them as prose to translate). Do not merge, split, add or drop a row, a bullet or a paragraph.
6. **First use.** The first time a technical term appears in a page, write it Arabic then English in brackets: «تحليل القيمة الحدية (boundary value analysis)». After that, Arabic only. Terms marked `keep-EN` in the map below are the exception: the English word is what people say at work, so write the English word with the Arabic gloss on first use («سكربت الاختبار (test script)») and afterwards use the English word alone or the Arabic gloss, but pick one per page and hold it.
7. **Abbreviations** (EP, BVA, CI, CD, DoD, DoR, SUT, SLA, RAG, LLM, K1 to K4, and so on) stay Latin. On first use write «التقسيم المتكافئ (EP)» style: Arabic term, then the abbreviation in brackets, and use the abbreviation afterwards.
8. **Punctuation in Arabic sentences** is Arabic: use the Arabic comma (U+060C), the Arabic semicolon (U+061B) and the Arabic question mark (U+061F). The full stop and the colon are shared. Inside a Latin run (a command, a URL, code) keep the Latin punctuation untouched. For Arabic quotation use the guillemets, and keep straight quotes inside code.
9. **Forbidden characters.** No tatweel (U+0640). No Persian or Urdu letters: use Arabic kaf U+0643 (never U+06A9), Arabic yeh U+064A (never U+06CC), Arabic heh U+0647 (never U+06C1). No zero-width or bidi control characters pasted in, no double spaces, no space before a punctuation mark. No tashkeel in running text.
10. **One term, one translation.** Use the Arabic in the term map below for every occurrence in every page. Do not vary it for style. Test case is always «حالة اختبار» and never «سيناريو اختبار». The word «سيناريو» is reserved for scenario.
11. **Fixed phrases.** "Illustrative scenario, not a real company." is always «سيناريو توضيحي، وليس شركة حقيقية.» and "not confirmed" is always «غير مؤكد». "glossary, not confirmed" is «المسرد، غير مؤكد».
12. **Numbers and units** keep their value exactly. The 90th percentile is «النسبة المئوية 90». Percentages are written «5%» with no space. Versions, dates (2026-10-15) and counts are copied and never rounded or re-expressed.
13. **Bilingual pair.** The English page is the source of truth. Do not add, remove or soften a claim. Where the English says a fact is not confirmed, the Arabic says «غير مؤكد».
14. **Quality check before returning a page.** Run `python <nj-proofread>/scripts/scan.py <file>` and fix every finding that lies in Arabic text. Then compare the count of headings, tables, rows, list items and `[KB#n]` markers with the English page.
15. **No one-letter prefix before a Latin word** (Lead, 2026-10-15). Never «ب Gherkin», «ل SLA», «و API», «ك JSON»: tatweel is banned and a detached letter reads broken. Rephrase with a full word: «باستخدام Gherkin»، «لاتفاقية SLA»، «وواجهة API»، «بصيغة JSON»، «إلى Jira»، «في Playwright».

Legend for the fourth column: `avoid` lists confusable or variant renderings that must not appear in Arabic pages (read by `check_pages.py --pair --terms`); empty means no known confusable. Never add an avoid entry without a real confusable.

Legend for the third column: `keep-EN` means the English word is the one used at work, so keep it with the Arabic gloss as in rule 6; `abbr` means the abbreviation stays Latin; `exam` means use exactly this wording because it appears in the exam context; any other text is a short explanation or a warning against a confusable term.

## 1. Official Arabic glossary check

No official Arabic edition of the ISTQB glossary was found. Searches tried on 2026-10-15: «ISTQB glossary Arabic translation» (Arabic and English queries), «ISTQB Arabic glossary official language translations Arab Software Testing Board», and a fetch of glossary.istqb.org (no readable language list). Findings: the glossary app lets member boards translate the interface; published translations found were French (CFTL, 2022) and Japanese (JSTQB). The Egyptian Software Testing Board (ESTB) is an ISTQB member board but its directory profile lists English only. No Arab board page with an Arabic glossary was found. Conclusion: none found; the Arabic below is the project's own, chosen for what Arab QA engineers actually say, and it is not an ISTQB-approved translation. Say so wherever a page claims official wording: «ترجمة المشروع، وليست ترجمة رسمية من ISTQB».

## 2.0 Reader labels (binding, Lead decision 2026-10-16)

| English | العربية | note | avoid |
|---|---|---|---|
| Worked example | مثال محلول | teaching block label | |
| Try it | جرب بنفسك | teaching block label | |
| Now alone | الآن بمفردك | teaching block label | |
| Taster questions | أسئلة تمهيدية | §9 heading | «أسئلة تمهيدية»، «أسئلة تمهيدية» |
| Recall sheet | ورقة الاستذكار | page-end section | |
| Recall answers | إجابات الاستذكار | page-end section | |
| Answer key | مفتاح الإجابات | | |
| Mock (exam) | امتحان تجريبي | `## Mock n` in banks | |
| tuning (a model) | التوليف | never «الضبط» — that is precision | |
| fine-tuning | التوليف الدقيق | | |
| input data testing | اختبار بيانات المدخلات | CT-AI chapter 5 exam term; in CT-AI pages and banks never «بيانات الإدخال» (not an avoid rule: other syllabi use «بيانات الإدخال» correctly) |  |
| spot check | فحص بالعينة | | «فحوص عشوائية» |


## 2. Term map

### 2.1 Test process

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| testing | الاختبار | the activity - also «اختبار البرمجيات» | |
| software testing | اختبار البرمجيات | |  |
| quality | الجودة | |  |
| quality assurance (QA) | ضمان الجودة | process-oriented prevention; abbr QA | |
| quality control (QC) | مراقبة الجودة | product-oriented detection; abbr QC | |
| QA engineer | مهندس ضمان الجودة | keep-EN in job titles: QA Engineer | |
| tester | مختبر | |  |
| test engineer | مهندس اختبار | |  |
| test process | عملية الاختبار | |  |
| test planning | تخطيط الاختبار | |  |
| test monitoring | مراقبة الاختبار | |  |
| test control | التحكم في الاختبار | |  |
| test analysis | تحليل الاختبار | |  |
| test design | تصميم الاختبار | |  |
| test implementation | تجهيز الاختبار | do not confuse with execution | |
| test execution | تنفيذ الاختبار | |  |
| test completion | إتمام الاختبار | |  |
| test activity | نشاط اختبار | |  |
| test basis | أساس الاختبار | |  |
| test condition | شرط الاختبار | |  |
| test case | حالة اختبار | keep-EN: test case | «سيناريو اختبار» |
| test procedure | إجراء الاختبار | |  |
| test script | سكربت الاختبار | keep-EN | |
| test suite | مجموعة اختبار | keep-EN: test suite | |
| test data | بيانات الاختبار | |  |
| test environment | بيئة الاختبار | |  |
| test object | عنصر الاختبار | |  |
| test item | بند الاختبار | |  |
| test target | هدف الاختبار | |  |
| test oracle | مرجع النتيجة المتوقعة | keep-EN: oracle | |
| expected result | النتيجة المتوقعة | |  |
| actual result | النتيجة الفعلية | |  |
| precondition | شرط مسبق | |  |
| postcondition | شرط لاحق | |  |
| test log | سجل الاختبار | |  |
| test run | جولة اختبار | |  |
| test cycle | دورة اختبار | |  |
| test session | جلسة اختبار | |  |
| test charter | ميثاق الاختبار | |  |
| test summary report | تقرير ملخص الاختبار | |  |
| test progress report | تقرير تقدم الاختبار | |  |
| testware | مخرجات الاختبار | keep-EN: testware | |
| traceability | إمكانية التتبع | |  |
| traceability matrix | مصفوفة التتبع | |  |
| bidirectional traceability | التتبع في الاتجاهين | |  |
| coverage | التغطية | |  |
| coverage item | عنصر التغطية | |  |
| entry criteria | معايير الدخول | |  |
| exit criteria | معايير الخروج | |  |
| acceptance criteria | معايير القبول | |  |
| pass/fail criteria | معايير النجاح والفشل | |  |
| verification | التحقق | built right | |
| validation | التحقق من الملاءمة | built the right thing - write «التحقق من الملاءمة» not «التصديق» | «التصديق» |
| test basis analysis | تحليل أساس الاختبار | |  |
| test objective | هدف الاختبار | |  |
| test scope | نطاق الاختبار | |  |
| in scope | داخل النطاق | |  |
| out of scope | خارج النطاق | |  |
| test estimation | تقدير الاختبار | |  |
| test strategy | استراتيجية الاختبار | |  |
| test approach | نهج الاختبار | |  |
| test plan | خطة الاختبار | keep-EN in tool names: Test Plan in Azure | |
| master test plan | خطة الاختبار الرئيسية | |  |
| level test plan | خطة اختبار المستوى | |  |
| test policy | سياسة الاختبار | |  |
| test organisation | تنظيم الاختبار | |  |
| test deliverable | مخرج الاختبار | |  |
| test closure | إغلاق الاختبار | same as completion in reports | |
| lessons learned | الدروس المستفادة | |  |
| retrospective | اجتماع المراجعة الاستعادية | keep-EN: retrospective | |

### 2.2 Test design techniques

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| test technique | تقنية الاختبار | |  |
| black-box testing | اختبار الصندوق الأسود | |  |
| white-box testing | اختبار الصندوق الأبيض | |  |
| grey-box testing | اختبار الصندوق الرمادي | |  |
| experience-based testing | الاختبار المبني على الخبرة | |  |
| specification-based technique | تقنية مبنية على المواصفات | |  |
| structure-based technique | تقنية مبنية على البنية | |  |
| equivalence partitioning | التقسيم المتكافئ | abbr EP | |
| equivalence partition | قسم متكافئ | |  |
| valid partition | قسم صالح | |  |
| invalid partition | قسم غير صالح | |  |
| boundary value analysis | تحليل القيمة الحدية | abbr BVA | |
| boundary value | قيمة حدية | |  |
| 2-value boundary testing | الاختبار الحدي بقيمتين | |  |
| 3-value boundary testing | الاختبار الحدي بثلاث قيم | |  |
| decision table testing | اختبار جدول القرار | |  |
| decision table | جدول القرار | |  |
| condition | شرط | in a decision table | |
| action | إجراء | in a decision table - not «فعل» (not an `avoid` rule: the substring check hit «الفعلي», «فعلا») |  |
| rule (decision table column) | قاعدة | |  |
| state transition testing | اختبار انتقال الحالة | |  |
| state diagram | مخطط الحالات | |  |
| state | حالة | in state models - not «حالة اختبار» | |
| transition | انتقال | |  |
| 0-switch coverage | تغطية 0-switch | keep-EN: 0-switch | |
| use case testing | اختبار حالات الاستخدام | |  |
| use case | حالة استخدام | |  |
| pairwise testing | الاختبار الزوجي | keep-EN: pairwise | |
| combinatorial testing | الاختبار التوافقي | |  |
| orthogonal array | مصفوفة متعامدة | |  |
| classification tree | شجرة التصنيف | |  |
| error guessing | تخمين الأخطاء | |  |
| exploratory testing | الاختبار الاستكشافي | |  |
| session-based testing | الاختبار القائم على الجلسات | |  |
| checklist-based testing | الاختبار المبني على قائمة التحقق | |  |
| checklist | قائمة تحقق | |  |
| ad hoc testing | الاختبار العشوائي الحر | keep-EN: ad hoc | |
| statement testing | اختبار العبارات | |  |
| statement coverage | تغطية العبارات | |  |
| branch testing | اختبار الفروع | |  |
| branch coverage | تغطية الفروع | |  |
| decision coverage | تغطية القرارات | |  |
| condition coverage | تغطية الشروط | |  |
| MC/DC | تغطية الشرط والقرار المعدلة | abbr MC/DC | |
| path coverage | تغطية المسارات | |  |
| cyclomatic complexity | التعقيد الدوري | |  |
| control flow | تدفق التحكم | |  |
| data flow testing | اختبار تدفق البيانات | |  |
| mutation testing | اختبار الطفرات | |  |
| mutant | طفرة | |  |
| fault injection | حقن الأخطاء | |  |
| fuzz testing | اختبار التشويش العشوائي | keep-EN: fuzzing | |
| negative testing | الاختبار السلبي | |  |
| positive testing | الاختبار الإيجابي | |  |
| happy path | المسار السعيد | keep-EN: happy path | |
| edge case | حالة طرفية | keep-EN: edge case | |
| corner case | حالة حدية متعددة | keep-EN: corner case | |
| test data design | تصميم بيانات الاختبار | |  |
| orthogonal | متعامد | |  |

### 2.3 Levels and types

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| test level | مستوى الاختبار | |  |
| component testing | اختبار المكونات | also unit testing | |
| unit testing | اختبار الوحدة | |  |
| integration testing | اختبار التكامل | |  |
| component integration testing | اختبار تكامل المكونات | |  |
| system integration testing | اختبار تكامل النظام | |  |
| system testing | اختبار النظام | |  |
| acceptance testing | اختبار القبول | |  |
| user acceptance testing (UAT) | اختبار قبول المستخدم | abbr UAT | |
| operational acceptance testing | اختبار القبول التشغيلي | |  |
| contractual acceptance testing | اختبار القبول التعاقدي | |  |
| regulatory acceptance testing | اختبار القبول التنظيمي | |  |
| alpha testing | اختبار ألفا | |  |
| beta testing | اختبار بيتا | |  |
| end-to-end testing | الاختبار الشامل من البداية إلى النهاية | keep-EN: end-to-end (E2E) | |
| smoke testing | اختبار الدخان | keep-EN: smoke test | |
| sanity testing | اختبار السلامة السريع | keep-EN: sanity test | |
| regression testing | اختبار الانحدار | keep-EN: regression | |
| confirmation testing | اختبار التأكيد | also re-testing | |
| re-testing | إعادة الاختبار | |  |
| functional testing | الاختبار الوظيفي | |  |
| non-functional testing | الاختبار غير الوظيفي | |  |
| test type | نوع الاختبار | |  |
| static testing | الاختبار الساكن | |  |
| dynamic testing | الاختبار الديناميكي | |  |
| maintenance testing | اختبار الصيانة | |  |
| installation testing | اختبار التثبيت | |  |
| compatibility testing | اختبار التوافق | |  |
| portability testing | اختبار قابلية النقل | |  |
| interoperability testing | اختبار قابلية التشغيل البيني | |  |
| reliability testing | اختبار الموثوقية | |  |
| recovery testing | اختبار الاسترداد | |  |
| compliance testing | اختبار الامتثال | |  |
| localisation testing | اختبار التوطين | |  |
| internationalisation testing | اختبار التدويل | |  |
| cross-browser testing | اختبار المتصفحات المتعددة | keep-EN: cross-browser | |
| mobile testing | اختبار الهاتف المحمول | |  |
| API testing | اختبار واجهة البرمجة | abbr API - keep-EN: API testing | |
| UI testing | اختبار واجهة المستخدم | abbr UI | |
| GUI testing | اختبار الواجهة الرسومية | abbr GUI | |
| database testing | اختبار قواعد البيانات | |  |
| data migration testing | اختبار ترحيل البيانات | |  |
| contract testing | اختبار العقود | keep-EN: contract testing | |
| component test | اختبار مكون | the single test | |
| back-to-back testing | الاختبار المتقابل | |  |
| A/B testing | اختبار A/B | keep-EN | |
| visual regression testing | اختبار الانحدار البصري | |  |
| snapshot testing | اختبار اللقطات | keep-EN: snapshot | |
| change-related testing | الاختبار المرتبط بالتغيير | |  |
| impact analysis | تحليل الأثر | |  |
| risk-based testing | الاختبار المبني على المخاطر | |  |
| model-based testing | الاختبار المبني على النماذج | abbr MBT | |
| manual testing | الاختبار اليدوي | |  |
| automated testing | الاختبار الآلي | |  |

### 2.4 Management

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| test management | إدارة الاختبار | |  |
| test manager | مدير الاختبار | |  |
| test lead | قائد الاختبار | keep-EN: test lead | |
| stakeholder | صاحب مصلحة | plural «أصحاب المصلحة» | |
| risk | مخاطرة | plural «مخاطر» | |
| risk management | إدارة المخاطر | |  |
| risk identification | تحديد المخاطر | |  |
| risk assessment | تقييم المخاطر | |  |
| risk analysis | تحليل المخاطر | |  |
| risk mitigation | تخفيف المخاطر | |  |
| risk level | مستوى المخاطرة | |  |
| risk register | سجل المخاطر | |  |
| product risk | مخاطر المنتج | |  |
| project risk | مخاطر المشروع | |  |
| residual risk | المخاطرة المتبقية | |  |
| likelihood | الاحتمالية | |  |
| impact | الأثر | |  |
| risk-based prioritisation | ترتيب الأولويات بحسب المخاطر | |  |
| priority | الأولوية | for defects: priority to fix | |
| severity | الخطورة | for defects: impact on stakeholders | |
| estimation | التقدير | |  |
| three-point estimation | التقدير بثلاث نقاط | |  |
| Wideband Delphi | دلفي واسع النطاق | |  |
| Planning Poker | بوكر التخطيط | keep-EN: Planning Poker | |
| story point | نقطة قصة | keep-EN: story point | |
| velocity | السرعة | in Agile - not «سرعة الأداء» | «سرعة الأداء» |
| burndown chart | مخطط الإنجاز التنازلي | keep-EN: burndown | |
| test effort | جهد الاختبار | |  |
| metric | مقياس | |  |
| test metric | مقياس الاختبار | |  |
| key performance indicator (KPI) | مؤشر الأداء الرئيسي | abbr KPI | |
| defect detection percentage (DDP) | نسبة اكتشاف العيوب | abbr DDP | |
| defect density | كثافة العيوب | |  |
| test effectiveness | فعالية الاختبار | |  |
| test efficiency | كفاءة الاختبار | |  |
| test coverage | تغطية الاختبار | |  |
| requirements coverage | تغطية المتطلبات | |  |
| test progress | تقدم الاختبار | |  |
| dashboard | لوحة المؤشرات | keep-EN: dashboard | |
| reporting | إعداد التقارير | |  |
| status report | تقرير الحالة | |  |
| independence of testing | استقلالية الاختبار | |  |
| independent test team | فريق اختبار مستقل | |  |
| test team | فريق الاختبار | |  |
| test role | دور الاختبار | |  |
| skills matrix | مصفوفة المهارات | |  |
| training | التدريب | |  |
| test improvement | تحسين الاختبار | |  |
| test process improvement | تحسين عملية الاختبار | |  |
| maturity model | نموذج النضج | |  |
| TMMi | نموذج TMMi | abbr TMMi | |
| IDEAL model | نموذج IDEAL | abbr; five phases keep Latin on first use | |
| root cause analysis | تحليل السبب الجذري | |  |
| root cause | السبب الجذري | |  |
| continuous improvement | التحسين المستمر | |  |
| outsourcing | الاستعانة بمصادر خارجية | |  |
| vendor | مورد | |  |
| service level agreement (SLA) | اتفاقية مستوى الخدمة | abbr SLA | |
| service level objective (SLO) | هدف مستوى الخدمة | abbr SLO | |
| service level indicator (SLI) | مؤشر مستوى الخدمة | abbr SLI | |
| audit | تدقيق | |  |
| compliance | الامتثال | |  |
| regulation | لائحة تنظيمية | |  |
| standard | معيار | |  |
| ISO/IEC/IEEE 29119 | معيار ISO/IEC/IEEE 29119 | stays Latin | |
| ISO 25010 | معيار ISO 25010 | stays Latin | |
| quality characteristic | خاصية الجودة | |  |
| quality model | نموذج الجودة | |  |
| cost of quality | كلفة الجودة | |  |
| return on investment (ROI) | العائد على الاستثمار | abbr ROI | |
| business case | دراسة الجدوى | |  |
| tool selection | اختيار الأدوات | |  |
| pilot project | مشروع تجريبي | keep-EN: pilot | |
| proof of concept | إثبات المفهوم | keep-EN: PoC | |
| test management tool | أداة إدارة الاختبار | |  |
| configuration management | إدارة التهيئة | |  |
| version control | التحكم في الإصدارات | |  |
| release | إصدار | |  |
| release management | إدارة الإصدارات | |  |
| baseline | خط الأساس | for performance and configuration | |
| change request | طلب تغيير | |  |
| work product | مخرج العمل | |  |

### 2.5 Test automation

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| test automation | أتمتة الاختبار | keep-EN: automation | |
| automation framework | إطار الأتمتة | keep-EN: framework | |
| test automation framework (TAF) | إطار أتمتة الاختبار | abbr TAF | |
| test automation solution (TAS) | حل أتمتة الاختبار | abbr TAS | |
| test automation architecture | معمارية أتمتة الاختبار | |  |
| generic test automation architecture (gTAA) | المعمارية العامة لأتمتة الاختبار | abbr gTAA | |
| test automation strategy | استراتيجية أتمتة الاختبار | |  |
| test automation pyramid | هرم أتمتة الاختبار | |  |
| test pyramid | هرم الاختبار | |  |
| testing trophy | كأس الاختبار | keep-EN: testing trophy | |
| layer | طبقة | |  |
| test generation layer | طبقة توليد الاختبار | |  |
| test definition layer | طبقة تعريف الاختبار | |  |
| test execution layer | طبقة تنفيذ الاختبار | |  |
| test adaptation layer | طبقة تكييف الاختبار | |  |
| keyword-driven testing | الاختبار المدفوع بالكلمات المفتاحية | |  |
| data-driven testing | الاختبار المدفوع بالبيانات | |  |
| behaviour-driven development (BDD) | التطوير المدفوع بالسلوك | abbr BDD | |
| test-driven development (TDD) | التطوير المدفوع بالاختبار | abbr TDD | |
| acceptance test-driven development (ATDD) | التطوير المدفوع باختبارات القبول | abbr ATDD | |
| Gherkin | لغة Gherkin | stays Latin | |
| Given/When/Then | بافتراض/عندما/إذن | stays Latin in code; prose uses Given When Then | |
| scenario | سيناريو | |  |
| feature file | ملف الميزة | |  |
| step definition | تعريف الخطوة | |  |
| page object model (POM) | نموذج كائن الصفحة | abbr POM - keep-EN: Page Object Model | |
| screenplay pattern | نمط السيناريو التمثيلي | keep-EN: Screenplay | |
| locator | محدد العنصر | keep-EN: locator | |
| selector | المحدد | keep-EN: selector | |
| element | عنصر | |  |
| XPath | XPath | stays Latin | |
| CSS selector | محدد CSS | |  |
| test id | معرف الاختبار | keep-EN: test id | |
| assertion | تحقق | keep-EN: assertion | |
| web-first assertion | تحقق ويب أولا | keep-EN: web-first assertion | |
| auto-waiting | الانتظار التلقائي | |  |
| explicit wait | انتظار صريح | |  |
| implicit wait | انتظار ضمني | |  |
| timeout | مهلة | |  |
| retry | إعادة المحاولة | |  |
| flaky test | اختبار غير مستقر | keep-EN: flaky | |
| flakiness | عدم الاستقرار | keep-EN: flakiness | |
| false positive | إيجابي كاذب | |  |
| false negative | سلبي كاذب | |  |
| true positive | إيجابي صحيح | |  |
| true negative | سلبي صحيح | |  |
| fixture | تجهيزة الاختبار | keep-EN: fixture | |
| test harness | هيكل تشغيل الاختبار | keep-EN: test harness | |
| test double | بديل الاختبار | |  |
| stub | بديل ثابت | keep-EN: stub | |
| mock | بديل محاكي | keep-EN: mock | |
| spy | بديل مراقب | keep-EN: spy | |
| fake | بديل مبسط | keep-EN: fake | |
| driver | مشغل | in a harness | |
| service virtualisation | محاكاة الخدمات | |  |
| test data management | إدارة بيانات الاختبار | |  |
| synthetic data | بيانات اصطناعية | |  |
| data masking | إخفاء البيانات | |  |
| data anonymisation | إخفاء هوية البيانات | |  |
| data subsetting | اقتطاع مجموعة بيانات فرعية | |  |
| setup | تهيئة | beforeEach: setup and teardown | |
| teardown | تنظيف | |  |
| hook | خطاف | keep-EN: hook | |
| parallel execution | التنفيذ المتوازي | |  |
| sharding | تقسيم التشغيل | keep-EN: sharding | |
| headless | بلا واجهة | keep-EN: headless | |
| headed | بواجهة | keep-EN: headed | |
| browser context | سياق المتصفح | keep-EN: browser context | |
| trace | أثر التنفيذ | keep-EN: trace | |
| screenshot | لقطة شاشة | |  |
| video recording | تسجيل فيديو | |  |
| test report | تقرير الاختبار | |  |
| HTML report | تقرير HTML | |  |
| artefact | ناتج | build artefacts: «نواتج» | |
| maintainability | قابلية الصيانة | |  |
| test maintenance | صيانة الاختبار | |  |
| refactoring | إعادة الهيكلة | |  |
| technical debt | الدين التقني | |  |
| code review | مراجعة الشيفرة | |  |
| coding standard | معيار البرمجة | |  |
| automation ROI | العائد على أتمتة الاختبار | |  |
| manual-to-automated conversion | تحويل الاختبار اليدوي إلى آلي | |  |
| capture and replay | التسجيل والإعادة | |  |
| record and playback | التسجيل والتشغيل | |  |
| self-healing test | اختبار ذاتي الإصلاح | keep-EN: self-healing | |
| low-code testing | الاختبار بأقل قدر من البرمجة | keep-EN: low-code | |

### 2.6 Agile and DevOps

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| Agile | أجايل | keep-EN: Agile | |
| Agile software development | تطوير البرمجيات الرشيق | keep-EN: Agile | |
| Scrum | سكرم | keep-EN: Scrum | |
| Kanban | كانبان | keep-EN: Kanban | |
| sprint | السبرنت (دورة تطوير قصيرة) | keep-EN: sprint - transliterate «سبرنت» - never «سباق» | «سباق» |
| iteration | تكرار | |  |
| increment | زيادة | keep-EN: increment | |
| user story | قصة مستخدم | keep-EN: user story | |
| epic | ملحمة | keep-EN: epic | |
| backlog | قائمة المهام المتراكمة | keep-EN: backlog | |
| product backlog | قائمة منتج متراكمة | keep-EN: product backlog | |
| sprint backlog | قائمة مهام السبرنت | keep-EN: sprint backlog | |
| product owner | مالك المنتج | keep-EN: Product Owner | |
| Scrum Master | مدير سكرم | keep-EN: Scrum Master | |
| stand-up meeting | اجتماع يومي قصير | keep-EN: daily stand-up | |
| sprint planning | تخطيط السبرنت | keep-EN: sprint planning | |
| sprint review | مراجعة السبرنت | keep-EN: sprint review | |
| sprint retrospective | اجتماع استعادة السبرنت | keep-EN: retrospective | |
| refinement | تنقيح القائمة | keep-EN: backlog refinement | |
| Definition of Done (DoD) | تعريف الإنجاز | abbr DoD - keep-EN: Definition of Done | |
| Definition of Ready (DoR) | تعريف الجاهزية | abbr DoR | |
| whole-team approach | نهج الفريق الكامل | |  |
| shift left | الانتقال إلى اليسار | keep-EN: shift left | |
| shift right | الانتقال إلى اليمين | keep-EN: shift right | |
| three amigos | الأصدقاء الثلاثة | keep-EN: Three Amigos | |
| example mapping | رسم الأمثلة | keep-EN | |
| exploratory session | جلسة استكشافية | |  |
| testing quadrants | أرباع الاختبار | |  |
| continuous integration (CI) | التكامل المستمر | abbr CI | |
| continuous delivery (CD) | التسليم المستمر | abbr CD | |
| continuous deployment | النشر المستمر | do not confuse with delivery | |
| continuous testing | الاختبار المستمر | |  |
| DevOps | ديف أوبس | keep-EN: DevOps | |
| DevSecOps | DevSecOps | stays Latin | |
| CALMS | CALMS | stays Latin; the five words glossed on first use | |
| DORA metrics | مقاييس DORA | stays Latin | |
| change lead time | زمن تنفيذ التغيير | |  |
| deployment frequency | تكرار النشر | |  |
| change fail percentage | نسبة فشل التغيير | |  |
| time to restore | زمن الاستعادة | |  |
| pipeline | خط الإنتاج الآلي | keep-EN: pipeline | |
| build | بناء | keep-EN: build | |
| build verification test | اختبار التحقق من البناء | |  |
| commit | إيداع | keep-EN: commit | |
| pull request | طلب سحب | keep-EN: pull request | |
| merge | دمج | |  |
| branch | فرع | |  |
| main branch | الفرع الرئيسي | |  |
| trunk-based development | التطوير المرتكز على الجذع | keep-EN | |
| workflow | سير العمل | keep-EN in GitHub Actions: workflow | |
| job | مهمة | keep-EN in CI: job | |
| runner | منفذ التشغيل | keep-EN: runner | |
| deployment | النشر | |  |
| deploy | ينشر | |  |
| rollback | التراجع عن الإصدار | keep-EN: rollback | |
| canary release | إصدار تجريبي مرحلي | keep-EN: canary | |
| blue-green deployment | النشر الأزرق والأخضر | keep-EN: blue-green | |
| feature toggle | مفتاح الميزة | keep-EN: feature flag | |
| infrastructure as code (IaC) | البنية التحتية كشيفرة | abbr IaC | |
| idempotent | عديم الأثر عند التكرار | keep-EN: idempotent | |
| environment parity | تطابق البيئات | |  |
| container | حاوية | |  |
| observability | قابلية الرصد | |  |
| monitoring | المراقبة | |  |
| logging | التسجيل | |  |
| alerting | التنبيه | |  |
| telemetry | القياس عن بعد | |  |
| production | بيئة الإنتاج | keep-EN: production | |
| staging | بيئة التجهيز | keep-EN: staging | |
| quality gate | بوابة الجودة | keep-EN: quality gate | |
| value stream | تدفق القيمة | |  |
| value stream mapping | رسم تدفق القيمة | |  |
| waste | هدر | |  |
| lean | رشاقة التصنيع | keep-EN: Lean | |
| incident | حادثة | |  |
| postmortem | مراجعة ما بعد الحادثة | keep-EN: postmortem | |
| mean time to recovery (MTTR) | متوسط زمن الاسترداد | abbr MTTR | |

### 2.7 AI and generative AI

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| artificial intelligence (AI) | الذكاء الاصطناعي | abbr AI | |
| machine learning (ML) | التعلم الآلي | abbr ML | |
| deep learning | التعلم العميق | |  |
| neural network | شبكة عصبية | |  |
| model | نموذج | in AI - same word as in model-based testing | |
| ML model | نموذج تعلم آلي | |  |
| AI-based system | نظام قائم على الذكاء الاصطناعي | |  |
| training | التدريب | in ML - not training courses | |
| training data | بيانات التدريب | |  |
| validation data | بيانات التحقق | |  |
| test dataset | مجموعة بيانات الاختبار | |  |
| hold-out test set | مجموعة اختبار معزولة | |  |
| supervised learning | التعلم الخاضع للإشراف | |  |
| unsupervised learning | التعلم غير الخاضع للإشراف | |  |
| reinforcement learning | التعلم المعزز | |  |
| feature (ML) | خاصية | in ML data; not a product feature | |
| label | تسمية | |  |
| classification | التصنيف | |  |
| regression (ML) | الانحدار | in ML - same word as regression testing | |
| clustering | التجميع | |  |
| overfitting | الإفراط في الملاءمة | |  |
| underfitting | نقص الملاءمة | |  |
| bias (AI) | التحيز | |  |
| fairness | العدالة | |  |
| explainability | قابلية التفسير | |  |
| transparency | الشفافية | |  |
| robustness | المتانة | |  |
| autonomy | الاستقلالية | |  |
| non-determinism | عدم الحتمية | |  |
| probabilistic system | نظام احتمالي | |  |
| accuracy | الدقة | |  |
| precision | الضبط | keep-EN: precision | |
| recall | الاسترجاع | keep-EN: recall | |
| F1-score | مقياس F1 | stays Latin | |
| confusion matrix | مصفوفة الارتباك | keep-EN: confusion matrix | |
| ROC curve | منحنى ROC | stays Latin | |
| data drift | انجراف البيانات | |  |
| concept drift | انجراف المفهوم | |  |
| data pipeline | خط معالجة البيانات | |  |
| data quality | جودة البيانات | |  |
| data poisoning | تسميم البيانات | |  |
| adversarial example | مثال خصامي | |  |
| adversarial testing | الاختبار الخصامي | |  |
| metamorphic testing | الاختبار التحويلي | keep-EN: metamorphic testing | |
| metamorphic relation | علاقة تحويلية | |  |
| pseudo-oracle | مرجع شبه موثوق | keep-EN: pseudo-oracle | |
| red teaming | الفريق الأحمر | keep-EN: red teaming | |
| model drift monitoring | رصد انجراف النموذج | |  |
| generative AI (GenAI) | الذكاء الاصطناعي التوليدي | abbr GenAI | |
| large language model (LLM) | نموذج لغوي كبير | abbr LLM | |
| foundation model | نموذج أساسي | |  |
| prompt | موجه | keep-EN: prompt | |
| prompt engineering | هندسة الموجهات | keep-EN: prompt engineering | |
| system prompt | موجه النظام | |  |
| user prompt | موجه المستخدم | |  |
| zero-shot prompting | التوجيه بلا أمثلة | |  |
| one-shot prompting | التوجيه بمثال واحد | |  |
| few-shot prompting | التوجيه بأمثلة قليلة | |  |
| prompt chaining | سلسلة الموجهات | |  |
| chain-of-thought | سلسلة التفكير | keep-EN | |
| role prompting | التوجيه بالدور | |  |
| context window | نافذة السياق | |  |
| token | رمز | keep-EN: token | |
| embedding | تضمين | |  |
| vector database | قاعدة بيانات متجهات | |  |
| semantic search | بحث دلالي | |  |
| retrieval-augmented generation (RAG) | التوليد المعزز بالاسترجاع | abbr RAG | |
| fine-tuning | التوليف الدقيق | |  |
| hallucination | هلوسة | keep-EN: hallucination | |
| grounding | الإسناد إلى مصدر | |  |
| temperature | درجة الحرارة | keep-EN: temperature | |
| agentic AI | الذكاء الاصطناعي الوكيلي | |  |
| AI agent | وكيل ذكاء اصطناعي | |  |
| shadow AI | الذكاء الاصطناعي غير المعتمد | keep-EN: shadow AI | |
| data privacy | خصوصية البيانات | |  |
| intellectual property | الملكية الفكرية | |  |
| AI governance | حوكمة الذكاء الاصطناعي | |  |
| human oversight | إشراف بشري | |  |
| generated test | اختبار مولد | |  |
| test oracle problem | مشكلة مرجع النتيجة المتوقعة | |  |

### 2.8 Performance, security and usability

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| performance testing | اختبار الأداء | |  |
| load testing | اختبار الحمل | keep-EN: load test | |
| stress testing | اختبار الإجهاد | keep-EN: stress test | |
| soak testing | اختبار التحمل الطويل | keep-EN: soak test | |
| spike testing | اختبار الارتفاع المفاجئ | keep-EN: spike test | |
| breakpoint testing | اختبار نقطة الانهيار | keep-EN: breakpoint test | |
| scalability testing | اختبار قابلية التوسع | |  |
| capacity testing | اختبار السعة | |  |
| endurance testing | اختبار التحمل | |  |
| volume testing | اختبار الحجم | |  |
| response time | زمن الاستجابة | |  |
| throughput | معدل الإنجاز | keep-EN: throughput | |
| latency | زمن التأخر | keep-EN: latency | |
| concurrency | التزامن | |  |
| virtual user | مستخدم افتراضي | |  |
| load profile | ملف الحمل | |  |
| operational profile | الملف التشغيلي | |  |
| workload model | نموذج الحمل | |  |
| think time | زمن التفكير | keep-EN: think time | |
| ramp-up | زيادة تدريجية | keep-EN: ramp-up | |
| ramp-down | نقصان تدريجي | |  |
| percentile | النسبة المئوية | e.g. the 95th percentile: «النسبة المئوية 95» | |
| average | المتوسط | |  |
| median | الوسيط | |  |
| bottleneck | عنق الزجاجة | |  |
| resource utilisation | استخدام الموارد | |  |
| CPU usage | استخدام المعالج | |  |
| memory leak | تسرب الذاكرة | |  |
| threshold | عتبة | keep-EN in k6: threshold | |
| check (k6) | فحص | keep-EN: check; does not fail the test alone | |
| scenario (k6) | سيناريو | |  |
| executor | منفذ | keep-EN in k6: executor | |
| virtual users (VUs) | المستخدمون الافتراضيون | abbr VUs | |
| iteration (k6) | تكرار | |  |
| thread group | مجموعة خيوط | keep-EN in JMeter: Thread Group | |
| sampler | عينة | keep-EN in JMeter: Sampler | |
| listener | مستمع | keep-EN in JMeter: Listener | |
| correlation | الربط | keep-EN in JMeter: correlation | |
| parameterisation | تحويل القيم إلى معاملات | |  |
| distributed testing | الاختبار الموزع | |  |
| performance baseline | خط الأساس للأداء | |  |
| performance monitoring | مراقبة الأداء | |  |
| performance engineering | هندسة الأداء | |  |
| application performance monitoring (APM) | مراقبة أداء التطبيقات | abbr APM | |
| security testing | اختبار الأمان | |  |
| vulnerability | ثغرة | |  |
| vulnerability scan | فحص الثغرات | |  |
| penetration testing | اختبار الاختراق | keep-EN: pen test | |
| threat | تهديد | |  |
| threat modelling | نمذجة التهديدات | |  |
| attack surface | سطح الهجوم | |  |
| exploit | استغلال | |  |
| authentication | المصادقة | |  |
| authorisation | التفويض | |  |
| session management | إدارة الجلسات | |  |
| access control | التحكم في الوصول | |  |
| injection | الحقن | |  |
| SQL injection | حقن SQL | |  |
| cross-site scripting (XSS) | البرمجة النصية عبر المواقع | abbr XSS | |
| cross-site request forgery (CSRF) | تزوير الطلبات عبر المواقع | abbr CSRF | |
| OWASP Top 10 | قائمة OWASP العشرة الأولى | stays Latin | |
| static application security testing (SAST) | اختبار أمان التطبيقات الساكن | abbr SAST | |
| dynamic application security testing (DAST) | اختبار أمان التطبيقات الديناميكي | abbr DAST | |
| software composition analysis (SCA) | تحليل مكونات البرمجيات | abbr SCA | |
| dependency scanning | فحص الاعتماديات | |  |
| secret scanning | فحص الأسرار | |  |
| proxy | وسيط | keep-EN: proxy | |
| active scan | فحص نشط | keep-EN in ZAP | |
| passive scan | فحص سلبي | keep-EN in ZAP | |
| spider | زاحف | keep-EN in ZAP: spider | |
| risk rating | تصنيف المخاطرة | |  |
| confidentiality | السرية | |  |
| integrity | السلامة | |  |
| availability | التوافر | |  |
| encryption | التشفير | |  |
| usability testing | اختبار قابلية الاستخدام | |  |
| usability | قابلية الاستخدام | |  |
| user experience (UX) | تجربة المستخدم | abbr UX | |
| user interface (UI) | واجهة المستخدم | abbr UI | |
| accessibility | إمكانية الوصول | |  |
| accessibility testing | اختبار إمكانية الوصول | |  |
| WCAG | إرشادات WCAG | stays Latin | |
| POUR | مبادئ POUR | stays Latin | |
| perceivable | قابل للإدراك | |  |
| operable | قابل للتشغيل | |  |
| understandable | قابل للفهم | |  |
| robust | متين | |  |
| screen reader | قارئ الشاشة | |  |
| keyboard navigation | التنقل بلوحة المفاتيح | |  |
| colour contrast | تباين الألوان | |  |
| alternative text | نص بديل | |  |
| heuristic evaluation | التقييم الاستدلالي | |  |
| user research | بحث المستخدمين | |  |
| responsive design | التصميم المتجاوب | |  |

### 2.9 Defects

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| defect | عيب | also bug and fault | |
| bug | خلل | keep-EN: bug - never «علة» | «علة» |
| fault | خلل | |  |
| error (mistake) | خطأ | the human action | |
| failure | فشل | the observed event | |
| anomaly | شذوذ | |  |
| incident report | تقرير حادثة | |  |
| defect report | تقرير عيب | keep-EN: bug report | |
| defect life cycle | دورة حياة العيب | |  |
| defect status | حالة العيب | |  |
| new | جديد | status | |
| open | مفتوح | status | |
| in progress | قيد المعالجة | status | |
| resolved | تمت المعالجة | status | |
| closed | مغلق | status | |
| reopened | أعيد فتحه | status | |
| rejected | مرفوض | status | |
| deferred | مؤجل | status | |
| duplicate | مكرر | status | |
| cannot reproduce | لا يمكن إعادة إنتاجه | |  |
| steps to reproduce | خطوات إعادة الإنتاج | |  |
| reproducible | قابل لإعادة الإنتاج | |  |
| defect triage | فرز العيوب | keep-EN: triage | |
| defect prevention | منع العيوب | |  |
| defect clustering | تجمع العيوب | |  |
| defect escape | تسرب العيوب | |  |
| defect leakage | تسرب العيوب إلى الإنتاج | |  |
| defect management | إدارة العيوب | |  |
| workaround | حل بديل مؤقت | keep-EN: workaround | |
| blocker | معطل | keep-EN: blocker | |
| critical | حرج | severity level | |
| major | رئيسي | severity level | |
| minor | ثانوي | severity level | |
| trivial | بسيط | severity level | |
| pesticide paradox | مفارقة المبيد | |  |
| absence-of-defects fallacy | مغالطة غياب العيوب | |  |
| exhaustive testing | الاختبار الشامل الكامل | |  |
| testing principle | مبدأ الاختبار | |  |
| debugging | تنقيح الأخطاء | keep-EN: debugging; not the same as testing | |
| fix | إصلاح | |  |
| patch | رقعة | |  |
| hotfix | إصلاح عاجل | keep-EN: hotfix | |
| regression defect | عيب انحداري | |  |

### 2.10 Static testing, reviews and certification vocabulary

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| static analysis | التحليل الساكن | |  |
| review | مراجعة | |  |
| work product review | مراجعة مخرجات العمل | |  |
| informal review | مراجعة غير رسمية | |  |
| walkthrough | استعراض تفصيلي | keep-EN: walkthrough | |
| technical review | مراجعة تقنية | |  |
| inspection | فحص رسمي | keep-EN: inspection | |
| peer review | مراجعة الأقران | |  |
| reviewer | مراجع | |  |
| moderator | منسق | |  |
| author | المؤلف | |  |
| linter | أداة فحص الشيفرة | keep-EN: linter | |
| syllabus | المنهج | exam | |
| certification | الشهادة | exam | |
| certified tester | مختبر معتمد | exam | |
| ISTQB | ISTQB | stays Latin | |
| member board | مجلس عضو | exam | |
| foundation level | المستوى الأساسي | exam | |
| advanced level | المستوى المتقدم | exam | |
| specialist | تخصصي | exam: «شهادة تخصصية» | |
| expert level | مستوى الخبير | exam | |
| learning objective | هدف التعلم | exam | |
| business outcome | النتيجة المهنية | exam | |
| K-level | مستوى المعرفة K | exam - stays K1 K2 K3 K4 | |
| remember (K1) | التذكر | exam | |
| understand (K2) | الفهم | exam | |
| apply (K3) | التطبيق | exam | |
| analyse (K4) | التحليل | exam | |
| exam | امتحان | |  |
| multiple choice | اختيار من متعدد | exam | |
| pass mark | درجة النجاح | exam | |
| duration | المدة | exam | |
| sample exam | امتحان تجريبي | exam - copyrighted and link only | |
| exam preparation | التحضير للامتحان | exam | |
| mentor | مرشد | |  |
| mentor notes | ملاحظات المرشد | |  |
| pitfall | مأزق شائع | |  |
| case study | دراسة حالة | |  |
| illustrative scenario | سيناريو توضيحي | fixed phrase in rule 11 | |
| glossary | المسرد | |  |

### 2.11 Tools vocabulary

| English | العربية | note | avoid |
| --- | --- | --- | --- |
| tool | أداة | |  |
| framework | إطار عمل | keep-EN: framework | |
| library | مكتبة | |  |
| plugin | إضافة | |  |
| extension | امتداد | |  |
| browser extension | إضافة متصفح | |  |
| command line | سطر الأوامر | |  |
| CLI | واجهة سطر الأوامر | abbr CLI | |
| script | سكربت | keep-EN: script | |
| configuration | التهيئة | |  |
| configuration file | ملف التهيئة | |  |
| environment variable | متغير بيئة | |  |
| installation | التثبيت | |  |
| version | الإصدار | |  |
| release notes | ملاحظات الإصدار | |  |
| documentation | التوثيق | |  |
| open source | مفتوح المصدر | |  |
| licence | الترخيص | |  |
| dashboard (tool) | لوحة التحكم | |  |
| collection (Postman) | مجموعة | keep-EN: collection | |
| request | طلب | |  |
| response | استجابة | |  |
| endpoint | نقطة النهاية | keep-EN: endpoint | |
| status code | رمز الحالة | |  |
| header | ترويسة | keep-EN: header | |
| body | المحتوى | request body: keep-EN body | |
| payload | حمولة | keep-EN: payload | |
| query parameter | معامل الاستعلام | |  |
| environment (Postman) | بيئة | keep-EN: environment | |
| variable | متغير | |  |
| pre-request script | سكربت ما قبل الطلب | |  |
| monitor (Postman) | مراقب | keep-EN: monitor | |
| mock server | خادم محاكاة | |  |
| Newman | Newman | stays Latin; unmaintained, prefer Postman CLI | |
| REST | REST | stays Latin | |
| GraphQL | GraphQL | stays Latin | |
| JSON | JSON | stays Latin | |
| schema | مخطط البيانات | keep-EN: schema | |
| OpenAPI | OpenAPI | stays Latin | |
| JQL | JQL | stays Latin | |
| issue (Jira) | بلاغ | keep-EN: issue | |
| issue type | نوع البلاغ | |  |
| story (Jira) | قصة | |  |
| task (Jira) | مهمة | |  |
| sub-task | مهمة فرعية | |  |
| bug (Jira) | خلل | issue type: keep-EN Bug | |
| component (Jira) | مكون | |  |
| label (Jira) | وسم | |  |
| assignee | المسؤول عن التنفيذ | keep-EN: assignee | |
| reporter | المبلغ | |  |
| status | الحالة | |  |
| workflow (Jira) | سير العمل | |  |
| transition (Jira) | انتقال | |  |
| board | لوحة | keep-EN: board | |
| filter | عامل تصفية | |  |
| saved filter | عامل تصفية محفوظ | |  |
| project | مشروع | |  |
| sprint (Jira) | السبرنت | keep-EN: sprint | |
| epic (Jira) | ملحمة | |  |
| attachment | مرفق | |  |
| comment | تعليق | |  |
| Xray | Xray | stays Latin | |
| test execution (Xray) | تنفيذ اختبار | keep-EN: Test Execution | |
| test set (Xray) | مجموعة اختبارات | keep-EN: Test Set | |
| test plan (Azure) | خطة اختبار | keep-EN: Test Plan | |
| test suite (Azure) | مجموعة اختبار | keep-EN: Test Suite | |
| static suite | مجموعة ثابتة | |  |
| requirement-based suite | مجموعة مبنية على المتطلبات | |  |
| query-based suite | مجموعة مبنية على استعلام | |  |
| shared steps | خطوات مشتركة | |  |
| parameter | معامل | |  |
| Test Runner | مشغل الاختبار | keep-EN | |
| work item | عنصر عمل | keep-EN: work item | |
| area path | مسار المنطقة | keep-EN in Azure | |
| iteration path | مسار التكرار | keep-EN in Azure | |
| repository | مستودع | |  |
| clone | استنساخ | |  |
| fork | تفريع | keep-EN: fork | |
| action (GitHub) | إجراء | keep-EN in GitHub Actions: action | |
| step | خطوة | |  |
| matrix strategy | استراتيجية المصفوفة | keep-EN: matrix | |
| artefact upload | رفع النواتج | |  |
| secret | سر | keep-EN: secret | |
| cache | ذاكرة مؤقتة | keep-EN: cache | |
| trigger | مشغل | keep-EN in CI: trigger | |
| page (Playwright) | صفحة | |  |
| browser | متصفح | |  |
| tab | علامة تبويب | |  |
| frame | إطار | |  |
| iframe | إطار مضمن | keep-EN: iframe | |
| shadow DOM | DOM الظل | stays Latin | |
| DOM | نموذج كائن المستند | abbr DOM | |
| network interception | اعتراض الشبكة | |  |
| route | مسار | keep-EN in Playwright: route | |
| codegen | مولد الشيفرة | keep-EN: codegen | |
| trace viewer | عارض الأثر | keep-EN: Trace Viewer | |
| UI mode | وضع الواجهة | keep-EN: UI mode | |
| WebDriver | WebDriver | stays Latin | |
| Selenium Grid | Selenium Grid | stays Latin | |
| cy command | أمر cy | stays Latin | |
| intercept | اعتراض | keep-EN in Cypress: intercept | |
| component testing (Cypress) | اختبار المكونات | |  |
| axe rule | قاعدة axe | stays Latin | |
| violation | مخالفة | accessibility result | |
| pass (axe) | ناجح | |  |
| incomplete (axe) | غير مكتمل | |  |
| impact level | مستوى الأثر | |  |
| zap scan | فحص ZAP | stays Latin | |
| alert (ZAP) | تنبيه | |  |
| context (ZAP) | سياق | |  |
| JMeter test plan | خطة اختبار JMeter | stays Latin | |
| assertion (JMeter) | تحقق | |  |
| timer | مؤقت | keep-EN: timer | |
| controller | متحكم | keep-EN: controller | |
| config element | عنصر تهيئة | |  |
| k6 script | سكربت k6 | stays Latin | |
| options (k6) | خيارات | |  |
| metric (k6) | مقياس | |  |
| tag (k6) | وسم | |  |
| group (k6) | مجموعة | |  |
| custom metric | مقياس مخصص | |  |
| thresholds (k6) | عتبات | |  |


## 3. Additions from the Arabic wave (2026-10-16, merged by the Lead)

One row per term a translator had to choose. Where two translators chose differently, the first is binding and the other is noted as `alt`.

| English | العربية | note | avoid |
|---|---|---|---|
| access level | مستوى الوصول | Azure DevOps (ar8) |  |
| adaptive system | نظام تكيفي | ct-ai (ar4) |  |
| aggregation (of results) | تجميع |  (ar5) |  |
| agile (adjective) | أجايل | invariable, per map Agile = أجايل (ar15) |  |
| atomic requirement | متطلب ذري |  (ar16) |  |
| blue teaming | الفريق الأزرق | ct-ai (ar4) |  |
| breadth-first | الاتساع أولا | CTAL-TM risk-based ordering (ar13) |  |
| capability level | مستوى القدرة | ASPICE; levels 0 to 3 (ar16) |  |
| causal loop diagram | مخطط الحلقات السببية | abbr CLD (ar15) |  |
| change leadership | قيادة التغيير |  (ar15) |  |
| chatbot | روبوت محادثة | ct-genai (ar17) |  |
| chunk (RAG) | مقطع | ct-genai (ar17) |  |
| closed system / open system | نظام مغلق / نظام مفتوح |  (ar5) |  |
| closed-loop / open-loop system | نظام ذو حلقة مغلقة / مفتوحة |  (ar16) |  |
| community of practice | مجتمع ممارسة | abbr CoP (ar15) |  |
| complicated-subsystem team | فريق النظام الفرعي المعقد |  (ar15) |  |
| composition / addition (criteria) | التركيب / الإضافة | intersection / union of selection criteria (ar18) |  |
| confidence level | مستوى الثقة | ct-ai (ar4) |  |
| consistency (MR) | الاتساق | ct-ai (ar4) |  |
| containerization | التحويل إلى حاويات |  (ar6) |  |
| context manipulation | التلاعب بالسياق | ct-genai (ar17) |  |
| correlation ID | معرف ارتباط | also trace ID = معرف أثر (ar2) |  |
| counterfactual | حالة افتراضية مضادة | ct-ai (ar4) |  |
| cross-validation | التحقق المتقاطع | ct-ai (ar4) |  |
| crowd testing | اختبار الحشد |  (ar6) |  |
| dark launch | الإطلاق الخفي | keep-EN: dark launch (ar6) |  |
| data aging | تقادم البيانات | keep-EN on first use (ar2) |  |
| data minimization | تقليل البيانات | ct-genai (ar17) |  |
| data representativeness | تمثيلية البيانات | ct-ai (ar4) |  |
| dataset constraint testing | اختبار قيود مجموعة البيانات | ct-ai (ar4) |  |
| declarative / imperative | تصريحي / أمري | IaC approaches (ar6) |  |
| depth-first | العمق أولا | CTAL-TM risk-based ordering (ar13) |  |
| disparate impact analysis | تحليل الأثر المتباين | ct-ai (ar4) |  |
| drift testing | اختبار الانجراف | ct-ai (ar4) |  |
| ECU | وحدة التحكم الإلكترونية (ECU) | abbr (ar16) |  |
| elapsed time | الزمن المنقضي |  (ar5) |  |
| enabling team | فريق التمكين |  (ar15) |  |
| end of line testing | اختبار نهاية خط الإنتاج |  (ar16) |  |
| environment model | نموذج البيئة |  (ar16) |  |
| epoch | حقبة | ct-ai (ar4) |  |
| execution success rate | معدل نجاح التنفيذ | ct-genai (ar17) |  |
| facade | الواجهة الموحدة | pattern; keep-EN on first use (ar2) |  |
| facilitation | التيسير |  (ar15) |  |
| failed deployment recovery time | زمن استعادة النشر الفاشل | DORA (ar6) |  |
| fault insertion unit (FIU) | وحدة إدخال الأعطال | HiL (ar16) |  |
| flow efficiency | كفاءة التدفق |  (ar15) |  |
| flow model | نموذج التدفق | pattern (ar2) |  |
| formative evaluation | التقييم التكويني |  (ar7) |  |
| foundation LLM | نموذج لغوي أساسي | ct-genai (ar17) |  |
| functional safety | السلامة الوظيفية | ISO 26262 (ar16) |  |
| general AI | الذكاء الاصطناعي العام | ct-ai (ar4) |  |
| heavyweight / lightweight technique | التقنيات الثقيلة / الخفيفة | CTAL-TM 1.3.5 (ar13) |  |
| highly recommended (++) | موصى بها بشدة |  (ar16) |  |
| hosted agent/image | وكيل/صورة مستضافة | Azure DevOps (ar8) |  |
| hyperparameter | معامل فائق | ct-ai (ar4) |  |
| implied trigger | المشغل الضمني | Azure DevOps (ar8) |  |
| instruction-tuned LLM | نموذج لغوي مضبوط على التعليمات | ct-genai (ar17) |  |
| inter-annotator agreement | الاتفاق بين واضعي التسميات | ct-ai (ar4) |  |
| invariance | الثبات | ct-ai (ar4) |  |
| label correctness testing | اختبار صحة التسميات | ct-ai (ar4) |  |
| Lead (mentor) | القائد | mentor-path: the Lead as mentor (ar12) |  |
| lead time | زمن الإنجاز الكلي | distinct from change lead time (ar15) |  |
| linear scripting | السكربتات الخطية | approach (ar2) |  |
| load generator | مولد الحمل | performance tools; used in ct-pt (ar5) |  |
| load management console | وحدة إدارة الحمل |  (ar5) |  |
| locked system | نظام مقفل | ct-ai (ar4) |  |
| malicious code generation | توليد الشيفرة الخبيثة | ct-genai (ar17) |  |
| margin of error | هامش الخطأ | ct-ai (ar4) |  |
| meta prompting | التوجيه الفوقي | ct-genai (ar17) |  |
| method table | جدول الطرق | ISO 26262 (ar16) |  |
| migration testing | اختبار الترحيل |  (ar16) |  |
| modeling (MBT) | النمذجة | used for creating MBT models (ar18) |  |
| monotonicity | الرتابة | ct-ai (ar4) |  |
| motivator / hygiene factor | عامل تحفيز / عامل صحي | Herzberg (ar13) |  |
| multimodal LLM | نموذج لغوي متعدد الوسائط | ct-genai (ar17) |  |
| narrow AI | الذكاء الاصطناعي الضيق | ct-ai (ar4) |  |
| neuron bias | الحد الثابت (bias) | ct-ai; avoids clash with AI bias التحيز (ar4) |  |
| neuron coverage | تغطية العصبون | ct-ai (ar4) |  |
| note-taker | مدون الملاحظات | usability test role (ar7) |  |
| observer | مراقب | stakeholder watching a usability session (ar7) |  |
| OEM | الشركة المصنعة للمركبات (OEM) | abbr (ar16) |  |
| offline MBT | MBT دون اتصال | generate first, execute later (ar18) |  |
| online MBT | MBT مع الاتصال | generate and execute together; on-the-fly = التنفيذ أثناء التشغيل (ar18) |  |
| opportunity cost | كلفة الفرصة البديلة | tool selection (ar13) |  |
| orchestration (agents) | الأوركسترة (تنسيق الوكلاء) | ct-genai (ar17) |  |
| packaging | التغليف | deployment risk category (ar2) |  |
| parameterisation (script) | تحويل القيم إلى معاملات | as in map; verb form used (ar5) |  |
| participant | مشارك | usability test (ar7) |  |
| percent complete and accurate | نسبة الاكتمال والدقة | abbr %C&A (ar15) |  |
| performance efficiency | كفاءة الأداء |  (ar5) |  |
| phase containment | احتواء المرحلة | defect statistics (ar13) |  |
| phase containment efficiency | كفاءة احتواء المرحلة | abbr PCE (ar15) |  |
| phased rollout | الطرح المرحلي |  (ar6) |  |
| Plan-Do-Check-Act | دورة التخطيط والتنفيذ والفحص والتصرف | abbr PDCA (ar15) |  |
| platform team | فريق المنصة |  (ar15) |  |
| point of control / point of observation | نقطة التحكم / نقطة المراقبة |  (ar16) |  |
| point of presence | نقطة حضور |  (ar5) |  |
| probe effect | أثر المجس | cost of measuring (ar5) |  |
| processing time | زمن المعالجة |  (ar15) |  |
| progressive delivery | التسليم التدريجي |  (ar6) |  |
| prompt pattern | نمط الموجه | ct-genai (ar17) |  |
| pseudonymization | الترميز المستعار | ct-genai (ar17) |  |
| psychological safety | الأمان النفسي |  (ar15) |  |
| quality assistance | مساندة الجودة | CT-ATLaS core concept (ar15) |  |
| quality coaching | التدريب الإرشادي على الجودة |  (ar15) |  |
| quality hunting | صيد الجودة | not bug hunting (صيد العيوب) (ar6) |  |
| quantization | التكميم | ct-ai (ar4) |  |
| random seed | بذرة عشوائية | ct-genai (ar17) |  |
| rating level (N/P/L/F) | مستوى التقييم | ASPICE (ar16) |  |
| reasoning error | خطأ استدلال | ct-genai (ar17) |  |
| reasoning LLM | نموذج لغوي استدلالي | ct-genai (ar17) |  |
| Recall cell | خلية الاستذكار | mentor-path weekly 15-min closed-book redo; not ML recall (الاسترجاع) (ar12) |  |
| relevance and contextual fit | الملاءمة والتوافق مع السياق | ct-genai (ar17) |  |
| request manipulation | التلاعب بالطلب | ct-genai (ar17) |  |
| requirements-based testing | الاختبار المبني على المتطلبات |  (ar16) |  |
| residual risk (as reported) | مخاطرة متبقية | map has المخاطرة المتبقية; used without article in headings (ar13) |  |
| retirement stage | مرحلة الإيقاف عن الخدمة |  (ar16) |  |
| retrospective (short form) | الاجتماع الاستعادي | map has اجتماع المراجعة الاستعادية; page used short form after first use (ar13) |  |
| retry-ability | قابلية إعادة المحاولة | Cypress, 05-tools/cypress.md (ar8) |  |
| rolling release | الإصدار المتدحرج |  (ar6) |  |
| safety goal | هدف السلامة |  (ar16) |  |
| safety lifecycle | دورة حياة السلامة |  (ar16) |  |
| selection criteria | معايير الاختيار | test selection criteria in MBT (ar18) |  |
| shadow testing | الاختبار الظلي | ct-ai (ar4) |  |
| shelf-ware | وثيقة مهملة على الرف |  (ar15) |  |
| single source of truth | مصدر واحد للحقيقة | abbr SSOT (ar6) |  |
| singleton | المفرد | pattern (ar2) |  |
| site reliability engineering | هندسة موثوقية المواقع | abbr SRE (ar6) |  |
| small language model (SLM) | نموذج لغوي صغير | abbr SLM; ct-genai (ar17) |  |
| software bill of materials | قائمة مكونات البرمجيات | abbr SBOM (ar6) |  |
| stakeholder matrix | مصفوفة أصحاب المصلحة | power-interest matrix; quadrants Latents/Promoters/Apathetics/Defenders kept as English gloss (ar13) |  |
| state (Mermaid state diagram label) | حالات بأسماء عربية عبر state "..." as Id | qa-workflow s6 (ar12) |  |
| state of the art | أحدث ما وصل إليه المجال |  (ar16) |  |
| steady state | الحالة المستقرة |  (ar5) |  |
| stop-and-fix | أوقف وأصلح | keep-EN: stop-and-fix (ar6) |  |
| stream-aligned team | فريق مرتبط بالتدفق | team type (ar15) |  |
| structured scripting | السكربتات المنظمة | approach (ar2) |  |
| summative evaluation | التقييم التجميعي |  (ar7) |  |
| super AI | الذكاء الاصطناعي الفائق | ct-ai (ar4) |  |
| superdomain | النطاق الرئيسي | Cypress (ar8) |  |
| synchronization point | نقطة التزامن |  (ar5) |  |
| system under test (SUT) | النظام قيد الاختبار | abbr SUT; used throughout ctal-tae (ar2) |  |
| systems thinking | التفكير النظمي |  (ar15) |  |
| TAS failure | إخفاق TAS | status value (ar2) |  |
| test adaptation | تكييف الاختبار | gTAA capability (ar2) |  |
| test histogram | المخطط التكراري للاختبارات | keep-EN on first use (ar2) |  |
| test structuring | هيكلة الاختبار | deployment risk category (ar2) |  |
| time behaviour | السلوك الزمني |  (ar5) |  |
| traceability, vertical / horizontal | التتبع الرأسي / الأفقي |  (ar16) |  |
| transaction | معاملة | performance sense: a unit of logical work (ar5) |  |
| user experience | تجربة المستخدم |  (ar7) |  |
| value stream mapping (VSM) | رسم تدفق القيمة |  (ar15) |  |
| value-driven organization | منظمة قائمة على القيمة |  (ar15) |  |
| vision-language model | نموذج الرؤية واللغة | ct-genai (ar17) |  |
| wait time | زمن الانتظار |  (ar15) |  |
| walking skeleton | هيكل عظمي يمشي | qa-workflow s7, first use with Latin gloss · alt «الهيكل العظمي العامل» (ar6) (ar12) |  |
| wall of confusion | جدار الالتباس |  (ar6) |  |
| wrapper | غلاف | SiL (ar16) |  |


## 3b. Later additions from the Arabic wave (2026-10-16, merged by the Lead)

One row per term a translator had to choose. Where two translators chose differently, the first is binding and the other is noted as `alt`.

| English | العربية | note | avoid |
|---|---|---|---|
| abuse case | حالة إساءة استخدام | CT-SEC (ar14) |  |
| assessment | التقييم | test process assessment (ar19) |  |
| asset | أصل | CT-SEC; plural أصول (ar14) |  |
| balanced scorecard | بطاقة الأداء المتوازن |  (ar19) |  |
| blast radius | نطاق الضرر | ct-ste (ar24) |  |
| brute force | القوة الغاشمة | CT-SEC (ar14) |  |
| causal analysis | التحليل السببي |  (ar19) |  |
| cause-and-effect (Ishikawa) diagram | مخطط السبب والأثر (إيشيكاوا) | ctel-tm-otm.md (ar22) |  |
| checkpoint | نقطة تحقق | TPI Next (ar19) |  |
| code coverage | تغطية الشيفرة |  (ar25) |  |
| codependent | الاعتماد المتبادل | transactional analysis context (ar19) |  |
| computer forensics | التحليل الجنائي الرقمي | CT-SEC (ar14) |  |
| content model | نموذج المحتوى | STEP, CTP (ar19) |  |
| continuous representation | التمثيل المستمر | CMMI/TPI Next (ar19) |  |
| convergence | التقارب | opened vs closed defects; ctel-tm-otm.md (ar22) |  |
| cost of ownership | كلفة الملكية |  (ar25) |  |
| cost of quality ratio | نسبة كلفة الجودة |  (ar19) |  |
| default deny | الرفض افتراضيا | CT-SEC (ar14) |  |
| defence in depth | الدفاع المتعدد الطبقات | CT-SEC (ar14) |  |
| Deming cycle | دورة ديمنغ | ar19: ctel-itp-atp (ar19) |  |
| destructive test | اختبار هدام | ct-ste (ar24) |  |
| dictionary attack | هجوم القاموس | CT-SEC (ar14) |  |
| DMZ | المنطقة المنزوعة السلاح (DMZ) | CT-SEC (ar14) |  |
| drop (delivery) | دفعة | vendor delivery in CTEL-TM-OTM; ctel-tm-otm.md (ar22) |  |
| due diligence | العناية الواجبة | CT-SEC (ar14) |  |
| effort slip | انزلاق الجهد |  (ar19) |  |
| firewall | جدار الحماية | CT-SEC; web application firewall = جدار حماية تطبيقات الويب (ar14) |  |
| fishbone diagram | مخطط عظم السمكة | Ishikawa (ar19) |  |
| floating licence | ترخيص عائم | concurrent-use count (ar25) |  |
| function point | نقطة وظيفة | ctel-tm-otm.md (ar22) |  |
| functional coverage | التغطية الوظيفية |  (ar25) |  |
| gap analysis | تحليل الفجوة |  (ar19) |  |
| hardening | تحصين النظام | CT-SEC; system hardening (ar14) |  |
| hide / avoid (vulnerability) | إخفاء / تفادي | ct-ste (ar24) |  |
| hourglass | الساعة الرملية | test distribution shape (ar25) |  |
| ice cream cone | مخروط الآيس كريم | test distribution shape (ar25) |  |
| information assurance | ضمان المعلومات | CT-SEC (ar14) |  |
| information security management system (ISMS) | نظام إدارة أمن المعلومات | abbr ISMS (ar24) |  |
| insider | مطلع من الداخل | CT-SEC (ar14) |  |
| intrusion detection | كشف التسلل | CT-SEC (ar14) |  |
| key area | مجال رئيسي | TPI Next (ar19) |  |
| lead-time slippage | انزلاق زمن الإنجاز |  (ar19) |  |
| least privilege | أقل الصلاحيات | CT-SEC (ar14) |  |
| mainframe | حاسوب مركزي |  (ar25) |  |
| malware | البرمجيات الخبيثة | CT-SEC (ar14) |  |
| maturity matrix | مصفوفة النضج | TPI Next (ar19) |  |
| microsegmentation | التجزئة الدقيقة | ct-ste (ar24) |  |
| microservices | خدمات مصغرة |  (ar25) |  |
| normative / informative | معياري (إلزامي) / إرشادي (اختياري) | CT-SEC (ar14) |  |
| obfuscation | التعتيم | CT-SEC; data obfuscation = تعتيم البيانات (ar14) |  |
| orphan account | حساب يتيم | ct-ste (ar24) |  |
| Pareto analysis | تحليل باريتو |  (ar19) |  |
| pass-fail ratio | نسبة النجاح إلى الفشل |  (ar25) |  |
| phishing | التصيد الاحتيالي | CT-SEC; spear phishing = التصيد الموجه (ar14) |  |
| pre-conceived solution | حل مسبق الصياغة |  (ar19) |  |
| privilege escalation | رفع الصلاحيات | CT-SEC · alt «تصعيد الامتيازات» (ar24) (ar14) |  |
| process model | نموذج العملية | vs content model (ar19) |  |
| rainbow tables | جداول قوس قزح | ct-ste (ar24) |  |
| ransomware | برمجيات الفدية | CT-SEC (ar14) |  |
| recertification | إعادة الاعتماد | ct-ste (ar24) |  |
| reconciliation (IAM) | المطابقة | ct-ste (ar24) |  |
| reconnaissance | الاستطلاع | CT-SEC; passive = سلبي, active = نشط (ar14) |  |
| remediation | المعالجة المقترحة | CT-SEC (ar14) |  |
| requirements traceability matrix | مصفوفة تتبع المتطلبات |  (ar25) |  |
| responsible disclosure | الإفصاح المسؤول | ct-ste (ar24) |  |
| runtime licence | ترخيص وقت التشغيل | charged by execution time (ar25) |  |
| salting | إضافة الملح | CT-SEC (ar14) |  |
| script kiddie | مبتدئ هجمات | keep-EN on first use (ar24) |  |
| security audit | تدقيق الأمان | ct-ste (ar24) |  |
| Shewhart chart | مخطط شيوارت | ctel-tm-otm.md (ar22) |  |
| signature-based / behaviour-based | قائم على التواقيع / قائم على السلوك | CT-SEC (ar14) |  |
| social engineering | الهندسة الاجتماعية | CT-SEC (ar14) |  |
| solution analysis | تحليل الحلول |  (ar19) |  |
| sponsor | الراعي |  (ar19) |  |
| staged representation | التمثيل المرحلي | CMMI/TMMi (ar19) |  |
| steering committee | اللجنة التوجيهية | ctel-tm-otm.md (ar22) |  |
| subject-matter expert | خبير في المجال |  (ar25) |  |
| SUT (system under test) | النظام قيد الاختبار | abbr SUT (ar25) |  |
| terminal emulation | محاكاة الطرفية |  (ar25) |  |
| tipping point | نقطة التحول |  (ar19) |  |
| trigger date | تاريخ المشغل | risk contingency start date; ctel-tm-otm.md (ar22) |  |
| turn-key | جاهز بالكامل (turn-key) | vendor delivers tested product; ctel-tm-otm.md (ar22) |  |
| turning point (ROI) | نقطة التحول |  (ar25) |  |
| umbrella | المظلة | test distribution shape (ar25) |  |
| variance | الانحراف | plan vs actual; ctel-tm-otm.md (ar22) |  |
| view of quality | منظور الجودة | product/manufacturing/user/value/transcendent = المنتج/التصنيع/المستخدم/القيمة/المتعالي (ar19) |  |
| virtual patching | الترقيع الافتراضي | ct-ste (ar24) |  |
| vulnerability demarcation | تحديد نطاق الثغرة | ct-ste (ar24) |  |
| waterfall | الشلال | lifecycle model (ar25) |  |
| weakness (CWE) | نقطة ضعف | plural نقاط ضعف; ct-ste (ar24) |  |
| zero trust | الثقة الصفرية | keep-EN on first use; page ct-ste (ar24) |  |

## Amendments

- 2026-10-16 (Lead): section 2.0 reader labels and tuning/precision split, after council round 3 (publisher) and reviser B found up to 5 renderings per label.

- 2026-10-16 (Lead): merged 91 terms from research/terms-prop/*.tsv into section 3.

- 2026-10-16 (Lead): merged 158 terms from research/terms-prop/*.tsv into section 3.

- 2026-10-16 (Lead): removed «فعل» from the `avoid` column of "action": as a substring it flagged correct words («الفعلي»، «فعلا»، «يفعله») and pushed translators into worse wording.

| Version | Date | Change |
|---|---|---|
| 2 | 2026-10-16 | Added the `avoid` column to every table (6 rows filled: test case, validation, action, velocity, sprint, bug) so the pair gate `--terms` has rules. Added Amendments and Proposals. |
| 1 | 2026-10-15 | First authoritative term map (807 terms, 15 style rules). |

## Proposals

Translators never edit this file. A translator who needs a new term or an `avoid` variant writes `research/terms-prop/<slug>.tsv` (columns: English, العربية, note, avoid, page where it arose). The Lead merges the proposals after a wave, bumps the version line, and logs the change under Amendments.

