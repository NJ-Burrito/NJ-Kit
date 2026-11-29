# Certified Tester Testing with Generative AI (CT-GenAI) v1.1

> **Status:** current as far as the issuer's page shows: it offers "CT-GenAI – Syllabus v1.1" for download and describes the update as building on version 1.0 [KB#697], and a text search of the fetched page found no sunset, retirement or replacement notice (a search logged in research/qa-up/cb5-b-absence.txt, not a verified entry). The syllabus in force is v1.1, a minor update of 2026-04-27; v1.0 was released on 2025-07-25 [KB#696]. The page is listed on ISTQB's site as "Certified Tester – Testing with Generative AI (CT-GenAI)" [KB#695].
> **Level:** Specialist   ·   **Last checked:** 2026-10-16
>
> **By the end you can**
> - recall the exam facts: 40 questions, 30 of 46 points to pass, 60 minutes [KB#700] [KB#701] [KB#702] [KB#703]
> - recall the four AI types and explain tokens, embeddings, the context window and why plausible output is not necessarily correct (K1, K2)
> - distinguish foundation, instruction-tuned and reasoning LLMs and compare chatbots with LLM-powered applications (K2)
> - write a six-component prompt and choose between prompt chaining, few-shot and meta prompting for a given test task (K2, K3)
> - apply generative AI to test analysis, test design, automated regression and test monitoring, and judge the result with metrics (K3, K2)
> - identify hallucinations, reasoning errors and biases in LLM output and name mitigations for them and for non-determinism (K3, K2)
> - explain privacy, security, energy and regulatory risks of using generative AI in testing (K2, K1)
> - explain RAG, agents, fine-tuning and LLMOps, and the steps of adopting generative AI in a test organization (K2, K1)

## 1. At a glance

| Item | Value | Source |
|---|---|---|
| Official name / code / version | Certified Tester Testing with Generative AI (CT-GenAI), syllabus v1.1 | [KB#695] [KB#696] |
| Release dates | v1.0 released 2025-07-25; v1.1 minor update dated 2026-04-27 | [KB#696] |
| What changed in v1.1 | minor changes only: fixed hands-on titles, a changed metric description, a rephrased learning objective, the attack vector "Data exfiltration" renamed "Context Manipulation", and a paragraph on goal-driven agent-based test automation | [KB#698] |
| Prerequisite to sit it | the Certified Tester Foundation Level (CTFL) certificate | [KB#699] |
| Exam | 40 questions · 46 points · pass mark 30 points ("30 (65%)" on the page) · 60 minutes | [KB#700] [KB#701] [KB#702] [KB#703] |
| Extra time | +25% for candidates not examined in their native language | [KB#703] |
| Points per question | K3 questions weigh 2 points in the specialist exams generally; the 46 points are 40 questions plus one extra point for each of the 6 K3 questions [calc] | [KB#535] [calc] |
| Minimum training time required by the syllabus | 13,6 hours across five chapters: 100 + 365 + 160 + 110 + 80 minutes | [KB#704] |
| Learning objectives | 37 in total: 8 K1, 23 K2, 6 K3 (counted from section 3 of this page [calc]; the syllabus prints no total) | [calc] |
| Business outcomes | 5 (GenAI-BO1 to BO5) | [KB#705] |
| Examined levels | K1, K2 and K3; the hands-on objectives (H0, H1, H2) are not examined | [KB#711] |
| Official sample exam | Sample Exam A, questions and answers v1.1, listed on the ISTQB page and linked in the sources | [KB#712] |

Two numbers worth memorising now: **30 of 46 points**, and **only 6 objectives are K3** [calc], five of them in the prompt-engineering chapter and one in the risk chapter. Not confirmed here: the exam fee, and the real exam provider's retake rules.

## 2. Who it is for, and how to study this page

CT-GenAI is for anyone who uses, or will be asked to use, large language models in testing: testers, test analysts, automation engineers, test managers, user-acceptance testers and developers, and the project and quality managers who must understand the limits [KB#705]. The certificate is practical. The prompt-engineering chapter carries five of the six applied objectives, so you must be able to write and judge prompts, not only define terms. It is also about risk: hallucinations, bias, privacy, security and energy are all examinable. For a fresh QA engineer it separates "I paste things into a chatbot" from "I get repeatable, reviewable test assets from an LLM and I know when not to trust them".

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape.
2. Work through the Core concepts section chapter by chapter. Each objective has its own heading with its id, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording.
3. Do the Worked example, Try it and Now alone blocks of the six applied objectives with a pencil, and check them against the answer key in section 9 only afterwards.
4. Sit the mock in the practice bank (practice/ct-genai.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book.

Anchors: the book's objective pattern reads the official id GenAI-x.y.z as GenAI-x.y.z, so each heading is anchored as {#GenAI-x.y.z} and the bank writes the objective `GenAI-x.y.z`. The official id is the one in each heading.

## 3. Syllabus map

Minutes are the minimum accredited-training time per chapter; they also show where the weight sits. The syllabus uses three examined levels: K1 Remember, K2 Understand, K3 Apply [KB#711].

| Ch. | Title | Minutes | Exam questions |
|---|---|---|---|
| 1 | Introduction to Generative AI for Software Testing | 100 [KB#706] | 7 [KB#1914] |
| 2 | Prompt Engineering for Effective Software Testing | 365 [KB#704] | 11 [KB#1915] |
| 3 | Managing Risks of Generative AI in Software Testing | 160 [KB#708] | 10 [KB#1916] |
| 4 | LLM-Powered Test Infrastructure for Software Testing | 110 [KB#709] | 5 [KB#1917] |
| 5 | Deploying and Integrating Generative AI in Test Organizations | 80 [KB#710] | 7 [KB#1918] |

The exam-questions column and the K-level split of every chapter are quoted from the sentences of the Exam Structures & Rules tables v1.19 ("There is a total of N questions required for Chapter k"), one entry per chapter [KB#1914] [KB#1915] [KB#1916] [KB#1917] [KB#1918]. Their sums are the totals of the exam: K1 = 8, K2 = 26, K3 = 6 over 40 questions [calc]. The prompt-engineering chapter is the heaviest: 365 of 815 training minutes [calc] and 11 of 40 questions [calc], five of them K3 [KB#1915].

Every learning objective of the syllabus, with its level and its verified entry (the hands-on objectives are not examined and are not listed):

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| GenAI-1.1.1 | K1 | Recall different types of AI: symbolic AI, classical machine learning, deep learning, and generative AI | [KB#1532] |
| GenAI-1.1.2 | K2 | Explain the basics of generative AI and large language models | [KB#1533] |
| GenAI-1.1.3 | K2 | Distinguish between foundation, instruction-tuned and reasoning LLMs | [KB#1534] |
| GenAI-1.1.4 | K2 | Write and execute a given prompt addressing a test task using a multimodal LLM model | [KB#1535] |
| GenAI-1.2.1 | K2 | Give examples of key LLM capabilities for test tasks | [KB#1536] |
| GenAI-1.2.2 | K2 | Compare interaction models when using GenAI for software testing | [KB#1537] |
| GenAI-2.1.1 | K2 | Give examples of the structure of prompts used in generative AI for software testing | [KB#1538] |
| GenAI-2.1.2 | K2 | Differentiate core prompting techniques for software testing | [KB#1539] |
| GenAI-2.1.3 | K2 | Distinguish between system prompts and user prompts | [KB#1540] |
| GenAI-2.2.1 | K3 | Apply generative AI to test analysis tasks | [KB#1541] |
| [obj: GenAI-2.2.2] | K3 | test design and test implementation (id and level from the chapter list; the official wording is not confirmed here) | |
| GenAI-2.2.3 | K3 | Apply generative AI to automated regression testing | [KB#1543] |
| GenAI-2.2.4 | K3 | test monitoring and control (the objective's own entry was withdrawn for a wording problem in the sources, so only the topic and level from the chapter list are used; the full official wording is not confirmed here) [KB#698] |
| [obj: GenAI-2.2.5] | K3 | selecting and applying prompting techniques (id and level from the chapter list; the official wording is not confirmed here) | |
| GenAI-2.3.1 | K2 | Understand the metrics for evaluating the results of generative AI on test tasks | [KB#1546] |
| GenAI-2.3.2 | K2 | Give examples of techniques for evaluating and iteratively refining prompts | [KB#1547] |
| GenAI-3.1.1 | K1 | Recall the definitions of hallucinations, reasoning errors and biases in Generative AI systems | [KB#1548] |
| GenAI-3.1.2 | K3 | Identify hallucinations, reasoning errors and biases in LLM output | [KB#1549] |
| GenAI-3.1.3 | K2 | Summarize mitigation techniques for GenAI hallucinations, reasoning errors and biases in software test tasks | [KB#1550] |
| GenAI-3.1.4 | K1 | Recall mitigation techniques for non-deterministic behavior of LLMs | [KB#1551] |
| GenAI-3.2.1 | K2 | Explain key data privacy and security risks associated with using generative AI in software testing | [KB#1552] |
| GenAI-3.2.2 | K2 | Give examples of data privacy and vulnerabilities in using Generative AI in software testing | [KB#1553] |
| GenAI-3.2.3 | K2 | Summarize mitigation strategies to protect data privacy and enhance security in Generative AI for software testing | [KB#1554] |
| GenAI-3.3.1 | K2 | Explain the impact of task characteristics and model usage on the energy consumption of Generative AI in software testing | [KB#1555] |
| GenAI-3.4.1 | K1 | Recall examples of AI regulations, standards and best practice frameworks relevant to Generative AI in software testing | [KB#1556] |
| GenAI-4.1.1 | K2 | Explain key architectural components and concepts of LLM-powered test infrastructure | [KB#1557] |
| GenAI-4.1.2 | K2 | Summarize Retrieval-Augmented Generation | [KB#1558] |
| GenAI-4.1.3 | K2 | Explain the role and application of LLM-powered agents in automating test processes | [KB#1559] |
| GenAI-4.2.1 | K2 | Explain the fine-tuning of language models for specific test tasks | [KB#1560] |
| GenAI-4.2.2 | K2 | Explain LLMOps and its role in deploying and managing LLMs for test tasks | [KB#1561] |
| GenAI-5.1.1 | K1 | Recall the risks of shadow AI | [KB#1562] |
| GenAI-5.1.2 | K2 | Explain the key aspects to consider when defining a Generative AI strategy for software testing | [KB#1563] |
| GenAI-5.1.3 | K2 | Summarize key criteria for selecting LLMs/SLMs for software test tasks in a given context | [KB#1564] |
| GenAI-5.1.4 | K1 | Recall key phases in the adoption of Generative AI in a test organization | [KB#1565] |
| GenAI-5.2.1 | K2 | Explain the essential skills and knowledge areas required for testers to work effectively with generative AI in test processes | [KB#1566] |
| GenAI-5.2.2 | K1 | Recall strategies for cultivating AI skills within test teams to support the adoption of Generative AI in test activities | [KB#710] |
| GenAI-5.2.3 | K1 | Recognize how test processes and responsibilities shift within a test organization when adopting Generative AI | [KB#710] |

The wording of GenAI-1.1.4 in the chapter list reads as a hands-on task ("write and execute a prompt"); the exam tests it at K2, so learn what a multimodal model can do, not only how to run one [KB#1535].

## 4. Core concepts, explained

Each objective has its own heading with its id and level, so a bank item can refer to it, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording; a bracketed entry after a sentence is a verified detail from the syllabus text. Each chapter opens with its length, its share of the exam and an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The six applied (K3) objectives carry a Worked example, a Try it and a Now alone block, in that order; their answers are in section 9.

**Chapter 1: Introduction to Generative AI for Software Testing (100 minutes) [KB#706]; exam: 7 questions, K1 = 1, K2 = 6, K3 = 0 [KB#1914]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Symbolic AI / classical machine learning / deep learning / generative AI | Symbolic AI follows written rules; classical machine learning needs prepared data, chosen features and training; deep learning learns features itself with neural networks; generative AI creates new content by mimicking its training data [KB#1955]. |
| Token / embedding | A token is a unit of text (character, sub-word or word); an embedding is the numerical vector that stands for a token, with similar meanings close together [KB#1957]. |
| Foundation / instruction-tuned / reasoning LLM | Foundation: general-purpose, needs adaptation. Instruction-tuned: tuned on prompt and expected-response pairs. Reasoning: adds structured multi-step reasoning for high-cognitive-load tasks [KB#1961]. |
| LLM / SLM | An SLM is a compact model with fewer parameters, lightweight and focused [KB#1962]. |
| Multimodal LLM / vision-language model | A vision-language model is the subset that joins visual and textual information [KB#1963]. |
| AI chatbot / LLM-powered testing application | A chatbot is a conversational interface; an LLM-powered application integrates the LLM through an API for well-defined, often automated tasks [KB#1965]. |

### GenAI-1.1.1 Recall different types of AI (K1) {#GenAI-1.1.1}
Syllabus objective [KB#1532].

Four types sit on one spectrum: symbolic AI (rules and symbols), classical machine learning (data-driven, with data preparation, feature selection and training, for example defect categorization), deep learning (neural networks that learn features themselves) and generative AI (deep learning that creates new text, images or code by mimicking patterns in its training data) [KB#1955]. For testing, the advantage is that a pre-trained model can be applied to a test task directly, without an extra training phase, at the price of the risks of the risk chapter [KB#1956].

### GenAI-1.1.2 Explain the basics of generative AI and large language models (K2) {#GenAI-1.1.2}
Syllabus objective [KB#1533].

An LLM reads text as tokens and turns each token into an embedding, a vector in which similar meanings sit close together [KB#1957]. The transformer architecture lets it weigh how tokens relate; at inference it predicts the next token, so the text is statistically plausible, and "plausible is not necessarily correct" [KB#1958]. Because inference is probabilistic and depends on settings, the same input can give different outputs [KB#1959]. The context window is how much preceding text, in tokens, the model considers: larger gives more coherence over long passages, for example a big test log, but costs more computation and time [KB#1960]. An SLM is the compact variant [KB#1962].

### GenAI-1.1.3 Distinguish between foundation, instruction-tuned and reasoning LLMs (K2) {#GenAI-1.1.3}
Syllabus objective [KB#1534].

Training happens in stages. A foundation LLM is general-purpose and usually needs adaptation; an instruction-tuned LLM is derived from it and fine-tuned on prompt and expected-response pairs so it follows instructions; a reasoning LLM extends instruction tuning with structured multi-step reasoning and suits high-cognitive-load tasks [KB#1961]. Pick by the task: drafting and formatting needs instruction following, prioritisation or estimation needs reasoning.

### GenAI-1.1.4 Write and execute a given prompt addressing a test task using a multimodal LLM model (K2) {#GenAI-1.1.4}
Syllabus objective [KB#1535].

A multimodal LLM processes several modalities such as text and images; vision-language models are the subset joining visual and textual information. In testing they can read screenshots and GUI wireframes together with text such as defect reports or user stories, for example to spot a mismatch between the expected and the shown screen [KB#1963]. Treat the image as input data in the prompt and check the answer against what you can see.

### GenAI-1.2.1 Give examples of key LLM capabilities for test tasks (K2) {#GenAI-1.2.1}
Syllabus objective [KB#1536].

The syllabus names seven capabilities: requirements analysis and improvement, test case creation support, test oracle generation (expected results), test data generation, test automation support, test result analysis, and testware creation such as plans, reports and defect reports [KB#1964]. Learn them as seven verbs a tester already performs.

### GenAI-1.2.2 Compare interaction models when using GenAI for software testing (K2) {#GenAI-1.2.2}
Syllabus objective [KB#1537].

Two ways to reach an LLM. A chatbot is conversational, quick, good for routine tasks, exploration and onboarding, and open to non-technical stakeholders. An LLM-powered testing application integrates the LLM by API into test tools for well-defined, often automated tasks, with more customization and scalability; advanced ones embed agents [KB#1965]. Either way, results depend on prompt quality [KB#1965].

**Chapter 2: Prompt Engineering for Effective Software Testing (365 minutes) [KB#704]; exam: 11 questions, K1 = 0, K2 = 6, K3 = 5 [KB#1915]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| System prompt / user prompt | The system prompt is set once by the developer or tester, stays constant for the session and holds role, context and constraints; a user prompt is the changing input of each interaction [KB#713]. |
| Zero-shot / one-shot / few-shot | No example, one example, more than one example [KB#713]. |
| Prompt chaining / meta prompting | Chaining splits the task into steps and checks each result; meta prompting asks the LLM to write or refine the prompt itself [KB#1966]. |
| Which technique fits | Precision with human checks: chaining. Repetitive pattern or fixed output format: few-shot. Flexible, new task or crafting prompts: meta [KB#1971]. |
| Precision / recall | Precision is how many generated items are correct; recall is how many of the relevant items were found [KB#714]. |
| Accuracy / relevance and contextual fit | Accuracy compares output with expert-written cases or requirements; relevance asks whether the output suits this context and test basis [KB#714]. |

### GenAI-2.1.1 Give examples of the structure of prompts used in generative AI for software testing (K2) {#GenAI-2.1.1}
Syllabus objective [KB#1538].

A structured test prompt has six components: role, context, instruction, input data, constraints and output format [KB#713]. Role sets the perspective, context gives the test object and background, the instruction is a clear imperative task, input data carries the story, criteria or code, constraints restrict how the task is done, and the output format fixes the shape of the answer.

```text
ROLE: You are a senior test analyst for a banking web application.
CONTEXT: We test the "transfer funds" feature of an online banking portal.
INSTRUCTION: Derive test conditions and boundary-value test cases for the amount field.
INPUT DATA: User story and acceptance criteria pasted here.
CONSTRAINTS: Do not invent rules that are not given. If information is missing, list it as a question instead of guessing.
OUTPUT FORMAT: A table with columns: ID, condition, input value, expected result, rule source (quote the criterion).
```

The constraint "do not invent rules" and the "rule source" column are direct mitigations for hallucination [KB#715].

### GenAI-2.1.2 Differentiate core prompting techniques for software testing (K2) {#GenAI-2.1.2}
Syllabus objective [KB#1539].

Three core techniques [KB#713]. Prompt chaining breaks a task into steps and checks and refines each result before the next prompt, which raises accuracy on complicated tasks [KB#1966]. Few-shot prompting puts examples in the prompt: none is zero-shot, one is one-shot, more than one is few-shot [KB#713]. Meta prompting uses the LLM to generate or refine prompts, and lets a tester who is unsure how to prompt co-create the prompt with the model [KB#1966].

### GenAI-2.1.3 Distinguish between system prompts and user prompts (K2) {#GenAI-2.1.3}
Syllabus objective [KB#1540].

The system prompt is typically set by the developer or tester, stays constant for the session and sets the rules (role, context, constraints, for example a formal tone and no speculation); the user prompt is the input of each interaction and changes every time [KB#713]. The model reads both together.

### GenAI-2.2.1 Apply generative AI to test analysis tasks (K3) {#GenAI-2.2.1}
Syllabus objective [KB#1541].

Test analysis tasks that GenAI can support: finding potential defects (ambiguities, inconsistencies, gaps) in the test basis, generating test conditions, prioritizing conditions by risk level, supporting coverage analysis by mapping requirements to conditions, and suggesting test techniques [KB#1967]. The quality of the input drives the quality of the output, and the result is a draft you verify [KB#1967].

*Worked example.* A story says: "A member redeems loyalty points at checkout; 100 points are worth 1 EUR; at most 50% of the basket may be paid with points." Data are illustrative.
- Step 1 (prompt chaining): ask for ambiguities only, with the constraint "do not invent rules; list questions".
- Model output: Q1 does the basket include shipping? Q2 how are points rounded? Q3 is there a minimum number of points? Q4 "points expire after 12 months".
- Human check: Q1, Q2, Q3 are real gaps and go to the product owner as questions. Q4 appears nowhere in the story, so it is a hallucinated rule and is rejected.
- Step 2, after the answers (shipping excluded, rounded down): ask for test conditions with a risk score.
- Condition 1: basket 80 EUR, maximum 50% is 40 EUR, so at most 4000 points are accepted.
- Condition 2: basket 12.50 EUR, maximum 6.25 EUR, so 625 points.
- Condition 3: the customer holds 1000 points (10 EUR) on an 80 EUR basket: all 1000 points are usable.
- Risk: money is involved, likelihood 4 and impact 5 on a scale of five give score 20, so condition 1 and 2 are run first.

*Try it.* A gift card story says: "The balance can be used for part of a payment; the card expires 12 months after purchase." The first chained prompt returned two ambiguities: what happens to the remaining balance after a part payment, and whether the card can pay shipping. Finish: name one more ambiguity the model missed, write the constraint line that stops it from inventing rules, and say what you do with the model's extra line "cards can be refunded in cash".

*Now alone.* A parking app charges 2 EUR per started hour, at most 20 EUR per day, and the first 10 minutes are free. Write the six components of the prompt (one line each) that asks for test conditions, list four conditions you would expect with one boundary value each, and say which part of the model's answer you must check by hand.

### GenAI-2.2.2 Apply generative AI to test design and test implementation tasks (K3) {#GenAI-2.2.2}
Syllabus objective.

Typical tasks: drafting test cases with preconditions, inputs, expected results and coverage criteria, synthesizing representative and privacy-preserving test data, generating automated scripts from structured test cases, and scheduling and prioritizing execution [KB#1968]. You supply the technique and the rules; the model supplies the volume; you review every item.

*Worked example.* A field accepts a transfer amount from 0.01 to 5000.00 EUR with two decimals. You ask for 2-value boundary value analysis as a table.
- Model draft: 0.00, 0.01, 5000.00, 5001.00.
- Expected 2-value set: each boundary with its neighbour in the adjacent partition, so 0.00, 0.01, 5000.00 and 5000.01.
- Review result: three values are right; 5001.00 is not the closest neighbour of a two-decimal field, so it is edited to 5000.01.
- Test data: ask for 20 synthetic customers with invented names and IBAN-like strings; none comes from production, so no real person is exposed.

*Try it.* A quantity field accepts whole numbers from 1 to 99. The model drafted 0, 1, 99, 100 and 101 for 2-value boundary value analysis. Finish: say which value is surplus and write the constraint line that fixes the technique in the prompt.

*Now alone.* A password must have 8 to 64 characters. Ask for 2-value boundary value test cases as a table: give the lengths you expect and one check you run on the model's draft before you accept it.

### GenAI-2.2.3 Apply generative AI to automated regression testing (K3) {#GenAI-2.2.3}
Syllabus objective [KB#1543].

Typical activities: implementing keyword-driven scripts, impact analysis from code changes to focus regression where it is most needed, self-healing scripts that adapt to small UI or API changes, automated reports and dashboards, and defect reports with root-cause support [KB#1969]. Testers must be aware that GenAI can make mistakes, so the output is checked depending on the risk [KB#1969].

*Worked example.* A suite holds 120 keyword-driven regression tests. A change touches the checkout module.
- Impact analysis by the model proposes 18 tests.
- The traceability matrix shows 22 tests that touch checkout, so the model missed 4; the reviewer adds them and runs 22 tests, which is 18.3% of the suite.
- Self-healing: the locator "#pay-btn" was renamed "#pay-now"; the healed script clicked a button labelled "Pay later" and the test passed wrongly. Rule: after healing, assert the label of the target element.

*Try it.* A suite has 50 API tests. The endpoint field "qty" was renamed "quantity". The model proposes updating 9 scripts; a text search shows 11 scripts use "qty". Finish: how many did it miss, and which two checks do you run before merging the change?

*Now alone.* A nightly run of 200 GUI tests shows 14 failures after a front-end release. The model says "all 14 are locator drift, heal them". List the steps you take before you accept any healing.

### GenAI-2.2.4 Apply generative AI to test monitoring and control (K3) {#GenAI-2.2.4}
Syllabus objective (topic and level from the chapter list; see the note in section 3).

GenAI can analyse monitoring data and trends, give insight for control (reprioritizing tests, adjusting schedules, reallocating resources), draft completion insights and lessons learned, and build dashboards and plain-language summaries [KB#1970]. Numbers that the model reports must be recomputed from the source data.

*Worked example.* A run of 200 tests ends with 176 passed, 14 failed and 10 blocked. The model's summary says "pass rate 92%".
- Recomputation: 176 / 200 is 88% passed, 14 / 200 is 7% failed and 10 / 200 is 5% blocked.
- The 92% is a calculation error of the model; the exit criterion "pass rate at least 90%" is not met.
- Control action proposed by the model and accepted by the lead: rerun the 14 failed and unblock the 10 blocked tests first.

*Try it.* A sprint has 150 tests: 120 passed, 18 failed, 12 blocked. The model's summary says "80% passed, 20% failed". Finish: recompute the three percentages and say what the summary hides.

*Now alone.* Daily open defects: Monday 4, Tuesday 6, Wednesday 9, Thursday 13. The model predicts "defects will fall next week". Say what you check and what you ask in a second prompt.

### GenAI-2.2.5 Select and apply appropriate prompting techniques for a given context and test task (K3) {#GenAI-2.2.5}
Syllabus objective.

The syllabus table matches task features to techniques: prompt chaining for complex tasks needing precision with human verification at each step, few-shot prompting for repetitive or constrained output formats such as Gherkin or keyword-driven scripts, meta prompting for flexible, new tasks and for crafting prompts [KB#1971]. Techniques combine: meta prompting makes a first prompt, which holds examples you adapt (few-shot), and the work is split into checked subtasks (chaining) [KB#1966].

*Worked example.* Three tasks and the choice.
- Task A, 30 Gherkin scenarios in one fixed layout from 30 user stories: few-shot, because a pattern repeats.
- Task B, find gaps in a long specification with a human check after each section: prompt chaining, because precision and verification matter.
- Task C, you do not know how to prompt for anomaly detection in logs: meta prompting, because the model helps craft the prompt.

*Try it.* Task: produce keyword-driven scripts from 25 test cases, using your framework's fixed keyword list. Finish: choose the technique or techniques and give the reason.

*Now alone.* Match each task to a technique. (1) Convert 60 defect reports into one fixed JSON layout. (2) Find contradictions across a long requirements document, checking after every section. (3) You have no idea how to ask for anomaly detection on test logs.

### GenAI-2.3.1 Understand the metrics for evaluating the results of generative AI on test tasks (K2) {#GenAI-2.3.1}
Syllabus objective [KB#1546].

The syllabus lists seven metrics: accuracy, precision, recall, relevance and contextual fit, diversity, execution success rate and time efficiency; because LLMs are non-deterministic, they must rest on statistically relevant data, not one run [KB#714]. The numeric definitions below are our common-sense reading of the syllabus descriptions.

*Worked example.* The model generates 20 test cases for a requirement with 12 required scenarios. Data are illustrative.
- 15 of the 20 are valid and relevant: precision 15 / 20 = 75%.
- Together the valid ones cover 9 of the 12 scenarios: recall 9 / 12 = 75%.
- 16 of the 20 scripts run without syntax errors: execution success rate 16 / 20 = 80%.
- Generation took 6 minutes and review 25 minutes against 90 minutes by hand: time saved (90 - 31) / 90 = 65.6%; counting only generation would claim 93% and is misleading.

### GenAI-2.3.2 Give examples of techniques for evaluating and iteratively refining prompts (K2) {#GenAI-2.3.2}
Syllabus objective [KB#1547].

Five techniques: iterative prompt modification, A/B testing of prompts (two versions scored on the same metrics), output analysis, integrating user feedback, and adjusting prompt length and specificity [KB#714]. Change one element at a time so you know what caused a score change, and share good prompts in a library.

**Chapter 3: Managing Risks of Generative AI in Software Testing (160 minutes) [KB#708]; exam: 10 questions, K1 = 3, K2 = 6, K3 = 1 [KB#1916]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Hallucination / reasoning error / bias | Hallucination: output that appears factually incorrect or irrelevant to the task. Reasoning error: faulty logic such as cause and effect or conditions. Bias: a skew that comes from the training data [KB#715]. |
| Lower temperature / random seed | Lower temperature narrows the distribution and gives more consistent but less creative output; a seed makes the pseudo-random sequence repeatable where the implementation allows it [KB#1973]. |
| Context manipulation / request manipulation | The first overflows the context window to extract training data; the second feeds misleading input such as images to disrupt the output [KB#1975]. |
| Data minimization / anonymization or pseudonymization | Minimization sends only the necessary non-sensitive data; anonymization or pseudonymization masks or replaces the sensitive data [KB#716]. |
| Regulation / standard / framework | The EU AI Act is a regulation; the two ISO/IEC documents are standards; the NIST AI Risk Management Framework is a framework [KB#717]. |

### GenAI-3.1.1 Recall the definitions of hallucinations, reasoning errors and biases in Generative AI systems (K1) {#GenAI-3.1.1}
Syllabus objective [KB#1548].

Hallucinations are output that appears factually incorrect or irrelevant to the task, for example fictitious test cases or tests for a nonexistent acceptance criterion. Reasoning errors are misread logical structures such as cause and effect or conditional logic; test planning and prioritization are typical places. Biases originate in the training data, for example a model trained mostly on English text underrepresenting other languages [KB#715].

### GenAI-3.1.2 Identify hallucinations, reasoning errors and biases in LLM output (K3) {#GenAI-3.1.2}
Syllabus objective [KB#1549].

Detection by type [KB#715]: hallucinations by cross-verification against documentation, consulting domain experts and consistency checks; reasoning errors by logical validation and by output testing, that is running the generated tests; biases by reviewing whether the testware fairly represents the strategy and coverage, for example too few non-functional tests. How much effort detection gets depends on the estimated risk.

*Worked example.* Specification: "10% discount for orders over 100 EUR; no discount on gift cards; one coupon per order." The model's test cases are reviewed. Data are illustrative.
- Case A, "a 150 EUR order with GOLD loyalty tier gets 15%": no tier exists in the specification, so this is a hallucination. Detection: cross-verification against the specification.
- Case B, "an order of exactly 100 EUR gets 10%": "over 100" excludes 100, so this is a reasoning error. Detection: logical validation, then output testing.
- Case C, all customers have English names and there is no performance or accessibility case: bias in language and in test types. Detection: review against the test strategy.

*Try it.* Specification: "Free shipping for orders of 50 EUR or more; express shipping always costs 9 EUR." The model proposes T1 "express shipping is free for orders over 50 EUR", T2 "an order of 49.99 EUR gets free shipping", T3 "an order of exactly 50 EUR gets free shipping". Finish: classify each as correct, hallucination or reasoning error and name the detection method for each.

*Now alone.* A model generated 12 test cases for a login feature: every username looks English, 11 cases are functional, 1 is a performance case, none covers accessibility. Name the problem, one way to detect it and one mitigation.

### GenAI-3.1.3 Summarize mitigation techniques for GenAI hallucinations, reasoning errors and biases in software test tasks (K2) {#GenAI-3.1.3}
Syllabus objective [KB#1550].

Five techniques [KB#715]: provide complete context in the prompt, split the work with prompt chaining and verify each output, use clear data formats, select an appropriate model, and compare results across models. Problems are more likely when prompts are poorly designed or the context is missing.

### GenAI-3.1.4 Recall mitigation techniques for non-deterministic behavior of LLMs (K1) {#GenAI-3.1.4}
Syllabus objective [KB#1551].

Lower the temperature and set a random seed where the implementation supports it; complete reproducibility cannot be guaranteed [KB#715] [KB#1973]. The price of a lower temperature is less creativity and diversity.

### GenAI-3.2.1 Explain key data privacy and security risks associated with using generative AI in software testing (K2) {#GenAI-3.2.1}
Syllabus objective [KB#1552].

Privacy concerns: unintentional exposure of sensitive data in outputs, lack of control over how a tool stores and uses data, and compliance risks under data-protection rules such as the GDPR. Security risks: attacks on LLM-powered test infrastructure, exploitation of LLM vulnerabilities to alter behavior or extract data, and malicious input meant to mislead the model [KB#1974].

### GenAI-3.2.2 Give examples of data privacy and vulnerabilities in using Generative AI in software testing (K2) {#GenAI-3.2.2}
Syllabus objective [KB#1553].

Four attack vectors in v1.1: context manipulation (overflow the context window with long prompts so the model may reveal snippets of training data), request manipulation (for example images that provoke hallucinations in acceptance criteria), data poisoning (for example fake evaluations when rating AI-generated test results) and malicious code generation (for example code that opens a channel to a malicious IP address) [KB#716] [KB#1975].

### GenAI-3.2.3 Summarize mitigation strategies to protect data privacy and enhance security in Generative AI for software testing (K2) {#GenAI-3.2.3}
Syllabus objective [KB#1554].

Privacy measures: data minimization, anonymization or pseudonymization, secure storage and transmission, and training. Additional measures: systematic human review of generated output, comparison with another LLM, a secure operating environment, regular security audits and keeping up to date [KB#716]. The environment can be a commercial secure offering from the provider, a secure cloud or the organization's own infrastructure; involving security, legal, the CTO or the CISO is highly recommended [KB#1976].

### GenAI-3.3.1 Explain the impact of task characteristics and model usage on the energy consumption of Generative AI in software testing (K2) {#GenAI-3.3.1}
Syllabus objective [KB#1555].

Task complexity and the computing resources it needs drive energy use. Generating one image with a powerful model can use as much energy as fully charging a smartphone, while text uses only a small percentage; across millions of users the effect is significant CO₂. Limiting unnecessary model interactions is the mitigation named [KB#967]; right-sizing the model is the related skill listed under the skills objective [KB#1985].

### GenAI-3.4.1 Recall examples of AI regulations, standards and best practice frameworks relevant to Generative AI in software testing (K1) {#GenAI-3.4.1}
Syllabus objective [KB#1556].

Four to recall: ISO/IEC 42001:2023 (AI management system), ISO/IEC 23053:2022 (framework for AI systems using machine learning), the EU AI Act (regulation) and the NIST AI Risk Management Framework 1.0 (US) [KB#717]. This page is not legal advice.

**Chapter 4: LLM-Powered Test Infrastructure for Software Testing (110 minutes) [KB#709]; exam: 5 questions, K1 = 0, K2 = 5, K3 = 0 [KB#1917]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| RAG / fine-tuning | RAG changes the context handed to the model at question time; fine-tuning changes the model by further training on a targeted dataset [KB#718] [KB#1980]. |
| Front end / back end / LLM | Front end is the user interface; back end handles authentication, data retrieval and prompt preparation and talks to the LLM; the LLM is a third-party API or an in-house model [KB#1977]. |
| Autonomous / semi-autonomous agent | Autonomous agents work with minimal human intervention; semi-autonomous agents have periodic human oversight, preferred for critical tasks [KB#1979]. |
| Retrieval step / generation step | Retrieval finds similar chunks in the vector database; generation lets the LLM answer using them as context [KB#718]. |
| Chatbot / test tool with GenAI / in-house tool | The three LLMOps approaches; they can be used together [KB#719] [KB#1981]. |

### GenAI-4.1.1 Explain key architectural components and concepts of LLM-powered test infrastructure (K2) {#GenAI-4.1.1}
Syllabus objective [KB#1557].

A front end for testers, a back end for authentication, data retrieval and prompt preparation, and the LLM itself, hosted by a third party or in-house; the back end can also use vector databases for semantic retrieval with embeddings [KB#1977]. The LLM is a smart processing component, not just a server.

### GenAI-4.1.2 Summarize Retrieval-Augmented Generation (K2) {#GenAI-4.1.2}
Syllabus objective [KB#1558].

RAG splits documents into chunks (for example 256 to 512 tokens), encodes each as an embedding stored in a vector database; at query time the query is encoded, semantically similar chunks are retrieved (retrieval) and passed to the LLM as context (generation) for a grounded answer [KB#718]. In testing it lets the infrastructure use the company's current specifications, requirements and test data [KB#1978].

*Arithmetic for orientation (our example):* a specification of 12,000 tokens in chunks of 512 tokens gives ceil(12,000 / 512) = 24 chunks [calc]; fetching the 4 best gives about 2,048 tokens of context [calc].

### GenAI-4.1.3 Explain the role and application of LLM-powered agents in automating test processes (K2) {#GenAI-4.1.3}
Syllabus objective [KB#1559].

Agents are LLM-based applications for semi-autonomous or autonomous processing of defined tasks that can act by calling a predefined set of functions called tools; several agents coordinating is called orchestration. They share the risks of hallucinations, reasoning errors and biases; mitigate with automated verification of their results or semi-autonomous agents for critical tasks [KB#1979]. Agent-based automation is described as moving from script-based to goal-driven execution [KB#698].

### GenAI-4.2.1 Explain the fine-tuning of language models for specific test tasks (K2) {#GenAI-4.2.1}
Syllabus objective [KB#1560].

Fine-tuning adapts a pre-trained model (an LLM or SLM) to a task or domain by further training on a targeted dataset, for example to turn user stories into test cases in the organization's format. Challenges: high-quality task-specific data, overfitting, opacity of the model's reasoning, and heavy compute [KB#1980].

### GenAI-4.2.2 Explain LLMOps and its role in deploying and managing LLMs for test tasks (K2) {#GenAI-4.2.2}
Syllabus objective [KB#1561].

LLMOps is the set of practices, tools and processes for developing, deploying and maintaining LLMs in production [KB#1981]. Three deployment approaches: using an AI chatbot, using a test tool with generative AI capabilities, and in-house development of a GenAI-based test tool; they are not exclusive and can be combined, with RAG and fine-tuning added [KB#719] [KB#1981].

**Chapter 5: Deploying and Integrating Generative AI in Test Organizations (80 minutes) [KB#710]; exam: 7 questions, K1 = 4, K2 = 3, K3 = 0 [KB#1918]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Shadow AI / approved tools | Shadow AI is the use of unapproved personal AI tools, with security, compliance and intellectual-property risks [KB#1982]. |
| Adoption phases | Discovery; initiation and usage definition; utilization and iteration. They can run in parallel for different use cases [KB#719] [KB#1984]. |
| Selection criteria | Model performance, fine-tuning potential, recurring cost, community and support [KB#719]. |
| Tester role / test manager role | Testers become AI-assisted test specialists; test managers add AI strategy, AI risk management and governance [KB#1986]. |

### GenAI-5.1.1 Recall the risks of shadow AI (K1) {#GenAI-5.1.1}
Syllabus objective [KB#1562].

Three risk areas: information security and data privacy weaknesses, compliance and regulatory issues, and vague intellectual property [KB#1982].

### GenAI-5.1.2 Explain the key aspects to consider when defining a Generative AI strategy for software testing (K2) {#GenAI-5.1.2}
Syllabus objective [KB#1563].

Define measurable test objectives; select LLMs aligned with them; protect input data quality; train the team; collect metrics on the effectiveness of GenAI results; set process guidelines for sensitive data, transparency (what was generated with GenAI) and quality gates with review of generated testware [KB#1983].

### GenAI-5.1.3 Summarize key criteria for selecting LLMs/SLMs for software test tasks in a given context (K2) {#GenAI-5.1.3}
Syllabus objective [KB#1564].

Four criteria: model performance on your test tasks, fine-tuning potential, recurring cost, and community and support [KB#719].

*Cost arithmetic (hypothetical prices):* if input tokens cost 3 and output tokens 15 currency units per million, a task with 2,000 input and 1,500 output tokens costs 2,000 × 3 / 1,000,000 + 1,500 × 15 / 1,000,000 = 0.0285 units [calc]; fifty such stories cost 1.425 units [calc]. Compare vendors with your own token counts.

### GenAI-5.1.4 Recall key phases in the adoption of Generative AI in a test organization (K1) {#GenAI-5.1.4}
Syllabus objective [KB#1565].

Discovery; initiation and usage definition; utilization and iteration [KB#719]. The phases can run in parallel for different use cases, and early concerns such as fear of job displacement should be addressed [KB#1984].

### GenAI-5.2.1 Explain the essential skills and knowledge areas required for testers to work effectively with generative AI in test processes (K2) {#GenAI-5.2.1}
Syllabus objective [KB#1566].

Prompt engineering techniques, understanding of context windows, test review methods, knowledge of the risks and their mitigations, data sanitization before sharing testware with an LLM, and choosing right-sized models to limit cost and energy [KB#1985].

### GenAI-5.2.2 Recall strategies for cultivating AI skills within test teams to support the adoption of Generative AI in test activities (K1) {#GenAI-5.2.2}
Syllabus objective.

Hands-on practice with several models, structured learning paths, peer learning, and internal communities of practice that share prompt pattern libraries; a prompt pattern is a reusable template for crafting effective prompts [KB#1985].

### GenAI-5.2.3 Recognize how test processes and responsibilities shift within a test organization when adopting Generative AI (K1) {#GenAI-5.2.3}
Syllabus objective.

Testers evolve into AI-assisted test specialists who review AI output, refine prompts and maintain test-specific prompt libraries; test managers add an AI-based test strategy, AI-based risk management and monitoring and control of AI-based test processes [KB#1986].

## 5. How it is done in practice — step by step

A first-day procedure for turning one user story into reviewed test assets with an LLM, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same eight steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Classify the data and choose the tool | the story, its attachments and the list of approved tools | a list of what may be sent to a model, with the sensitive items masked or replaced, and the approved tool named [KB#1982] [KB#716] | no personal or confidential value is left in the prompt text and the tool is on the approved list |
| 2. Choose the model for the task | the task type | one model type: reasoning for prioritisation or estimation, instruction-tuned for drafting, multimodal for screenshots [KB#1961] [KB#1963] | the choice is written down with one reason |
| 3. Write the six-component prompt | the story, the rules, the test technique | a prompt with role, context, instruction, input data, constraints (including "do not invent rules") and output format [KB#713] | all six components are present and the output format is a table you can check |
| 4. Chain the work with checks | the prompt | step outputs: ambiguities, then conditions, then cases, each checked by a person before the next step [KB#1966] | every step output is marked accepted, edited or rejected |
| 5. Control randomness | the model settings | a lower temperature or a seed where supported, and a note that reproducibility is not guaranteed [KB#1973] | the settings are recorded next to the prompt |
| 6. Review and test the output | the generated cases or scripts and the test basis | cross-verification against the specification, a consistency check, and the generated tests run once [KB#715] | each item traces to a rule in the test basis and every script was executed |
| 7. Measure | the reviewed output | precision, recall, execution success and time including review [KB#714] | each metric has a number and the time includes the review effort |
| 8. Refine and record | the metrics and the errors found | a second prompt version compared by A/B on the same metrics; the better prompt saved in the shared library; the AI-generated items marked [KB#714] [KB#1983] | one prompt element changed at a time and the winner is stored |

Tools that fit: an approved chatbot or an LLM-powered test tool, a tracker for stories and defects, a spreadsheet for the metrics and a shared repository for the prompt library.

## 6. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A logistics company's QA team of five writes many test cases per sprint from user stories in a tracker, plus Gherkin for its API suite.

**Problem.** Writing takes a large part of the sprint's testing time, reviewers keep finding missing negative cases, and a trial with an unstructured chatbot prompt produced test cases for a discount rule that did not exist.

**Applied from CT-GenAI, step by step.**
- Step one: customer names in the stories are replaced with synthetic records and only the approved enterprise tool is allowed; this ends the use of personal accounts.
- Step two: a reasoning model is chosen for prioritisation and an instruction-tuned model for the drafting.
- Step three: the team adopts the six-component prompt with the constraint "list missing information as questions".
- Step four: a three-step chain (ambiguities, conditions, Gherkin) with a human check after each step.
- Step five: the temperature is lowered and the setting is recorded with the prompt.
- Step six: every generated case is traced to a rule in the story; the scripts are run; the reviewer catches one case for a rule that is not in the story, which is a hallucination.
- Step seven: for three sprints the team measures precision, recall of the required scenarios, and time including review.
- Step eight: two prompt versions are compared by A/B; the better one goes into the prompt library.

**Measurable outcome (hypothetical).** Precision rises from a little over half to about four fifths, recall of the required scenarios rises by a similar margin, and authoring time drops by about half after review time is counted.

**Lesson.** Constraints, chaining and measurement made the output trustworthy; the model choice mattered less than the review step.

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Pasting production data into a public chatbot | Convenience | Data minimization, masking, approved tools [KB#716] [KB#1982] | Screenshots with real customer names in prompts |
| Trusting plausible output | LLMs predict likely text, and plausible is not necessarily correct | Cross-verify against the test basis and run the tests [KB#715] [KB#1958] | Tests reference rules nobody can find in the specification |
| One giant prompt | Wanting everything at once | Prompt chaining with checks [KB#1966] | Output looks complete but has silent gaps |
| No examples for a repetitive format | Skipping the effort | Few-shot prompting with curated examples [KB#1971] | The output format drifts between runs |
| Judging by one run | Non-determinism is ignored | Repeat and use statistically relevant samples [KB#714] [KB#1959] | "It worked yesterday" |
| Reporting time saved without review time | A flattering metric | Count generation plus review [KB#714] | Savings reported far above what reviewers feel |
| Shadow AI | Faster than waiting for approval | Offer approved tools and a roadmap [KB#1982] [KB#1983] | Team members using personal accounts |
| Ignoring bias and coverage skew | Fluent output hides gaps | Check test-type balance, language and persona coverage [KB#715] | Almost no non-functional tests generated |
| Healed locators accepted blindly | Self-healing hides real changes | Review each healed step and assert what the element is [KB#1969] | Tests pass while the screen changed |

## 8. Mentor notes for a fresh QA engineer

**Learn first:** the six prompt components and the three techniques; practise them on a user story from your own project (with non-sensitive content). Learn what tokens and the context window are so you can explain why a long log gets truncated or loses detail [KB#1960].

**Practise this week:** take one user story, run the three-step chain, and score the result with precision and recall against a reference set you wrote yourself. Keep the prompts in a shared file.

**A mistake juniors make:** accepting generated test data or scripts without running them. Output testing, that is executing what the model wrote, is one of the syllabus's own detection methods [KB#715].

**Show the skill at work:** bring a one-page summary to your lead with measured precision, recall and time including review, and a list of the data you did not send to the model and why [KB#714].

## 9. Exam preparation

Format: 40 questions, 46 points, pass at 30 points, 60 minutes, 25% extra time for non-native candidates [KB#700] [KB#701] [KB#702] [KB#703]. That is 90 seconds a question [calc].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes: hours = 30 × chapter minutes / 815, rounded to the nearest hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Introduction | 4 [calc] | AI types, tokens, context window, the three LLM kinds, chatbot versus application |
| 2 Prompt engineering | 13 [calc] | write and test prompts; the six applied objectives; the metric table |
| 3 Risks | 6 [calc] | classify errors, detection and mitigation, attack vectors, regulations |
| 4 Infrastructure | 4 [calc] | architecture, RAG steps, agents, fine-tuning, LLMOps |
| 5 Adoption | 3 [calc] | shadow AI, strategy, selection criteria, phases, roles |

**Spaced calendar, six weeks** (our suggestion). New material follows the table above, so the study hours add up to 30 [calc]; the last week is the mock and the official sample exam, so the whole plan is 34 hours [calc]. Recall cells of 15 minutes are taken from the week's hours and redo the closed-book Recall prompts of an earlier week.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 6 [calc] | chapter 1, then the start of chapter 2 | none yet | the Worked example of the first applied objective |
| 2 | 6 [calc] | chapter 2, the six applied objectives | chapter 1 prompts | one Try it |
| 3 | 6 [calc] | end of chapter 2, start of chapter 3 | chapter 1 and 2 prompts | the Now alone blocks |
| 4 | 6 [calc] | end of chapter 3, start of chapter 4 | chapter 2 prompts, then chapter 3 | the Try it of the risk chapter |
| 5 | 6 [calc] | end of chapter 4, chapter 5 | chapters 1 to 3 mixed | metric drills by hand |
| 6 | 4 [calc] | none | the prompts of your weakest three chapters | the mock of the practice bank, then the official sample exam A |

**Error log** (copy it, one row per wrong answer on the mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-genai-__ | GenAI-_._._ | | |

**Ready when:** the mock of the practice bank scores at least 32 of 40 [calc] (80%, because this bank is easier than the real exam, so we ask for more than the 30-point pass mark), and no objective has two open rows in the error log. Then sit the official sample exam. A score on this bank is not a score on the exam: ISTQB's own sample exam is the readiness test.

**Traps in the wording.** (1) System prompt means constant and developer-defined; user prompt means the changing input [KB#713]. (2) Zero-shot has no example, one-shot one, few-shot more than one [KB#713]. (3) Lowering the temperature reduces randomness and also creativity [KB#1973]. (4) RAG changes the context, fine-tuning changes the model [KB#718] [KB#1980]. (5) "Context Manipulation" is the v1.1 name of the attack that v1.0 called data exfiltration [KB#698] [KB#696]. (6) The K3 items give a described situation and ask which technique, classification or mitigation to choose: match the features to the tables in this page.

Practice: the original practice bank is one mock of forty items, with the same chapter and K-level split as the exam table [KB#1914] [KB#1915] [KB#1916] [KB#1917] [KB#1918], in practice/ct-genai.md; its key and the reason for every wrong option are apart in practice/ct-genai.key.md. The official sample exam is published by ISTQB (a link only, we do not copy it): Sample Exam A questions (https://istqb.org/?sdm_process_download=1&download_id=6309) and answers (https://istqb.org/?sdm_process_download=1&download_id=6301) [KB#712].

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A tester wants the same output structure for every user story. Which technique fits best? a) Meta prompting   b) Few-shot prompting   c) Zero-shot prompting   d) Prompt chaining

*Try it.* Taster 2. A team lowers the temperature of a model. Which statement is correct? a) Outputs become more consistent and less creative   b) Outputs become more creative and less consistent   c) The context window gets larger   d) Reproducibility is guaranteed

*Try it.* Taster 3. Of 24 generated test cases, 18 are valid. What is the precision? a) 18%   b) 24%   c) 75%   d) 133%

*Try it.* Taster 4. Which approach lets an LLM answer from the company's current specification without retraining the model? a) Fine-tuning   b) Retrieval-Augmented Generation   c) Lowering the temperature   d) Larger context window only

*Try it.* Taster 5. Staff use personal chatbot accounts to summarize defect logs that contain customer emails. Which risk set matches? a) Energy use and bias   b) Security and data privacy weaknesses, compliance issues and vague intellectual property   c) Overfitting and opacity   d) Context overflow only

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. Few-shot examples fix a repetitive output pattern.
- 2: a. A lower temperature narrows the distribution, trading creativity for consistency.
- 3: c. 18 / 24 = 75% [calc].
- 4: b. RAG hands current chunks to the model as context; fine-tuning would change the model.
- 5: b. These are the three shadow AI risk areas.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- GenAI-2.2.1: Try it: a third ambiguity is whether the last day of validity counts; the constraint line is "Do not invent rules that are not given; list missing information as questions"; the cash refund is rejected because it is not in the story. Now alone: role (senior test analyst), context (parking app tariff), instruction (derive test conditions), input data (the tariff text), constraints (no invented rules, ask for missing information), output format (table with condition, input, expected, rule); conditions: 10 minutes is free and 11 minutes costs 2 EUR; 60 minutes costs 2 EUR and 61 minutes costs 4 EUR; 10 started hours cost 20 EUR and 11 hours still cost 20 EUR (the cap); check by hand every price and every boundary value, because the model's arithmetic can be wrong.
- GenAI-2.2.2: Try it: 101 is surplus (2-value set is 0, 1, 99, 100); constraint: "Use 2-value boundary value analysis and list each value with its partition". Now alone: lengths 7, 8, 64, 65; check that every case has an expected result tied to the rule and that a string of exactly that length is generated and counted.
- GenAI-2.2.3: Try it: 11 - 9 = 2 scripts missed; run the updated scripts and compare the changed list against the text search. Now alone: classify each failure from logs and screenshots, confirm that the behaviour is unchanged before healing, heal only the confirmed ones, review each diff, rerun, and treat the unconfirmed failures as possible defects.
- GenAI-2.2.4: Try it: 120 / 150 = 80% passed, 18 / 150 = 12% failed, 12 / 150 = 8% blocked; the summary hides the blocked tests. Now alone: the counts rise by 2, 3 and 4, so a fall is not supported by the data; ask for the trend with the arithmetic shown and compare it with earlier sprints, because four days are not a statistically relevant sample.
- GenAI-2.2.5: Try it: few-shot, with examples of the keyword usage, plus prompt chaining to check batches of scripts. Now alone: (1) few-shot; (2) prompt chaining; (3) meta prompting.
- GenAI-3.1.2: Try it: T1 hallucination (invents free express shipping), checked by cross-verification; T2 reasoning error (49.99 is below the threshold), checked by logical validation; T3 correct. Now alone: bias in language and persona and in test types; detect by reviewing the testware against the test strategy and coverage; mitigate by giving complete context, chaining a second prompt for the missing types and comparing with another model.

## 10. Sources
1. ISTQB, CT-GenAI certification page — https://istqb.org/certifications/gen-ai/ — retrieved 2026-10-16 — supports [KB#695] [KB#697] [KB#699] [KB#700] [KB#701] [KB#702] [KB#703] [KB#705] [KB#712].
2. ISTQB, CT-GenAI Syllabus v1.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=6295 — retrieved 2026-10-16 — supports [KB#696] to [KB#711], [KB#713] to [KB#719], [KB#967], the learning-objective entries [KB#1532] to and the detail entries [KB#1955] to [KB#1986].
3. ISTQB, CT-GenAI Release Notes v1.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=9550 — retrieved 2026-10-16 — supports [KB#698].
4. ISTQB, Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1914] [KB#1915] [KB#1916] [KB#1917] [KB#1918], the chapter question counts of sections 3 and 4.
5. ISTQB, Exam Structures and Rules v1.2 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-15 — supports [KB#535].
6. ISTQB, CT-GenAI Sample Exam A questions v1.1 (link only) — https://istqb.org/?sdm_process_download=1&download_id=6309 — retrieved 2026-10-16 — listed on the official page [KB#712].
7. ISTQB, CT-GenAI Sample Exam A answers v1.1 (link only) — https://istqb.org/?sdm_process_download=1&download_id=6301 — retrieved 2026-10-16 — listed on the official page [KB#712].

## Recall sheet
Closed-book prompts, about ten per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Introduction to Generative AI for Software Testing** [KB#706]

- a) Name the four AI types. [obj: GenAI-1.1.1] [KB#1532]
- b) What does an embedding represent? [obj: GenAI-1.1.2] [KB#1533]
- c) Why is plausible output not necessarily correct? [obj: GenAI-1.1.2] [KB#1533]
- d) What does a larger context window cost? [obj: GenAI-1.1.2] [KB#1533]
- e) Which LLM kind is tuned on prompt and response pairs? [obj: GenAI-1.1.3] [KB#1534]
- f) What is a vision-language model? [obj: GenAI-1.1.4] [KB#1535]
- g) Name four capabilities of an LLM for test tasks. [obj: GenAI-1.2.1] [KB#1536]
- h) Which interaction model integrates the LLM by API? [obj: GenAI-1.2.2] [KB#1537]

**Chapter 2: Prompt Engineering for Effective Software Testing**

- a) Name the six prompt components. [obj: GenAI-2.1.1] [KB#1538]
- b) Which technique splits a task into checked steps? [obj: GenAI-2.1.2] [KB#1539]
- c) Which prompt stays constant for the session? [obj: GenAI-2.1.3] [KB#1540]
- d) Name three test analysis tasks GenAI supports. [obj: GenAI-2.2.1] [KB#1541]
- e) Name three test design and implementation tasks. [obj: GenAI-2.2.2]
- f) What is self-healing and what is its risk? [obj: GenAI-2.2.3] [KB#1543]
- g) Why recompute a pass rate that the model reports? [obj: GenAI-2.2.4]
- h) Which technique suits a fixed output format? [obj: GenAI-2.2.5]
- i) Name the seven evaluation metrics. [obj: GenAI-2.3.1] [KB#1546]
- j) What is A/B testing of prompts? [obj: GenAI-2.3.2] [KB#1547]

**Chapter 3: Managing Risks of Generative AI in Software Testing** [KB#708]

- a) Define hallucination, reasoning error and bias. [obj: GenAI-3.1.1] [KB#1548]
- b) How do you detect a reasoning error? [obj: GenAI-3.1.2] [KB#1549]
- c) Name three mitigations for hallucinations. [obj: GenAI-3.1.3] [KB#1550]
- d) How do you reduce non-determinism? [obj: GenAI-3.1.4] [KB#1551]
- e) Name the three privacy concerns. [obj: GenAI-3.2.1] [KB#1552]
- f) Name the four attack vectors. [obj: GenAI-3.2.2] [KB#1553]
- g) Name four privacy mitigations. [obj: GenAI-3.2.3] [KB#1554]
- h) What drives energy use of a task? [obj: GenAI-3.3.1] [KB#1555]
- i) Name two standards, one regulation and one framework. [obj: GenAI-3.4.1] [KB#1556]

**Chapter 4: LLM-Powered Test Infrastructure for Software Testing** [KB#709]

- a) Name the parts of the architecture. [obj: GenAI-4.1.1] [KB#1557]
- b) What are the two steps of RAG? [obj: GenAI-4.1.2] [KB#1558]
- c) What is a tool for an agent? [obj: GenAI-4.1.3] [KB#1559]
- d) Name two challenges of fine-tuning. [obj: GenAI-4.2.1] [KB#1560]
- e) Name the three LLMOps approaches. [obj: GenAI-4.2.2] [KB#1561]

**Chapter 5: Deploying and Integrating Generative AI in Test Organizations** [KB#710]

- a) Name the three shadow AI risks. [obj: GenAI-5.1.1] [KB#1562]
- b) Name three aspects of a GenAI strategy. [obj: GenAI-5.1.2] [KB#1563]
- c) Name the four model selection criteria. [obj: GenAI-5.1.3] [KB#1564]
- d) Name the three adoption phases. [obj: GenAI-5.1.4] [KB#1565]
- e) Name three skills a tester needs. [obj: GenAI-5.2.1] [KB#1566]
- f) What is a prompt pattern? [obj: GenAI-5.2.2]
- g) What does a tester become? [obj: GenAI-5.2.3]

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#706]

a) symbolic AI; classical machine learning; deep learning; generative AI; b) a numerical vector for a token, with similar meanings close together; c) the model predicts statistically likely next tokens, not verified facts; d) more computation and processing time; e) the instruction-tuned LLM; f) a subset of multimodal LLMs that joins visual and textual information; g) requirements analysis; test case creation; test oracle generation; test data generation; test automation support; test result analysis; testware creation; h) the LLM-powered testing application

**Chapter 2**

a) role; context; instruction; input data; constraints; output format; b) prompt chaining; c) the system prompt; d) find defects in the test basis; generate test conditions; prioritize by risk; coverage analysis; suggest techniques; e) test case generation; test data synthesis; script generation; execution scheduling; f) the script adapts to small UI or API changes; it can hide a real change and pass wrongly; g) the model can make arithmetic errors; h) few-shot prompting; i) accuracy; precision; recall; relevance and contextual fit; diversity; execution success rate; time efficiency; j) two prompt versions scored on the same metrics

**Chapter 3** [KB#708]

a) wrong or irrelevant output; faulty logic; a skew from training data; b) logical validation and output testing; c) complete context; prompt chaining; clear formats; an appropriate model; comparing models; d) lower the temperature and set a random seed; e) unintentional exposure; lack of control over data use; compliance risks; f) context manipulation; request manipulation; data poisoning; malicious code generation; g) data minimization; anonymization or pseudonymization; secure storage and transmission; training; h) task complexity and the compute it needs; i) ISO/IEC 42001; ISO/IEC 23053; EU AI Act; NIST AI RMF [KB#717]

**Chapter 4** [KB#709]

a) front end; back end; LLM; vector databases; b) retrieval and generation; c) a predefined function the agent can call; d) data quality; overfitting; opacity; compute; e) a chatbot; a test tool with GenAI; in-house development

**Chapter 5** [KB#710]

a) security and privacy weaknesses; compliance issues; vague intellectual property; b) measurable objectives; model selection; data quality; training; metrics; guidelines; c) model performance; fine-tuning potential; recurring cost; community and support; d) discovery; initiation and usage definition; utilization and iteration; e) prompt engineering; context windows; test review methods; f) a reusable template for crafting effective prompts; g) an AI-assisted test specialist
