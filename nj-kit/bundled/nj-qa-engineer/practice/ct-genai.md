# CT-GenAI practice bank

One mock exam of 40 items made to the official exam table of CT-GenAI v1.1: 7 / 11 / 10 / 5 / 7 questions for chapters 1 to 5 (chapter counts are KB entries 1914 to 1918) and K1 8, K2 26, K3 6. Every objective has at least one item. Objectives are written as the book's id pattern reads them (GenAI-1.1.1 is GenAI-1.1.1). The items are original, not copied from any ISTQB paper. Keys and the reason for every wrong option are in practice/ct-genai.key.md; cover that file until you have answered.

## Mock 1

### Q-ct-genai-01
type: mcq
objective: GenAI-1.1.1 · chapter: 1 · level: K1
stem: A team describes a system that decides by applying hand-written if-then rules to symbols. Which type of AI is this?

- a) Symbolic AI, which represents knowledge as symbols and logical rules
- b) Classical machine learning, which fits a model to prepared training data
- c) Deep learning, which learns features with layered neural networks
- d) Generative AI, which creates new content from learned patterns
basis: concept: §GenAI-1.1.1

### Q-ct-genai-02
type: mcq
objective: GenAI-1.1.2 · chapter: 1 · level: K2
stem: In an LLM, which term names the numerical vector that encodes the meaning of a token, so that similar meanings lie close together?

- a) Embedding
- b) Token ID
- c) Positional encoding
- d) Attention score
basis: concept: §GenAI-1.1.2

### Q-ct-genai-03
type: mcq
objective: GenAI-1.1.2 · chapter: 1 · level: K2
stem: A tester pastes a very long test log into a chat and the model starts to ignore the first part of it. Which concept explains this best?

- a) Overfitting
- b) The context window
- c) The temperature
- d) Hallucination
basis: concept: §GenAI-1.1.2

### Q-ct-genai-04
type: not-stem
objective: GenAI-1.1.3 · chapter: 1 · level: K2
stem: Which of the following is NOT a characteristic of a foundation LLM?

- a) It is a general-purpose model trained on vast and diverse data sets of many kinds
- b) It usually needs further adaptation to meet the requirements of specific tasks
- c) It is the model from which the instruction-tuned LLMs are derived in training
- d) It is fine-tuned on prompt and expected-response pairs to follow instructions
basis: concept: §GenAI-1.1.3

### Q-ct-genai-05
type: mcq
objective: GenAI-1.1.4 · chapter: 1 · level: K2
stem: A tester wants to check whether a screenshot of a checkout page matches the text of a user story. Which kind of model offers the capability that this check requires?

- a) A reasoning LLM, which spends extra steps to work out an answer before it gives the answer
- b) A multimodal LLM, which accepts images as well as text in the same prompt of the tester
- c) An instruction-tuned LLM, which has been tuned on prompts and expected responses by developers
- d) A small language model, which has far fewer parameters and needs less compute than a large one
basis: concept: §GenAI-1.1.4

### Q-ct-genai-06
type: multi(select 2)
objective: GenAI-1.2.1 · chapter: 1 · level: K2
stem: Which TWO of the following are key LLM capabilities for test tasks?

- a) Generating test oracles, that is, expected results
- b) Replacing the review of any generated testware
- c) Guaranteeing identical output for identical input
- d) Analyzing requirements for ambiguities, inconsistencies or missing information
- e) Removing every defect from the test basis without human help
basis: concept: §GenAI-1.2.1

### Q-ct-genai-07
type: mcq
objective: GenAI-1.2.2 · chapter: 1 · level: K2
stem: A script of the team calls an LLM through an API for every new story to generate test data, without anyone typing a prompt. Which interaction model is this?

- a) An AI chatbot, in which a tester types prompts one after another into a conversation window
- b) An LLM-powered testing application, in which the LLM is called through an API for a defined task
- c) An LLM-powered agent, in which the LLM plans and calls tools by itself to reach an open goal
- d) A shadow AI tool, which staff use for their work without the approval of the organization
basis: concept: §GenAI-1.2.2

