# Certified Tester Usability Testing (CT-UT) — Version 2018

> **Status:** current status not confirmed. The official page lists the syllabus "v1.0 2018" and sample exams under Download Materials [KB#204], but it does not use the word "current", so re-check on istqb.org before booking. The product exists under the name "Certified Tester Usability Testing (CT-UT)" [KB#201].
> **Level:** Foundation Level specialist-stream certification, not Advanced [KB#222]   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 40 questions, pass mark 26, 60 minutes [KB#206] [KB#208] [KB#209]
> - explain usability, user experience and accessibility, and compare how each is evaluated (K2)
> - analyse a project and name the types of usability, user experience, accessibility and project risk (K4)
> - analyse an application with a heuristic evaluation against a checklist (K4)
> - define a simple usability test task with its criteria (K3)
> - review a usability test report and apply reporting best practices to a set of results (K3)
> - explain how a test is planned, run, analysed and reported, and who does what (K2)
> - select the evaluation method that fits a given project (K4)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / version / release date | Certified Tester Usability Testing (CT-UT) · "Version 2018" (the page labels the download "v1.0 2018", the PDF says "Version 2018") · GA release 8 July 2018 | [KB#201] [KB#202] [KB#203] |
| Prerequisite | Certified Tester Foundation Level (CTFL) certificate | [KB#205] |
| Exam | 40 questions · 40 points · pass mark 26 · 60 minutes, plus 25 percent for non-native-language candidates | [KB#206] [KB#207] [KB#208] [KB#209] |
| Pass rule | 26 / 40 = 65% [calc] | [calc] |
| Extra time | 75 minutes for a non-native-language candidate (60 x 1.25 [calc]) | [calc] |
| Recommended training time | no single total is printed: the syllabus gives minutes per learning objective and per chapter heading [KB#221]; the eight chapter headings add up to 845 minutes (200 + 80 + 105 + 90 + 270 + 30 + 40 + 30 [calc]) | [KB#221] [calc] |
| Business outcomes | UTFL-1 to UTFL-6 | [KB#220] |
| Learning objectives | 35 in total: 29 K2, 3 K3, 3 K4 (counted from this book's objective entries, section 3 [calc]; the syllabus prints no total) | [calc] |
| Exam questions per chapter | not confirmed (no verified entry gives the exam table for this certification) | not confirmed |

Two things to remember now: the pass mark is **26 of 40** [calc], and only **six objectives are applied** [calc]: three K3 (define a task, review a report, apply reporting best practice) and three K4 (analyse project risks, analyse by heuristic evaluation, select methods). The rest is K2 "understand".

## 2. Who it is for, and how to study this page
A product can match its specification perfectly and still lose customers because people cannot work out how to use it. Usability testing is how a QA engineer finds that class of defect, before abandoned shopping carts or the support queue find it for you. CT-UT is for testers, business analysts, designers and developers who already hold the Foundation certificate and want a repeatable method: review a screen against heuristics, plan and moderate a test, measure satisfaction with a standard questionnaire, and convince a sceptical manager with evidence. It also covers accessibility basics (conformance levels, legal duties), which is increasingly a contractual requirement.

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape.
2. Work through the Core concepts section chapter by chapter. Each objective has its own heading with its id, so a bank item can point straight to it.
3. Do the Try it and Now alone blocks with a pencil and check them against the answer key in section 9 only afterwards.
4. Sit the mock in the practice bank (practice/ct-ut.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book. The calendar in section 9 says when.

## 3. Syllabus map
The syllabus has eight chapters [KB#210]. Minutes are the chapter-heading times. The syllabus uses four K-levels: K1 Remember, K2 Understand, K3 Apply, K4 Analyze [KB#223].

| Ch. | Title | Minutes | Share of 845 [calc] |
|---|---|---|---|
| 1 | Basic Concepts | 200 [KB#211] | 23.7% [calc] |
| 2 | Risks in Usability, User Experience and Accessibility | 80 [KB#212] | 9.5% [calc] |
| 3 | Usability and Accessibility Standards | 105 [KB#213] | 12.4% [calc] |
| 4 | Usability Reviews | 90 [KB#214] | 10.7% [calc] |
| 5 | Usability Testing | 270 [KB#215] | 32.0% [calc] |
| 6 | User Surveys | 30 [KB#216] | 3.6% [calc] |
| 7 | Selecting Appropriate Methods | 40 [KB#217] | 4.7% [calc] |
| 8 | Summary of Roles and Responsibilities | 30 [KB#218] | 3.6% [calc] |

Shares are rounded to one decimal. The exam's question count per chapter is not confirmed, so the minutes are the only guide to weight; the applied objectives sit in the risk, review, testing and method-selection chapters.

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| UTFL-1.1.1 | K2 | Understand the concepts of usability, user experience and accessibility | [KB#1238] |
| UTFL-1.1.2 | K2 | Understand the objectives of usability, user experience and accessibility evaluation | [KB#1239] |
| UTFL-1.2.1 | K2 | Compare usability, user experience and accessibility evaluation | [KB#1240] |
| UTFL-1.2.2 | K2 | Understand the three approaches to evaluation: usability review, usability testing and quantitative user surveys for satisfaction measurement | [KB#1241] |
| UTFL-1.2.3 | K2 | Understand the differences between formative (qualitative) and summative (quantitative) usability evaluation | [KB#1242] |
| UTFL-1.3.1 | K2 | Understand the key elements of human-centered evaluation | [KB#1243] |
| UTFL-1.3.2 | K2 | Understand the human-centered design process | [KB#1244] |
| UTFL-1.3.3 | K2 | Understand the usability evaluation approaches that work well in agile software development lifecycles | [KB#1245] |
| UTFL-2.2.1 | K2 | Understand typical usability, user experience, and accessibility risks | [KB#1246] |
| UTFL-2.2.2 | K4 | Analyze a given project at the design or evaluation stage, and identify the types of usability risks that are likely to occur | [KB#1247] |
| UTFL-3.1.1 | K2 | Understand the general content and applicability of ISO usability standards and manufacturer guidelines to particular types of project/application | [KB#1248] |
| UTFL-3.2.1 | K2 | Understand the general content and applicability of ISO 9241-171 (Software Accessibility) and the Web Content Accessibility Guidelines (WCAG) 2.0 to particular types of project and applications | [KB#1249] |
| UTFL-3.2.2 | K2 | Understand the general content of accessibility legislation (UK Equality Act 2010 and Americans with Disabilities Act) | [KB#1250] |
| UTFL-4.1.1 | K2 | Understand usability review as a method for evaluating usability, user experience and accessibility | [KB#1251] |
| UTFL-4.2.1 | K2 | Understand the differences between informal usability review and expert usability review | [KB#1252] |
| UTFL-4.2.2 | K4 | Analyze the usability aspects of a software application using the usability review method "heuristic evaluation" according to a checklist provided in the syllabus | [KB#1253] |
| UTFL-5.2.1 | K2 | Understand the principal steps in the usability testing approach | [KB#1254] |
| UTFL-5.3.1 | K2 | Understand the content of a usability test plan | [KB#1255] |
| UTFL-5.3.2 | K2 | Understand the content of a usability test script | [KB#1256] |
| UTFL-5.3.3 | K3 | Define a simple usability test task for a given project | [KB#1257] |
| UTFL-5.3.4 | K2 | Understand considerations to be applied when deciding on a location for usability tests | [KB#1258] |
| UTFL-5.3.5 | K2 | Understand the advantages and disadvantages of a usability test lab | [KB#1259] |
| UTFL-5.4.1 | K2 | Understand the key activities in a usability test session | [KB#1260] |
| UTFL-5.5.1 | K2 | Understand the procedure to apply for analyzing findings from a usability test | [KB#1261] |
| UTFL-5.5.2 | K2 | Understand the classifications and ratings for usability findings | [KB#1262] |
| UTFL-5.6.1 | K3 | Review a usability test report for a given project | [KB#1263] |
| UTFL-5.6.2 | K2 | Understand how to overcome internal resistance to usability findings | [KB#1264] |
| UTFL-5.6.3 | K3 | Apply a given list of best practices to report and communicate results | [KB#1265] |
| UTFL-5.7.1 | K2 | Understand the quality control activities for a usability test | [KB#1266] |
| UTFL-5.8.1 | K2 | Understand the most frequent and serious mistakes in usability testing | [KB#1267] |
| UTFL-6.2.1 | K2 | Understand the purpose and approach adopted in user surveys | [KB#1268] |
| UTFL-6.3.1 | K2 | Understand the principal content and objectives of the public user questionnaires SUS, SUMI and WAMMI | [KB#1269] |
| UTFL-7.1.1 | K4 | Select appropriate method(s) for verifying and validating usability, user experience and accessibility in a given project | [KB#1270] |
| UTFL-8.1.1 | K2 | Understand the principal tasks and responsibilities of the Usability Tester | [KB#1271] |
| UTFL-8.2.1 | K2 | Understand the principal tasks and responsibilities of the Moderator and the Note-Taker | [KB#1272] |

## 4. Core concepts, explained
Each objective has its own heading with its id, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. Each chapter opens with its length and an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The applied objectives carry a Worked example, a Try it and a Now alone block, in that order, and their answers are in the Answer key of the Exam preparation section.

**Chapter 1: Basic Concepts (200 minutes) [KB#211]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Usability / user experience | Usability is effectiveness, efficiency and satisfaction for specified users, goals and context; user experience is the wider perception and response before, during and after use. |
| Usability / accessibility | Usability is about specified users; accessibility is use by people with the widest range of characteristics and capabilities. |
| Formative / summative | Formative runs early to find and fix design problems; summative runs late and measures against requirements. |
| Qualitative / quantitative | Qualitative finds and explains problems; quantitative produces numbers. |
| Effectiveness / efficiency / satisfaction | Does it do what I want; does it solve my tasks quickly; do I feel comfortable using it. |

### UTFL-1.1.1 Concepts of usability, user experience and accessibility (K2) {#UTFL-1.1.1}
Syllabus objective [KB#1238].

**Usability** (the syllabus follows the ISO human-centred-design wording) is the extent to which specified users can achieve specified goals with effectiveness, efficiency and satisfaction in a specified context of use. The context of use has four parts: users, tasks, equipment and environment. **User experience** is a person's perceptions and responses resulting from use or anticipated use: emotions, beliefs, preferences, behaviours and accomplishments, before, during and after use. It is shaped by brand image, presentation, functionality, performance, helpfulness, learnability, the user's own state and the context. **Accessibility** is the degree to which a product can be used by people with the widest range of characteristics and capabilities. A usability problem is a defect that makes it hard to perform tasks through the user interface; in safety-critical systems such problems can injure people.

### UTFL-1.1.2 Objectives of the evaluation (K2) {#UTFL-1.1.2}
Syllabus objective [KB#1239].

Evaluation exists to find out whether specified users can reach their goals and to expose what stops them. For usability the target is effectiveness, efficiency and satisfaction; for user experience, the perceptions and responses around the whole interaction; for accessibility, whether people with a wide range of abilities and assistive technology can use the product. The aim is to find problems early enough to fix them, and to give evidence for decisions rather than opinions.

### UTFL-1.2.1 Compare usability, user experience and accessibility evaluation (K2) {#UTFL-1.2.1}
Syllabus objective [KB#1240].

Usability evaluation asks whether the task can be done and how well; it can be measured. User experience evaluation looks wider and later, at emotions and the surrounding artefacts such as support, documentation and delivery messages, so it leans on observation and surveys. Accessibility evaluation checks the product against conformance levels and with assistive technology, and its acceptance criteria are often legal or contractual. The three overlap: a keyboard trap is an accessibility defect and also a usability problem.

### UTFL-1.2.2 The three approaches to evaluation (K2) {#UTFL-1.2.2}
Syllabus objective [KB#1241].

Three activities do the work. **Usability reviews** are done by people looking at the product (chapter on reviews). **Usability testing** watches representative users attempt tasks (chapter on testing). **Quantitative user surveys** measure satisfaction by questionnaire (chapter on surveys). Reviews are fastest and need no users; tests show what users can actually accomplish; surveys give a number you can benchmark.

### UTFL-1.2.3 Formative and summative evaluation (K2) {#UTFL-1.2.3}
Syllabus objective [KB#1242].

**Formative** (exploratory, qualitative) evaluation runs early on prototypes and designs to find and fix usability design problems. **Summative** (quantitative) evaluation runs late and measures effectiveness, efficiency or satisfaction against usability requirements. The question to ask is "are we still shaping the design, or proving it meets a target?"

### UTFL-1.3.1 Key elements of human-centered evaluation (K2) {#UTFL-1.3.1}
Syllabus objective [KB#1243].

The syllabus names three key elements on which human-centered design activities are based. **Users**: observe and interview users in their work environment and involve them throughout the design stage, directly or through representative users (in agile teams usually the product owners). **Evaluation**: do usability evaluation on the product at any time, from early analysis through delivery and beyond, on a prototype or on the finished product; evaluating in the design phase is cost effective because problems are found early. **Iterations**: iterate between design and evaluation. For a tester it follows that usability requirements are written in terms of users and goals, so evidence must come from users or realistic stand-ins.

### UTFL-1.3.2 The human-centered design process (K2) {#UTFL-1.3.2}
Syllabus objective [KB#1244].

The syllabus summarises the human-centered design process as four moves: **analyze** (talk with people and discover what the problem is, understand and specify the context of use), **design** (prototype what you assume is a solution, after specifying testable user requirements), **evaluate** (watch people use the prototype and learn from them, by usability review, think-aloud testing and user surveys) and **iterate** (repeat until the usability requirements are achieved). The most frequent iterations are between producing design solutions and evaluating them, using prototypes that range from paper sketches to software under design.

### UTFL-1.3.3 Evaluation in agile lifecycles (K2) {#UTFL-1.3.3}
Syllabus objective [KB#1245].

Agile teams need evaluation that fits a short iteration. The syllabus names RITE (change the interface as soon as a problem and its fix are clear, even after one participant), quick sessions at a café or conference that run under a quarter of an hour with think-aloud, usability testing on a fixed day every week, and reviews, which need no recruited participants.

**Chapter 2: Risks in Usability, User Experience and Accessibility (80 minutes) [KB#212]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Usability risk / user experience risk | Usability risks concern completing tasks (returns, support load, resistance to a mandatory tool); user experience risks concern the wider journey (cart abandonment, poor documentation or delivery messages). |
| Accessibility risk / project risk | Accessibility risk is about regulation and assistive technology; project risk is about the team (too few specialists, low usability maturity, findings dismissed as subjective). |
| Risk of the product / risk of the evaluation | The first threatens users or revenue; the second threatens the evaluation itself, for example no budget for participants. |

### UTFL-2.2.1 Typical risks (K2) {#UTFL-2.2.1}
Syllabus objective [KB#1246].

Usability risks: users will not buy or use the product, return it, flood support, complain on social media (brand equity falls), resist a mandatory work tool (stress, lower productivity), or the owner faces liability for a deceptive or poorly designed interface. User experience risks include cart abandonment, mobile-payment drop-off and poor surrounding artefacts (support, documentation, delivery communication). Accessibility risks: violating regulations and incompatibility with assistive technology. Project risks: too few usability specialists, low usability maturity, and management dismissing findings as "subjective".

### UTFL-2.2.2 Analyze a project for usability risks (K4) {#UTFL-2.2.2}
Syllabus objective [KB#1247].

Analysis means separating a project description into its parts and naming the risk type of each. Read the description for four cues: who the users are and whether use is voluntary (usability), what happens around the screen (user experience), who might be excluded or regulated (accessibility), and who will do and defend the evaluation (project). Then rank by likelihood and impact so the evaluation effort goes where the damage would be.

*Worked example.* A fictional library app lets citizens renew cards and pay fines. Many users are older adults, some use screen readers, and the team has one part-time designer.
- Older adults cannot find "Renew": usability risk (task not completed, calls to the library).
- Payment screen has no confirmation, users leave: user experience risk (payment drop-off).
- Buttons have no text labels for screen readers: accessibility risk (regulation, assistive technology).
- One part-time designer, managers call findings opinions: project risk (too few specialists, low maturity).
- Rank: accessibility and payment first (legal exposure and lost revenue), then renewal, then staffing.

*Try it.* A scheduling tool is made mandatory for all nurses in a hospital. It is still a prototype, the team has no usability specialist, and the project manager says usability is subjective. The first risk is given: nurses are stressed and slowed by a tool they cannot avoid (usability risk, mandatory work tool). Finish: name two more risks and give the type of each.

*Now alone.* A concert ticket shop sees many abandoned carts on mobile payment, its delivery emails confuse buyers, its only help is a video without captions, and one tester can spare two days. List every risk you can find, give each its type and say which one you would evaluate first and why.

**Chapter 3: Usability and Accessibility Standards (105 minutes) [KB#213]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| ISO usability standard / manufacturer guideline | ISO texts are generic standards for process, dialogue and reporting; a manufacturer guideline (Apple, Android, Microsoft Windows, SAP) is a design reference for one platform. |
| ISO software accessibility standard / WCAG | The ISO standard covers software accessibility guidelines; WCAG, from W3C, covers web content and has conformance levels A, AA and AAA. |
| WCAG level A / AA / AAA | A is the highest impact and easiest to implement; AA may touch presentation or business logic; AAA is specialised and can be costly. |
| Standard / legislation | A standard is voluntary until a contract names it; legislation (for example the UK Equality Act and the Americans with Disabilities Act) is binding. |

### UTFL-3.1.1 ISO usability standards and manufacturer guidelines (K2) {#UTFL-3.1.1}
Syllabus objective [KB#1248].

There is currently no ISO standard for usability evaluation or testing itself, the syllabus says. The relevant ISO texts cover the dialogue principles (suitability for the task, self-descriptiveness, conformity with user expectations, suitability for learning, controllability, error tolerance, suitability for individualisation), human-centred design, and a common industry format for reporting usability evaluations; their numbers are listed in the Sources section. Manufacturer guidelines are practical for one platform: pick the guideline of the platform the product ships on.

### UTFL-3.2.1 ISO software accessibility and WCAG (K2) {#UTFL-3.2.1}
Syllabus objective [KB#1249].

The ISO software accessibility standard named in the objective has over a hundred guidelines for software. WCAG is published by W3C/WAI and has three conformance levels. Level A: high impact, easiest to implement, for example text alternatives for non-text content and keyboard operability. Level AA: may touch presentation or business logic, for example text that resizes without loss. Level AAA: specialised and can be costly. The syllabus is built on WCAG version 2.0 [KB#1249]; newer versions exist, so check which one your contract names.

### UTFL-3.2.2 Accessibility legislation (K2) {#UTFL-3.2.2}
Syllabus objective [KB#1250].

The syllabus names the UK Equality Act and the Americans with Disabilities Act. Under the UK act, level A is generally regarded as the minimum for legal obligations, while some regard AA as the proper minimum. For a tester the practical consequence is to ask which law and which WCAG level the contract names before choosing the accessibility checks.

**Chapter 4: Usability Reviews (90 minutes) [KB#214]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Informal review / expert review | Informal needs no formal qualification and rests on opinion and experience; expert is an informal review whose reviewers are recognised experts. |
| Expert review / heuristic evaluation | A heuristic evaluation is an expert review that compares the interface to a fixed list of about ten heuristics. |
| Finding / consensus finding | Each reviewer records findings alone; only those that survive the consensus meeting enter the report. |
| Review / usability test | A review shows what reviewers think; a test shows what users accomplish. |

### UTFL-4.1.1 Usability review as a method (K2) {#UTFL-4.1.1}
Syllabus objective [KB#1251].

A usability review is a six-step process. First, prepare: goals with stakeholders, method, reviewers. Second, optionally the author presents the application to inform, carefully avoiding bias. Third, reviewers evaluate **alone** and write findings, asking who the users are and what their goals are. Fourth, they meet and reach **consensus**: findings peculiar to one reviewer are dropped. Fifth, present the majority-agreed findings. Sixth, one reviewer writes the report. Its strengths are speed (days) and no need for users; its challenge is that findings can be dismissed as opinions.

### UTFL-4.2.1 Informal and expert review (K2) {#UTFL-4.2.1}
Syllabus objective [KB#1252].

An **informal** review rests on the judgment of one or more reviewers who examine or use the product to find potential usability problems; it is often based on opinion, personal experience and common sense, and no formal usability qualification is required, although some usability experience or domain knowledge helps. An **expert** review is an informal review in which the reviewers are experts, meaning people recognised by independent peers as usability or subject matter experts; it rests on extensive experience, mainly from tests, and introspection. Combining an expert review with a heuristic evaluation reduces the risk of missing something.

### UTFL-4.2.2 Analyze an application by heuristic evaluation (K4) {#UTFL-4.2.2}
Syllabus objective [KB#1253].

Compare the interface with the ten heuristics of the syllabus checklist: visibility of system status; match between system and the real world; user control and freedom; consistency and standards; error prevention; recognition rather than recall; flexibility and efficiency of use; aesthetic and minimalist design; help users recognise, diagnose and recover from errors; help and documentation. For every deviation record where, which heuristic, and a severity (scale in the findings objective). Analysis means you separate the observation from the interpretation: "no change for five seconds after Confirm" is the observation, "visibility of system status" the interpretation.

*Worked example.* A fictional "Book a visit" form is reviewed by one of three reviewers.
- After pressing Confirm the page shows no change for five seconds: visibility of system status, Major.
- Error text reads "ERR_4021": help users recognise, diagnose and recover from errors, Major.
- The date field accepts 31/02/2026 and fails only after submit: error prevention, Major.
- The field is labelled "Cohort ID" but users say "Class number": match between system and the real world, Minor.
- No way back from step 3 without losing step 2 data: user control and freedom, Critical because users give up.
- With three reviewers only findings recorded by at least two of them go into the report.

*Try it.* Three observations on a checkout page. (1) Help text is only a 40-page PDF with no search. (2) The delete-account button sits right next to Save and is the same colour. (3) The same action is called "Basket" on one page and "Cart" on another. First mapping given: observation 1 violates help and documentation. Finish: map observations 2 and 3 to a heuristic each and propose a severity.

*Now alone.* Map each observation to the heuristic it violates: a) after a failed login the form clears the username as well; b) the user must remember a six-digit code from the previous screen to continue; c) a progress spinner never appears during a long upload; d) a power user cannot skip the tutorial or use a shortcut; e) the page shows a dense wall of decorative banners around the one button that matters.

**Chapter 5: Usability Testing (270 minutes) [KB#215]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Moderator / note-taker | The moderator is the only person who talks to the participant; the note-taker records observations and does not coach. |
| Participant / observer | The participant is a representative user; observers are stakeholders who watch without interfering. |
| Test plan / script | The plan is one or two pages for stakeholders (goals, users, schedule, cost); the script is what the moderator reads and follows in the session. |
| Finding classes | Usability problem (needs a severity), positive finding, good idea, functional problem (a defect for the tracker). |
| Frequency / impact / persistence | How many users hit it; how bad it is when they do; how quickly users learn to avoid it. |
| Lab / remote / unmoderated | A lab gives control and observation; remote reaches users where they are; unmoderated is cheap but cannot probe. |

### UTFL-5.2.1 The principal steps of usability testing (K2) {#UTFL-5.2.1}
Syllabus objective [KB#1254].

Three principal steps: **prepare** (plan, recruit, script, tasks, pilot session); **conduct** the sessions (prepare the session, briefing, pre-session interview, moderate, post-session interview); **communicate** (analyse findings, report, sell the findings to stakeholders). Results of a test show what representative users can accomplish.

### UTFL-5.3.1 The usability test plan (K2) {#UTFL-5.3.1}
Syllabus objective [KB#1255].

The plan is short, one or two pages. It covers goals (assess whether requirements are met, uncover problems and, unique to testing, demonstrate to stakeholders that serious problems exist), user groups, roles present, a reference to the usability requirements, techniques such as think-aloud, number of participants, schedule and session length, the responsible moderator, a resource and cost estimate, the location, and how findings will be communicated.

### UTFL-5.3.2 The usability test script (K2) {#UTFL-5.3.2}
Syllabus objective [KB#1256].

The script is the moderator's checklist for the test: activities for preparing the session before the participant arrives, the briefing instructions, the pre-session interview questions, the usability test tasks, and the post-session interview questions. It is a document specifying a sequence of actions for running the test, so every participant gets the same treatment and results can be compared.

### UTFL-5.3.3 Define a usability test task (K3) {#UTFL-5.3.3}
Syllabus objective [KB#1257].

A good task matches the test goals, is meaningful to the participant (ordering a product rather than "change your password") and is relevant to stakeholders. It records the exact wording handed to the participant, the preconditions, the justification, the data given, and completion or abandonment criteria. Ordering rules: start with a simple task so the participant has a quick success, put essential tasks before less important ones, keep a logical order (order something before cancelling it), avoid dependent tasks, and end with a simple task.

*Worked example.* Bad task: "Is the design of the home page appropriate for the online CD shop?" It asks for an opinion, not for what users can accomplish.
- Wording: "You want to buy the album Blue Hours for your sister's birthday and have it delivered to 12 Palm Street by Friday. Please do that."
- Preconditions: user logged out; the album in stock.
- Data: a test credit card and the delivery address.
- Completion: order confirmation page shows a delivery date no later than Friday.
- Abandonment: the participant gives up, or 8 minutes pass.

*Try it.* Goal: find out whether library members can reserve a book that is out on loan. Given so far: the task is "Reserve the novel The Quiet River, which is out on loan, so that you are told when it is back." Finish: add the precondition, the data the participant needs, one completion criterion and one abandonment criterion.

*Now alone.* A food-delivery app wants to know whether returning customers can re-order their last meal. Write one complete task (wording, preconditions, data, completion criterion, abandonment criterion) and say where in a five-task session it belongs and why.

### UTFL-5.3.4 Test location (K2) {#UTFL-5.3.4}
Syllabus objective [KB#1258].

The syllabus gives these examples of locations: a dedicated usability lab, two office rooms connected by a video link, an office room, a room where the participant lives or works, and a public place such as a cafe (most often for quick sessions of ten minutes or less). The point to check is the observers: they must be able to discuss, debate and come and go freely without disturbing the test, because the primary users of a usability test session are the observers. Letting observers watch from their desks by screen sharing is possible but less desirable, since the interaction with other stakeholders is lost.

### UTFL-5.3.5 The usability test lab (K2) {#UTFL-5.3.5}
Syllabus objective [KB#1259].

A lab is two or more specially equipped rooms: a test room where the participant sits and an observation room where observers and note-takers watch, often through a one-way mirror, with monitors showing the participant's face and screen. Advantages: observers can watch together and easily, sessions run under similar conditions, are easy to video record, observers can enter and leave, and management can show visitors a commitment to usability. Disadvantages: the context is artificial, and the lab is expensive to set up and maintain.

### UTFL-5.4.1 Key activities in a test session (K2) {#UTFL-5.4.1}
Syllabus objective [KB#1260].

The key activities, in order: preparation of the session (the moderator prepares hardware, product and tasks before the participant arrives); briefing with pre-session instructions (purpose, and the participant's role and contribution); the pre-session interview (background and earlier experience with the product); moderation (the participant solves the tasks and is encouraged to think aloud, the moderator quietly observes and guides only if the participant gets completely stuck, usually by moving to the next task); and the post-session interview (impressions, with the key questions about the two or three things liked most and the two or three most in need of improvement). A pilot session first checks the script and setup; real users are best as pilot participants, colleagues are acceptable, and the people who designed the product are not.

### UTFL-5.5.1 Analyzing the findings (K2) {#UTFL-5.5.1}
Syllabus objective [KB#1261].

During the sessions the note-taker records observations. After each session the moderator and note-taker hold a candid discussion. After all sessions each of them extracts a list of usability findings and a shorter list of positive findings, the lists are merged into a common list, problems are logged in the defect tracker and followed to resolution, with re-testing if the solution is risky. The counts in the syllabus are rules of thumb: a report must remain usable, so the moderator prioritises instead of listing every observation.

### UTFL-5.5.2 Classifying and rating findings (K2) {#UTFL-5.5.2}
Syllabus objective [KB#1262].

Classify each finding: **usability problem** (needs a severity), **positive finding**, **good idea**, **functional problem** (a defect). The severity scale: **Minor** (minor dissatisfaction, noticeable delays, superficial difficulties), **Major** (substantial delays or moderate dissatisfaction), **Critical** (participants gave up; showstopper), **Catastrophic** (existential threat, potentially life-threatening or substantial financial damage). Three parameters influence the rating: frequency, impact and persistence.

### UTFL-5.6.1 Review a usability test report (K3) {#UTFL-5.6.1}
Syllabus objective [KB#1263].

Reviewing a report means checking it against the syllabus rules. A report has a short executive summary at the start, findings with a classification and severity rating, a header and description for each, general statements supported by at least two examples, optional participant quotes and recommendations, positive findings, and the other required sections (objectives, purpose, evaluation method, contacts). Best practices: a maximum of twenty-five findings and twenty pages, a one-page summary, crisp descriptions, no transcripts, no recruitment details, and opinions reported only if a majority of participants expressed them spontaneously.

*Worked example.* Fictional report excerpt for a clinic app. The review turns each flaw into a corrective comment.
- "The app feels dated." (one participant) → opinion from one person; not a finding.
- "Error messages are unhelpful." → a general claim with no example; needs at least two examples and a quote.
- The report lists all problems in the order they were found → no prioritisation; sort by severity.
- There is no executive summary → add a one-page summary.
- Every problem is marked "high" → severities carry no information; rate by frequency, impact and persistence.
- No positive findings → add what works, so the team keeps it.

*Try it.* Excerpt: "Users loved the new design. Task three failed. Participants should have read the help page." The first flaw is given: "loved" is a general claim without count or quote. Finish: name two more flaws and the correction for each.

*Now alone.* Review this excerpt and list every flaw with its correction: "Eight people took part, all colleagues of the developer. We found nearly all the problems the product has. The login problem is critical, the colour problem is critical, the search problem is critical. Recommendation: redesign everything."

### UTFL-5.6.2 Overcoming resistance to findings (K2) {#UTFL-5.6.2}
Syllabus objective [KB#1264].

The syllabus says stakeholders who are not usability professionals often need to be convinced, and some take findings personally; where usability maturity is low, performing a test and selling its findings may be the only way to make the consequences visible. Involve stakeholders so they buy in: in the risk assessment, in writing and reviewing the plan, script and tasks, in defining the participant profile and recruitment, and in reviewing the report; invite and encourage them to observe, at convenient times and places, preferably as a group. Manage the exchange of opinions in reviews so that facts, not the loudest opinion, decide. Positive findings give a balanced view and make problems easier to accept. In agile teams the product owner takes part in the evaluation.

### UTFL-5.6.3 Apply reporting best practices (K3) {#UTFL-5.6.3}
Syllabus objective [KB#1265].

Apply the best-practice table when you turn raw results into a report: involve and respect stakeholders and talk their language; keep the main report short (a maximum of twenty-five findings and twenty pages); include a usable executive summary of one page with only the most important findings; keep to the point with crisp findings and one- or two-line quotes; rate the severity of all findings; include positive findings; ensure completeness; and respect private or sensitive information. Each finding carries its classification and severity, a header, a description and, for general claims, at least two examples. In agile teams the report may be a verbal briefing, but brevity still counts.

*Worked example.* Eight participants attempt the task "order an album". Six complete it and two abandon at the payment page.
- Completion rate: 6 / 8 = 75% (effectiveness).
- Time on task for the six completers: 3.1, 3.4, 3.6, 4.0, 4.2, 5.9 minutes; median (3.6 + 4.0) / 2 = 3.8 minutes.
- Quote from the two who abandoned: "I couldn't find where to enter the voucher code, so I assumed the site was broken."
- Finding: Voucher field hidden below the fold; classification usability problem; frequency 2 of 8; impact high (task abandoned, Critical for those users); persistence low once known.
- Also report a positive finding: all eight found the search box immediately.

*Try it.* Ten participants try to change a delivery address. Seven succeed, three fail at the same unlabelled button. Four of the seven needed a hint. First step given: completion rate 7 / 10 = 70%. Finish: the completion rate without hints, the finding title with classification, and one positive finding you would look for.

*Now alone.* Twelve participants test a signup form. Nine finish. Of the three who do not, two did not understand the error "Invalid input" and one lost the data after pressing Back. The nine completers' times in minutes: 2, 2, 3, 3, 3, 4, 4, 5, 9. Write the completion rate, the median time, two findings with classification and severity, and a sentence for the executive summary.

### UTFL-5.7.1 Quality control of a usability test (K2) {#UTFL-5.7.1}
Syllabus objective [KB#1266].

The syllabus lists quality control tasks: check that the plan holds the required information and was reviewed and approved by stakeholders; check that the script and tasks match the plan's purpose and that the actual participants match the planned profile; observe the first two or three sessions; compare the moderator's and note-taker's notes with your own observations and raise an issue if important problems or positive findings are missing; where directed, compare actual time and resources with the plan; check that findings are communicated as planned and that the report follows the best practices; discuss the report with representative stakeholders to see whether it is comprehensible; and check that communication about the results is two-way, constructive and professional.

### UTFL-5.8.1 Frequent and serious mistakes (K2) {#UTFL-5.8.1}
Syllabus objective [KB#1267].

The syllabus lists ten frequent and serious mistakes: the purpose is not clear; scheduling too late; critical results ignored (overruled by management); incorrect focus (minor details such as guideline violations and graphic design instead of serious problems with effectiveness and efficiency); the moderator is too active (interviewing, entertaining or demonstrating the product instead of passively observing); no post-session interview; no involvement of stakeholders; an unusable report (too long, too many findings, no one-page summary); no positive findings reported; and findings that are not categorized.

**Chapter 6: User Surveys (30 minutes) [KB#216]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| SUS / SUMI / WAMMI | SUS is the short general scale; SUMI is the software questionnaire with agree / don't know / disagree answers; WAMMI is for websites. |
| Survey / usability test | A survey reports what users say about satisfaction; a test shows what they accomplish. |
| Standardised / own questionnaire | A standard one allows benchmarking against a database; an own one is cheaper to write but cannot be compared. |

### UTFL-6.2.1 Purpose and approach of user surveys (K2) {#UTFL-6.2.1}
Syllabus objective [KB#1268].

A user survey is a usability evaluation in which a representative sample reports subjective evaluations in a questionnaire. Six steps: plan the survey, interview users and stakeholders (recent, vivid experience), select a questionnaire (standardised preferred), deploy it (with reminders), analyse the answers, communicate the results.

### UTFL-6.3.1 SUS, SUMI and WAMMI (K2) {#UTFL-6.3.1}
Syllabus objective [KB#1269].

**SUS** (System Usability Scale): ten items, five responses from Strongly Agree to Strongly Disagree. **SUMI**: a software questionnaire of agree / don't know / disagree statements. **WAMMI**: a questionnaire for websites measuring attractiveness, controllability, affect, efficiency, helpfulness and learnability. They permit benchmarking against databases and can serve as acceptance criteria. The scoring formula below is from the original SUS publication, not from the syllabus.

*Worked example.* Odd-numbered items contribute (answer - 1), even-numbered items contribute (5 - answer); sum the ten contributions and multiply by 2.5 to get 0 to 100. A respondent answers items 1 to 10 as 4, 2, 5, 1, 4, 2, 5, 2, 4, 1.
- Odd items: 3 + 4 + 3 + 4 + 3 = 17.
- Even items: 3 + 4 + 3 + 3 + 4 = 17.
- Total 34 x 2.5 = 85. Average the respondents' scores for the product's SUS.

**Chapter 7: Selecting Appropriate Methods (40 minutes) [KB#217]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Purpose: effectiveness / satisfaction | Effectiveness points to a test or review; satisfaction points to a survey. |
| Low maturity / high maturity | With low maturity favour testing, because review findings can be dismissed as opinions. |
| Early stage / late stage | Early prototypes call for formative methods; late stages for summative ones. |
| Users available / not available | Without end users, reviews are the realistic choice. |

### UTFL-7.1.1 Select evaluation methods (K4) {#UTFL-7.1.1}
Syllabus objective [KB#1270].

Select by purpose (effectiveness: test or review; efficiency requirement or measured improvement: quantitative test; satisfaction: survey; raising awareness of usability: a test, which convinces sceptics), by organisational usability maturity (very low or low: favour testing over reviews), by completion time (reviews are fastest), by project stage (early prototypes: formative methods), by resources (short-form test: the moderator also takes notes, no lab, three to five participants; unmoderated tests; RITE), by availability of end users (not available: reviews) and by the lifecycle model. Mix methods: a quick review early, a test later. For accessibility the criteria are legal requirements, organisational requirements and the number of users with disabilities.

*Worked example.* A bank's internal loan tool is at prototype stage; the project is low in usability maturity; no end users are available this month; the board wants proof that the design has problems.
- Stage: prototype → formative methods.
- Users unavailable → reviews now.
- Low maturity → review findings may be dismissed, so add a test as soon as users are available.
- Decision: heuristic evaluation this month, a short-form usability test next month, a SUS survey after release.

*Try it.* A public tax-filing website is live; the contract requires conformance with an accessibility level; the team has a month and end users with disabilities are reachable. First criterion given: legal requirement → accessibility evaluation against the named WCAG level. Finish: name a second method for usability and a third for satisfaction, and give the criterion that selects each.

*Now alone.* A startup has a clickable prototype, two weeks, no budget for participants, one tester, and a founder who says "design is a matter of taste". Select the methods (one for now, one for later), name the criterion behind each, and say why you rejected a survey.

**Chapter 8: Summary of Roles and Responsibilities (30 minutes) [KB#218]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Usability tester / moderator | The usability tester is the overall role covering the evaluation; the moderator runs the session and talks to the participant. |
| Moderator / note-taker | The moderator speaks; the note-taker records and stays silent. |
| Note-taker / observer | The note-taker is part of the test team; observers are stakeholders watching. |

### UTFL-8.1.1 The usability tester (K2) {#UTFL-8.1.1}
Syllabus objective [KB#1271].

The syllabus lists the usability tester's principal tasks: organize and take part in the usability risk assessment; write the usability test plan; prepare a test session (scripts, briefing instructions, pre- and post-session interview questions, tasks); prepare a usability review (determine goals, select methods, select reviewers); conduct a usability survey (plan, select a questionnaire, analyze responses, report results); and act as moderator or note-taker where no separate person has been assigned.

### UTFL-8.2.1 The moderator and the note-taker (K2) {#UTFL-8.2.1}
Syllabus objective [KB#1272].

The **moderator** is a neutral usability expert and the only person allowed to talk to the participant during the session. Tasks: take part in the risk assessment; run the session by the script (pre-session briefing, communication with the participant, post-session interview); analyze and discuss findings; log usability problems; track them to resolution; review implemented solutions. The **note-taker** is a usability expert who records important usability findings and analyzes and discusses them with the moderator; the note-taker does not coach. Either role may be filled by the other where no separate person is assigned.

## 5. How it is done in practice — step by step
A first procedure for a new feature, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| A. Agree the purpose | the feature, stakeholder wishes | a one-page plan: goals, tasks to test, user groups, dates | the plan is approved in writing |
| B. Analyse the risks | the plan, the project description | a risk list, each risk typed usability, user experience, accessibility or project, and ranked | every risk has a type and the list is sorted |
| C. Choose the method | the risk list, stage, maturity, users, time | the chosen methods and the criterion behind each | each method names its selection criterion |
| D. Review early | the prototype or build | consensus findings from a heuristic evaluation, each with heuristic and severity | only findings that survived the consensus meeting are listed |
| E. Prepare the test | goals, user groups | recruited participants, script, tasks with completion and abandonment criteria, a pilot done | the pilot ran and unclear tasks were fixed |
| F. Run the sessions | participants, script, note-taker | recordings, timestamped notes, post-session interviews | every participant has notes and an interview |
| G. Analyse and classify | the notes | a merged list: classified, with severity, positive findings included | no finding is unclassified |
| H. Report and sell | the list | a report with a one-page summary, evidence for each problem, recommendations | stakeholders confirm they understood the findings |
| I. Track and re-test | the defect tracker | usability problems logged as work items and closed, risky fixes re-tested | each problem is closed or consciously deferred |
| J. Measure satisfaction | a released build | a SUS score and the trend against the last one | the score is recorded next to the previous one |

Tools that fit: a screen recorder with a microphone, a shared note sheet, the existing defect tracker, a survey form, and an automated contrast checker plus a screen reader for the accessibility pass.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** "HealthBook" (fictional) is a clinic appointment app. Product expects most bookings to come from phones within three months.

**Problem.** Support receives many calls a week saying "I can't book". All functional tests pass and the booking API works. Management calls it a "training issue".

**What was applied, step by step (section 5, steps lettered A to J).**
*Worked example.* The scenario figures are invented for illustration.
- Steps A and B: purpose agreed in a one-page plan; risks typed: usability (booking not completed), user experience (drop-off at payment), project (management calls findings subjective, low maturity).
- Step C: low maturity and no review time budget → heuristic review now, a test with real patients next.
- Step D: three reviewers in two hours; consensus findings on visibility of system status (no confirmation after tapping Book), error prevention (past dates selectable) and match with the real world ("Encounter slot" instead of "Appointment").
- Steps E and F: five patients, 45 minutes each, task "Book a check-up for next Tuesday morning with Dr Amal". Four of five could not find Confirm because it sat below an expanding keyboard; one finished only after a hint.
- Step G: findings classed: 1 Critical, 3 Major, 4 Minor, plus 4 positive findings (clear doctor profiles).
- Step H: one-page summary, a clip of the keyboard problem. Step I: fixes in the tracker (sticky Confirm button, future dates only, relabelled "Appointment").
- Step J: SUS mean 52 before the fixes and 78 after; re-test with five new participants: 5 of 5 completed; calls about "can't book" fell from 120 to 35 per week over the next month.

**Lesson.** The defect was not in the code that tests covered; it was in the interaction. Evidence from watching real people moved the "training issue" argument to a fix in one sprint.

## 7. Common pitfalls and how to avoid them
The syllabus's own list of ten mistakes is under the frequent-mistakes objective; the rows below mix those with our practical additions.

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Unclear purpose | "We just want to see if it's usable" | Written plan approved by stakeholders | Stakeholders argue about findings afterwards |
| Testing too late | Usability treated as polish | Review prototypes; formative tests early | No time left to fix anything |
| Moderator is too active | Wanting to help the participant | Script the briefing; stay quiet; guide only when stuck | Participant keeps looking at you |
| Opinion-based tasks | Easy to write | Tasks that need an outcome ("order this album") | Answers are "yes, looks nice" |
| No post-session interview | Running out of time | Reserve the last minutes of every session | Findings lack reasons |
| Unusable report (too long, no summary) | Wanting to show effort | At most twenty-five findings, one-page summary, severity ranking | Stakeholders skim the first page |
| No positive findings | Focus on defects | Record what works | Team reacts defensively |
| Unclassified findings | Everything goes in one list | Classify and rate severity (frequency, impact, persistence) | Everything is labelled "high" |
| Participants not representative | Recruiting colleagues is easy | Match user groups in the plan | Participants already know the product |
| Mixing opinion surveys with tests | Time pressure | Use a survey for satisfaction; a test for accomplishment | Report says "users like it" with no tasks |

## 8. Mentor notes for a fresh QA engineer
- **Learn first:** the three definitions (effectiveness, efficiency, satisfaction), then the ten heuristics until you can name them from memory.
- **Practise this week:** run a heuristic evaluation of a product you use daily and write ten findings, each with a heuristic and a severity. Then watch two colleagues try one task while you say nothing.
- **Mistake juniors make:** reporting their own taste ("I don't like the blue") as a finding. Tie every finding to a heuristic or to observed behaviour.
- **Show it at work:** attach a one-page heuristic review to the next feature ticket and use the same defect tracker, so developers see usability problems as work items.

## 9. Exam preparation
Format: 40 questions, 40 points, pass mark 26, 60 minutes, plus 25 percent for non-native-language candidates [KB#206] [KB#207] [KB#208] [KB#209]. That is 90 seconds a question [calc].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes: hours = 18 x chapter minutes / 845, rounded to the nearest half hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Basic Concepts | 4.5 [calc] | the three definitions, formative vs summative, agile approaches |
| 2 Risks | 1.5 [calc] | the four risk types; classify a project description |
| 3 Standards | 2 [calc] | WCAG levels, what each standard is for, legislation |
| 4 Reviews | 2 [calc] | the six steps, consensus, the ten heuristics |
| 5 Testing | 6 [calc] | plan, script, tasks, roles, severity, report |
| 6 Surveys | 0.5 [calc] | SUS, SUMI, WAMMI; compute a SUS score |
| 7 Methods | 1 [calc] | the selection criteria |
| 8 Roles | 0.5 [calc] | moderator, note-taker, usability tester |

**Study calendar, six weeks** (our suggestion). New material follows the table above, so the study hours add up to 18 [calc]. Recall cells of 15 minutes are taken from the week's hours: redo the closed-book prompts of the earlier chapters one, three, seven and fourteen days after you first studied them [calc]. The mock of the practice bank is taken once under exam conditions; the official sample exam is the second test.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 4.5 [calc] | chapter 1 | the chapter 1 prompts, days named above | none |
| 2 | 3.5 [calc] | chapters 2 and 3 | chapter 1 again; then chapters 2 and 3 | the Try it and Now alone block of the risk objective |
| 3 | 2.5 [calc] | chapters 4 and 8 | chapters 1 to 3, mixed | the heuristic-evaluation blocks |
| 4 | 3 [calc] | chapter 5, first half: plan, script, tasks, location, lab, sessions | chapters 2 and 4, mixed | the task-definition blocks |
| 5 | 4.5 [calc] | chapter 5, second half; chapters 6 and 7 | chapters 1 to 4, mixed | the report-review and best-practice blocks |
| 6 | 3 [calc] | none | the prompts of your weakest three chapters | the mock of the practice bank, then review every error; then the official sample exam |

**Error log** (copy it, one row per wrong answer on the mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-ut-__ | UTFL-_.___ | | |

**Ready when:** the mock scores at least 32 of 40 [calc] (80%, because this bank is easier than the real exam, so we ask for more than the pass mark), on two attempts a week apart with the second attempt after you have fixed every logged error, and no objective has two open rows in the error log. Then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** "Which is NOT...", "BEST describes", "MOST likely". Pairs swapped on purpose are in the often-confused tables of the Core concepts section: formative and summative, informal and expert review, moderator and note-taker, severity levels (participants gave up means Critical), survey and test.

Practice: the original practice bank is one mock of forty items in practice/ct-ut.md with every objective covered; its key and the reason for every wrong option are apart in practice/ct-ut.key.md. The official sample exam is published by ISTQB (link only, we do not copy it): Sample Exam A questions (https://istqb.org/?sdm_process_download=1&download_id=3608).

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. Eight participants attempt a task and five finish. What is the task completion rate and which quality does it measure? a) 62.5%, effectiveness   b) 62.5%, satisfaction   c) 37.5%, effectiveness   d) 5 minutes, efficiency

*Try it.* Taster 2. Three reviewers record problems separately and then meet. A problem noted only by one reviewer is... a) always added   b) dropped unless the group reaches consensus   c) added with a Critical rating   d) given to the moderator

*Try it.* Taster 3. An organisation has very low usability maturity. Which method should be favoured, and why? a) heuristic review, because it is fastest   b) usability testing, because review findings can be dismissed as opinions   c) a survey, because it is cheapest   d) none, because maturity is too low

*Try it.* Taster 4. During a session the participant asks the note-taker how to continue. Who should respond? a) the note-taker   b) the observer   c) neither should coach; the moderator is the only one who speaks and moves on to the next task if the participant is stuck   d) the developer

*Try it.* Taster 5. A SUS respondent gives 5, 1, 5, 1, 5, 1, 5, 1, 5, 1. What is the score? a) 100   b) 50   c) 40   d) 85

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: a. 5 / 8 = 62.5% [calc]; finishing the task is effectiveness.
- 2: b. Findings peculiar to one reviewer are dropped at the consensus step.
- 3: b. With low maturity, testing convinces where review findings are called opinions.
- 4: c. Only the moderator talks to the participant.
- 5: a. Odd items contribute 4 each = 20, even items 4 each = 20, total 40 x 2.5 = 100 [calc].

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- UTFL-2.2.2: Try it: for example, no usability specialist and a manager who calls findings subjective (project risk: too few specialists, low maturity); a prototype with no user input so far (usability risk, design not yet evaluated); liability if nurses with disabilities cannot use it (accessibility risk). Now alone: abandoned carts on mobile payment (user experience risk); confusing delivery emails (user experience risk); video help without captions (accessibility risk); one tester for two days (project risk). Evaluate mobile payment first: it loses revenue now and a short test of the payment task finds it.
- UTFL-4.2.2: Try it: 2 is error prevention (a destructive action next to a harmless one), Major to Critical; 3 is consistency and standards, Minor. Now alone: a error prevention or user control (the form should keep the username), b recognition rather than recall, c visibility of system status, d flexibility and efficiency of use, e aesthetic and minimalist design.
- UTFL-5.3.3: Try it: precondition: member logged in, the book shown as on loan; data: the member's card number and e-mail; completion: confirmation page shows the reservation in the member's list; abandonment: the participant gives up, or 6 minutes pass. Now alone: wording "You ordered a pizza last week and want the same again to your home address. Do that."; preconditions: customer logged in with one past order; data: a test card; completion: order confirmed with the earlier items; abandonment: gives up or 5 minutes; place it second or third, after an easy task such as finding the restaurant list, because it matters but depends on an account already existing.
- UTFL-5.6.1: Try it: "Task three failed" has no count, cause or evidence; "should have read the help page" blames the participant instead of the design. Now alone: participants are colleagues of the developer (not representative); "nearly all the problems" is unsupported; three Critical findings with no reasons (severity carries no information); "redesign everything" is no actionable recommendation; no summary and no positive findings.
- UTFL-5.6.3: Try it: without hints 3 / 10 = 30%; finding "Unlabelled address button" classified usability problem, frequency 3 of 10 failed plus 4 hinted, impact high; a positive finding such as "all ten found the profile page". Now alone: completion 9 / 12 = 75%; median of 2, 2, 3, 3, 3, 4, 4, 5, 9 is 3; findings: the error "Invalid input" gives no recovery help (usability problem, Major, frequency 2 of 12) and Back loses entered data (usability problem, Critical for that participant); summary for example "Three quarters of participants completed signup; two of the three failures came from an error message that does not say what to fix."
- UTFL-7.1.1: Try it: usability: a usability test with a few representative users (purpose: effectiveness); satisfaction: a SUS survey (purpose: satisfaction, benchmark). Now alone: now: heuristic evaluation (prototype stage, no participants, one tester, short time); later: a short-form usability test to convince the founder (raise awareness); a survey is rejected because satisfaction cannot be measured on a clickable prototype and needs a representative sample.

## 10. Sources
1. ISTQB — Certified Tester Usability Testing (CT-UT) certification page — https://istqb.org/certifications/certified-tester-usability-testing-ct-ut/ — retrieved 2026-10-15 — supports [KB#201] [KB#204] [KB#205] [KB#206] [KB#207] [KB#208] [KB#209] [KB#220] [KB#222].
2. ISTQB — CT-UT Syllabus, Version 2018 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3607 — retrieved 2026-10-15 — supports [KB#202] [KB#203] [KB#210] [KB#211] [KB#212] [KB#213] [KB#214] [KB#215] [KB#216] [KB#217] [KB#218] [KB#221] [KB#223] and the 35 objective entries [KB#1238] to [KB#1272] of section 3; the descriptive material in section 4 follows its chapters 1 to 8.
3. ISTQB — Exam Structures and Rules v1.2 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-15.
4. ISTQB — CT-UT Sample Exam A, Questions v1.2 — https://istqb.org/?sdm_process_download=1&download_id=3608 — link only.
5. Research checkpoint `research/ct-ut.md`; raw text `research/_raw/ct-ut/syllabus.txt`. Standards named in the syllabus and used in section 4 without a KB entry (read from the syllabus text, not independently verified): ISO 9241-110 (dialogue principles), ISO 9241-210 (human-centred design), ISO 25066 (Common Industry Format for usability evaluation reports), ISO 9241-171 (software accessibility), WCAG 2.0 (W3C), Section 508. The SUS scoring formula (worked example in UTFL-6.3.1) is from Brooke's original SUS paper, outside the syllabus, and is labelled so.

## Recall sheet
Closed-book prompts, ten per chapter group. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Basic Concepts** [KB#211]

- a) Name the three quality aspects of usability.
- b) Name the four parts of the context of use.
- c) What is accessibility?
- d) What is the aim of evaluation?
- e) Which of the three, usability, user experience or accessibility, looks at emotions before and after use?
- f) Name the three approaches to evaluation.
- g) Formative or summative: which runs on prototypes?
- h) Name the three key elements of human-centered design.
- i) Name the steps of the human-centered design loop.
- j) What is RITE?

**Chapter 2: Risks** [KB#212]

- a) Name three usability risks.
- b) Name a user experience risk.
- c) Name two accessibility risks.
- d) Name two project risks.
- e) What are the four cues to look for when you analyse a project?
- f) Which risk type is "findings dismissed as subjective"?
- g) A mandatory work tool slows staff: which risk type?
- h) What do you rank risks by?

**Chapter 3: Standards** [KB#213]

- a) Is there an ISO standard for usability evaluation itself?
- b) Name three of the dialogue principles.
- c) What is a manufacturer guideline for?
- d) Who publishes WCAG?
- e) Name the three WCAG levels and one example of level A.
- f) Which WCAG version is the syllabus built on?
- g) Name two accessibility laws from the syllabus.
- h) Which WCAG level is generally regarded as the legal minimum in the UK?

**Chapter 4: Reviews** [KB#214]

- a) Name the six steps of a usability review.
- b) Do reviewers evaluate alone or together first?
- c) What happens to a finding peculiar to one reviewer?
- d) Who does an informal review, who an expert review?
- e) What is a heuristic evaluation?
- f) Name five of the ten heuristics.
- g) Which heuristic does an error message that shows only a code violate?
- h) Which heuristic does a date field accepting an impossible date violate?
- i) What do you record for every deviation?
- j) Why favour tests over reviews when maturity is low?

**Chapter 5: Testing** [KB#215]

- a) Name the three principal steps of a usability test.
- b) What does a test plan contain? Name five items.
- c) What is the goal unique to usability testing in the plan?
- d) What does the script contain?
- e) Name four things a task records.
- f) Give two ordering rules for tasks.
- g) Name three possible test locations.
- h) Give one advantage and one disadvantage of a lab.
- i) Who is the only person who talks to the participant?
- j) What do you do when a participant is completely stuck?
- k) Name the four classes of finding.
- l) Name the four severities and the three rating parameters.
- m) How do you answer "usability is subjective"?
- n) What is checked in the quality control of a test?
- o) Name four frequent mistakes.
- p) How many examples must support a general claim in a report, and what is the maximum number of findings?

**Chapter 6: Surveys** [KB#216]

- a) What is a user survey?
- b) Name the steps of a survey.
- c) Name the three public questionnaires.
- d) Which one is for websites?
- e) How do you score SUS?
- f) Why prefer a standardised questionnaire?

**Chapter 7: Methods** [KB#217]

- a) Which method for a satisfaction goal?
- b) Which method for low usability maturity?
- c) Which method when no end users are available?
- d) Which methods suit early prototypes?
- e) What is a short-form test?
- f) Name the three criteria for accessibility methods.

**Chapter 8: Roles and Responsibilities** [KB#218]

- a) What does the usability tester do?
- b) Who is neutral and talks to the participant?
- c) What does the note-taker record?
- d) Name two moderator tasks.
- e) Who are the observers?
- f) Does the note-taker coach?

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#211]

a) effectiveness; efficiency; satisfaction; b) users, tasks, equipment, environment; c) the degree to which a product can be used by people with the widest range of characteristics and capabilities; d) to find problems early and give evidence for decisions; e) user experience; f) usability review, usability testing, quantitative user surveys; g) formative; h) users, evaluation, iterations; i) analyze, design, evaluate, iterate; j) change the interface as soon as a problem and its fix are clear, even after one participant

**Chapter 2** [KB#212]

a) users will not use it, returns, support load, social media complaints, resistance to a mandatory tool, liability; b) cart abandonment, mobile payment drop-off or poor documentation; c) violating regulations; incompatibility with assistive technology; d) too few specialists; low usability maturity; findings dismissed as subjective; e) users and whether use is voluntary; what surrounds the screen; who is excluded or regulated; who evaluates and defends; f) project risk; g) usability risk; h) likelihood and impact