### Q-ct-genai-08
type: mcq
objective: GenAI-2.1.1 · chapter: 2 · level: K2
stem: A prompt contains a role, the context, the instruction, the user story as input data and the rule 'do not invent requirements'. Which component is still missing?

- a) Constraints, which limit what the model may or may not do when it writes the answer
- b) Role, which tells the model which perspective or profession it should take in its answer
- c) Output format, which tells the model whether the answer is a table, a list or free text
- d) Input data, which is the material that the model works on when it follows the instruction
basis: concept: §GenAI-2.1.1

### Q-ct-genai-09
type: roman
objective: GenAI-2.1.2 · chapter: 2 · level: K2
stem: Which statements about core prompting techniques are true?

i. Prompt chaining checks and refines the result of each step before the next prompt is written.
ii. Few-shot prompting gives the model more than one example of the expected output.
iii. Meta prompting asks the model to generate or refine a prompt.
iv. One-shot prompting gives the model no example at all.
v. Zero-shot prompting gives the model exactly one example.

- a) i, ii and iv only
- b) ii, iii and v only
- c) iii, iv and v only
- d) i, ii and iii only
basis: concept: §GenAI-2.1.2

### Q-ct-genai-10
type: mcq
objective: GenAI-2.1.3 · chapter: 2 · level: K2
stem: The developers of a test assistant set the instruction 'Always answer formally and avoid speculation' once, at the start of every session. What is this instruction?

- a) A user prompt
- b) A few-shot prompt
- c) A system prompt
- d) A chained prompt
basis: concept: §GenAI-2.1.3

### Q-ct-genai-11
type: mcq
objective: GenAI-2.2.1 · chapter: 2 · level: K3
stem: A user story says: 'Users can export a report as PDF or CSV. Large exports are sent by email.' A tester will use GenAI for test analysis. Which first prompt follows the approach of the syllabus?

- a) Ask the model to list gaps and ambiguities in the story as questions, then review them
- b) Ask the model to propose boundary values for the export size limit and the formats
- c) Ask the model to write automated scripts for the export in the framework of the team
- d) Ask the model to summarize the results of the last run of the export tests
basis: concept: §GenAI-2.2.1

### Q-ct-genai-12
type: mcq
objective: GenAI-2.2.2 · chapter: 2 · level: K3
stem: A field accepts whole numbers from 10 to 20. The model drafts these 2-value boundary tests: 9, 10, 20, 21, 25. What should the tester do?

- a) Remove 25 and name the technique in the prompt
- b) Remove 9 and 21 and name the technique in the prompt
- c) Add 15 and name the technique in the prompt
- d) Add 11 and 19 and name the technique in the prompt
basis: concept: §GenAI-2.2.2

### Q-ct-genai-13
type: mcq
objective: GenAI-2.2.3 · chapter: 2 · level: K3
stem: After a UI change a healed GUI script passes, but the button it now clicks is labelled 'Cancel' instead of 'Pay'. What is the right conclusion?

- a) Accept the pass and keep the healed script as the new baseline
- b) Rerun the healing at a lower temperature until the script clicks Pay
- c) Review the healed step and assert the label of the target element
- d) Delete the assertion that fails after healing and rerun the test
basis: concept: §GenAI-2.2.3

### Q-ct-genai-14
type: mcq
objective: GenAI-2.2.4 · chapter: 2 · level: K3
stem: A run has 200 tests: 176 passed, 14 failed and 10 blocked. The model's summary says that the pass rate is 92%. What do you report?

- a) 92%, the figure of the model accepted as it is
- b) 93%, passed tests divided by the 190 unblocked tests
- c) 88%, passed tests divided by all 200 tests
- d) 95%, executed tests divided by all 200 tests
basis: concept: §GenAI-2.2.4

### Q-ct-genai-15
type: matching
objective: GenAI-2.2.5 · chapter: 2 · level: K3
stem: Match the test tasks (1-3) with the most suitable prompting technique (A-C).

1. Produce forty test cases in one fixed Gherkin layout.
2. Split a complicated analysis into steps that a person checks one by one.
3. Draft a prompt for a task you do not know how to ask for.

A. Prompt chaining
B. Few-shot prompting
C. Meta prompting

- a) 1-A, 2-B, 3-C
- b) 1-C, 2-A, 3-B
- c) 1-B, 2-C, 3-A
- d) 1-B, 2-A, 3-C
basis: concept: §GenAI-2.2.5

### Q-ct-genai-16
type: mcq
objective: GenAI-2.3.1 · chapter: 2 · level: K2
stem: Which statement about evaluating GenAI results with the metrics of the syllabus is correct?

- a) Precision is the share of the existing relevant scenarios that the generated cases cover
- b) Recall is the share of the existing relevant scenarios that the generated cases cover
- c) Execution success rate is the share of the generated cases judged valid and relevant
- d) Time efficiency is the share of generated scripts that run as they are in the test environment
basis: KB#2083

### Q-ct-genai-17
type: mcq
objective: GenAI-2.3.1 · chapter: 2 · level: K2
stem: A model generated 20 test cases and reviewers marked 15 of them as valid and relevant. Using precision = valid generated cases / generated cases, which value does this give?

- a) 25%
- b) 133%
- c) 75%
- d) 15%
basis: concept: §GenAI-2.3.1

### Q-ct-genai-18
type: mcq
objective: GenAI-2.3.2 · chapter: 2 · level: K2
stem: A team writes two versions of a prompt and scores both on the same metrics over the same input. Which technique is this?

- a) Iterative modification of one base prompt, step by step
- b) A/B testing of prompts
- c) Output analysis of a single generated answer
- d) Meta prompting, where the model writes the prompt itself
basis: concept: §GenAI-2.3.2

### Q-ct-genai-19
type: matching
objective: GenAI-3.1.1 · chapter: 3 · level: K1
stem: Match the terms (1-3) with their definitions (A-C).

1. Hallucination
2. Reasoning error
3. Bias

A. The model misinterprets cause and effect or conditional logic.
B. The output appears factually incorrect or irrelevant to the task.
C. A skew in the output that originates in the training data.

- a) 1-A, 2-B, 3-C
- b) 1-C, 2-B, 3-A
- c) 1-B, 2-C, 3-A
- d) 1-B, 2-A, 3-C
basis: concept: §GenAI-3.1.1

### Q-ct-genai-20
type: mcq
objective: GenAI-3.1.2 · chapter: 3 · level: K3
stem: A model-generated test case expects 20% off for a VIP coupon on a cart of 50. The specification grants the discount only above a cart total of 100. How should the tester classify and detect this?

- a) A reasoning error, detected by checking the logic of the case against the specification
- b) A hallucination, detected by cross-verification of the facts against the specification
- c) A bias, detected by checking the balance of the test types in the generated set
- d) A privacy leak, detected by scanning the output for sensitive information
basis: concept: §GenAI-3.1.2

### Q-ct-genai-21
type: mcq
objective: GenAI-3.1.3 · chapter: 3 · level: K2
stem: Which mitigation addresses reasoning errors in a long and complicated test planning task?

- a) Lowering the temperature of the model
- b) Splitting the task by prompt chaining and verifying each step
- c) Retrieving the project documents with RAG
- d) Sanitizing the data in the prompt
basis: concept: §GenAI-3.1.3

### Q-ct-genai-22
type: mcq
objective: GenAI-3.1.4 · chapter: 3 · level: K1
stem: Which setting helps to reduce the variation between runs of the same prompt?

- a) Enlarge the context window and lengthen the maximum output
- b) Enable extended thinking and add a stop sequence
- c) Raise the top-p value and add a stop sequence
- d) Lower the temperature and set a random seed
basis: concept: §GenAI-3.1.4

### Q-ct-genai-23
type: not-stem
objective: GenAI-3.2.1 · chapter: 3 · level: K2
stem: Which of the following is NOT a data privacy concern of using GenAI in testing?

- a) Outputs may accidentally reveal sensitive information
- b) Lower test coverage because the prompts are too short
- c) Tools may store and process sensitive data without explicit control
- d) Using GenAI without complying with data protection rules such as the GDPR
basis: concept: §GenAI-3.2.1

### Q-ct-genai-24
type: roman
objective: GenAI-3.2.2 · chapter: 3 · level: K2
stem: Which statements about attack vectors against GenAI test processes are true?