**Chapter 3** [KB#213]

a) no; b) any of suitability for the task, self-descriptiveness, conformity with user expectations, suitability for learning, controllability, error tolerance, suitability for individualisation; c) a practical design reference for one platform; d) W3C (WAI); e) A, AA, AAA; text alternatives or keyboard operability; f) version 2.0 [KB#1249]; g) UK Equality Act and the Americans with Disabilities Act; h) level A

**Chapter 4** [KB#214]

a) prepare; author presents (optional); reviewers evaluate alone; consensus meeting; present majority-agreed findings; one reviewer writes the report; b) alone; c) it is dropped; d) reviewers with no formal qualification required; reviewers recognised as experts; e) an expert review against a list of about ten heuristics; f) any five of the ten listed under the heuristic objective; g) help users recognise, diagnose and recover from errors; h) error prevention; i) where, which heuristic and a severity; j) review findings can be dismissed as opinions, a test shows what users accomplish

**Chapter 5** [KB#215]

a) prepare; conduct sessions; communicate; b) goals, user groups, roles, usability requirements reference, techniques, participants, schedule, moderator, cost, location, communication of findings; c) to demonstrate to stakeholders that serious problems exist; d) preparation activities, briefing instructions, pre-session questions, tasks, post-session questions; e) exact wording, preconditions, justification, data, completion or abandonment criteria; f) start simple; essential before less important; logical order; no dependent tasks; end simple; g) a lab; two rooms with a video link; an office room; the participant's home or workplace; a public place such as a cafe; h) advantage: observers watch together and easily, or similar conditions; disadvantage: artificial context, or expensive; i) the moderator; j) move on to the next task; k) usability problem; positive finding; good idea; functional problem; l) Minor, Major, Critical, Catastrophic; frequency, impact, persistence; m) involve stakeholders in planning and let them observe; use facts and positive findings; n) the plan and its approval, script and tasks against the purpose, participant profiles, the first two or three sessions, the notes, and whether stakeholders understood the report; o) unclear purpose; scheduling too late; critical results ignored; incorrect focus; too-active moderator; no post-session interview; no stakeholder involvement; unusable report; p) at least two examples; twenty-five findings

**Chapter 6** [KB#216]

a) a usability evaluation where a representative sample reports subjective evaluations in a questionnaire; b) plan; interview users and stakeholders; select a questionnaire; deploy; analyse; communicate; c) SUS, SUMI, WAMMI; d) WAMMI; e) odd items answer minus one, even items five minus answer, sum, times two and a half; f) it allows benchmarking against databases

**Chapter 7** [KB#217]

a) a survey; b) usability testing; c) reviews; d) formative methods; e) the moderator also takes notes, no lab, few participants; f) legal requirements, organisational requirements, the number of users with disabilities

**Chapter 8** [KB#218]

a) writes the plan, prepares sessions, reviews or surveys, and acts as moderator or note-taker if none is assigned; b) the moderator; c) timestamped observations, quotes and task outcomes; d) run the session by the script; log problems; track them to resolution; e) stakeholders who watch (users, developers, managers and so on); f) no