i. Context manipulation overloads the context window with long prompts so that the model may reveal snippets of its training data.
ii. Request manipulation feeds misleading input, for example images, that provokes hallucinations.
iii. Data poisoning means exceeding the context window of the model.
iv. Malicious code generation manipulates the LLM into producing code such as a backdoor.
v. Request manipulation means generating code that opens a channel to a malicious address.

- a) i, ii and iii only
- b) i, iii and v only
- c) i, ii and iv only
- d) i, iv and v only
basis: concept: §GenAI-3.2.2

### Q-ct-genai-25
type: mcq
objective: GenAI-3.2.2 · chapter: 3 · level: K2
stem: A colleague adds a screenshot with misleading overlaid text to a prompt, so that the model produces a false test result. Which attack vector is this?

- a) Data poisoning, which corrupts the data that the model learns from or is evaluated on
- b) Context manipulation, which overloads the context window so that the model may reveal training data
- c) Request manipulation, which feeds misleading input such as images to provoke wrong output
- d) Malicious code generation, which makes the model produce code such as a backdoor
basis: concept: §GenAI-3.2.2

### Q-ct-genai-26
type: mcq
objective: GenAI-3.2.3 · chapter: 3 · level: K2
stem: A company must keep its test data confidential and cannot send it to an external service. Which option from the syllabus fits?

- a) Install the LLM in the own infrastructure of the organization
- b) Use a public chatbot through an anonymous account
- c) Fine-tune a cloud model of a vendor on the confidential data
- d) Contract an external provider that promises not to log prompts
basis: concept: §GenAI-3.2.3

### Q-ct-genai-27
type: mcq
objective: GenAI-3.3.1 · chapter: 3 · level: K2
stem: A team wants to cut the energy used by its GenAI tooling without losing quality. Which action does the syllabus support?

- a) Use a right-sized model for each task and avoid unnecessary calls
- b) Use the largest model for every task
- c) Use a reasoning model for every task
- d) Use images instead of text in the prompts
basis: concept: §GenAI-3.3.1

### Q-ct-genai-28
type: mcq
objective: GenAI-3.4.1 · chapter: 3 · level: K1
stem: Which of the following is an AI regulation, and not a standard or a framework, that is relevant to GenAI in testing?

- a) ISO/IEC 42001
- b) ISO/IEC 23053
- c) The EU AI Act
- d) The NIST AI Risk Management Framework
basis: concept: §GenAI-3.4.1

### Q-ct-genai-29
type: mcq
objective: GenAI-4.1.1 · chapter: 4 · level: K2
stem: In a typical LLM-powered test infrastructure, which component handles authentication, data retrieval and prompt preparation?

- a) The front end
- b) The LLM itself
- c) The vector database
- d) The back end
basis: concept: §GenAI-4.1.1

### Q-ct-genai-30
type: mcq
objective: GenAI-4.1.2 · chapter: 4 · level: K2
stem: In Retrieval-Augmented Generation, what happens right after the query of the user has been encoded?

- a) The LLM is fine-tuned on the retrieved chunks before it answers the query
- b) The most similar chunks are retrieved from the vector database and added to the prompt
- c) The documents are split into chunks and encoded for storage in the database
- d) The vector database generates the answer from the stored chunks and returns it
basis: concept: §GenAI-4.1.2

### Q-ct-genai-31
type: roman
objective: GenAI-4.1.3 · chapter: 4 · level: K2
stem: Which statements about LLM-powered agents are true?

i. They can act by invoking a predefined set of functions called tools.
ii. Their autonomy ranges from semi-autonomous, with human oversight, to autonomous.
iii. They cannot hallucinate because they use tools.
iv. A system of several agents must always run without any human oversight.
v. Semi-autonomous agents are a way to reduce the risk for critical tasks.

- a) i, iii and iv only
- b) ii, iii and iv only
- c) iii, iv and v only
- d) i, ii and v only
basis: concept: §GenAI-4.1.3

### Q-ct-genai-32
type: not-stem
objective: GenAI-4.2.1 · chapter: 4 · level: K2
stem: Which of the following statements about fine-tuning is NOT correct?

- a) It needs no training data, since the model learns the new domain from the prompt at question time
- b) It adapts a pre-trained model through further training on a targeted dataset of the domain
- c) It can overfit to the training data and then perform worse on new data
- d) It needs high-quality, task-specific training data collected in the organization
basis: concept: §GenAI-4.2.1

### Q-ct-genai-33
type: mcq
objective: GenAI-4.2.2 · chapter: 4 · level: K2
stem: A team buys a test tool that includes GenAI features instead of building its own. Which LLMOps approach is this?

- a) Using an AI chatbot for the test tasks
- b) In-house development of a GenAI-based test tool
- c) Using a test tool with generative AI capabilities from a vendor
- d) Fine-tuning a small language model for the test tasks
basis: concept: §GenAI-4.2.2

### Q-ct-genai-34
type: not-stem
objective: GenAI-5.1.1 · chapter: 5 · level: K1
stem: Which of the following is NOT a risk of shadow AI?

- a) Seat licences of the approved central tool can exceed the budget of the team
- b) Personal tools may lack robust security, which can lead to data breaches
- c) Unapproved tools can lead to non-compliance with regulations such as the GDPR
- d) Unclear licensing can expose users to intellectual property disputes
basis: concept: §GenAI-5.1.1

### Q-ct-genai-35
type: mcq
objective: GenAI-5.1.2 · chapter: 5 · level: K2
stem: Which item belongs in a GenAI strategy for testing?

- a) A fixed list of approved prompts that stays unchanged for a year
- b) Measurable objectives, such as shorter test cycles, with metrics to check them
- c) A single vendor model chosen once for all tasks
- d) Release of generated testware after one sample check
basis: concept: §GenAI-5.1.2

### Q-ct-genai-36
type: mcq
objective: GenAI-5.1.3 · chapter: 5 · level: K2
stem: A task uses 2,000 input tokens and 1,500 output tokens. Input tokens cost 3 units and output tokens 15 units per million. What does one run cost? The result serves the recurring cost criterion.

- a) 0.285 units
- b) 0.00285 units
- c) 0.0345 units
- d) 0.0285 units
basis: concept: §GenAI-5.1.3

### Q-ct-genai-37
type: mcq
objective: GenAI-5.1.4 · chapter: 5 · level: K1
stem: A test organization has chosen its first use cases and now defines who may use which tool for which task. Which phase of adopting GenAI is this?

- a) Discovery, in which the organization explores what GenAI can offer to its testing
- b) Utilization and iteration, in which the tools are applied and the way of use is improved
- c) Initiation and usage definition, in which the use cases and the rules of use are fixed
- d) Strategy definition, in which the objectives and metrics for GenAI in testing are set
basis: concept: §GenAI-5.1.4

### Q-ct-genai-38
type: multi(select 2)
objective: GenAI-5.2.1 · chapter: 5 · level: K2
stem: Which TWO are essential skills or knowledge areas for testers who work with generative AI?

- a) Training a foundation model from scratch
- b) Writing the operating system of the inference server
- c) Prompt engineering techniques and refining prompts
- d) Negotiating cloud contracts on behalf of vendors
- e) Sanitizing data before testware is shared with an LLM
basis: concept: §GenAI-5.2.1

### Q-ct-genai-39
type: mcq
objective: GenAI-5.2.2 · chapter: 5 · level: K1
stem: Which strategy helps to cultivate AI skills in a test team?

- a) A central team that writes all prompts for the others
- b) Access to a single approved model for everyone
- c) A yearly external course with fixed content for all testers
- d) Internal communities of practice that share prompt pattern libraries
basis: concept: §GenAI-5.2.2

### Q-ct-genai-40
type: mcq
objective: GenAI-5.2.3 · chapter: 5 · level: K1
stem: Which change in the responsibilities of the test manager comes with the adoption of GenAI?

- a) Adding the tuning of foundation models, the hosting of infrastructure and the training of agents
- b) Adding an AI-based test strategy, AI-based risk management and monitoring of AI-based processes
- c) Adding the writing of all prompts, the review of every output and the approval of each test case
- d) Replacing test planning by autonomous agents and keeping only the reporting
basis: concept: §GenAI-5.2.3
