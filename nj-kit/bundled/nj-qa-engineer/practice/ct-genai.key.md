# CT-GenAI practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.

Q-ct-genai-01: a -- a rule-based system that mimics decision-making is symbolic AI
why-not: b = that approach learns from data after data preparation, feature selection and training
why-not: c = that approach learns features itself instead of using written rules
why-not: d = that approach mimics patterns of its training data; it does not apply written rules

Q-ct-genai-02: a -- embeddings are numerical representations of tokens
why-not: b = a token ID is the whole number that identifies the token in the vocabulary
why-not: c = positional encoding adds the place of the token in the input
why-not: d = an attention score weights the relation between two tokens

Q-ct-genai-03: b -- the context window bounds the amount of text considered
why-not: a = overfitting is a training effect and does not limit the text that is read
why-not: c = temperature controls the randomness, not how much text fits
why-not: d = hallucination is a possible result, and the window explains the cause

Q-ct-genai-04: d -- tuning on prompt and response pairs describes an instruction-tuned LLM
why-not: a = this is true of a foundation LLM
why-not: b = this is true of a foundation LLM
why-not: c = this is true of a foundation LLM

Q-ct-genai-05: b -- multimodal models process several data types together
why-not: a = reasoning is about working out answers, not about accepting images
why-not: c = tuning on prompts and responses makes a model follow instructions, not read images
why-not: d = size does not give a model image input

Q-ct-genai-06: a,d -- oracle generation and requirements analysis are both listed capabilities
why-not: b = generated testware still needs review
why-not: c = LLM output is non-deterministic, so identical output is not guaranteed
why-not: e = an LLM can flag problems; people decide and fix

Q-ct-genai-07: b -- API integration for well-defined automated tasks is an LLM-powered application
why-not: a = a chatbot is conversational; here nobody types prompts
why-not: c = an agent pursues a goal with tools; here one defined task is automated
why-not: d = shadow AI is about unapproved use, not an interaction model

Q-ct-genai-08: c -- the six components are role, context, instruction, input data, constraints and output format
why-not: a = the rule 'do not invent requirements' is already a constraint
why-not: b = the stem names a role
why-not: d = the user story is the input data

Q-ct-genai-09: d -- chaining checks each step, few-shot gives more than one example, meta prompting asks the model for the prompt
why-not: a = iv is false: one-shot gives one example
why-not: b = v is false: zero-shot gives no example
why-not: c = iv and v are both false

Q-ct-genai-10: c -- a system prompt is set once and sets the rules for the session
why-not: a = a user prompt is the changing input of each turn
why-not: b = a few-shot prompt contains examples of the wanted output
why-not: d = a chained prompt builds on the result of an earlier prompt

Q-ct-genai-11: a -- analysis starts by finding gaps in the test basis, with human review at each step
why-not: b = test design comes after the analysis
why-not: c = implementation comes after analysis and design
why-not: d = reporting is a later task

Q-ct-genai-12: a -- the 2-value set for 10 to 20 is 9, 10, 20 and 21, so 25 is not part of it
why-not: b = the neighbours outside the range are the invalid boundary tests
why-not: c = 15 is an equivalence value, not a boundary value
why-not: d = those neighbours belong to the 3-value set

Q-ct-genai-13: c -- healed scripts must be reviewed because GenAI can make mistakes
why-not: a = a pass on the wrong button proves nothing
why-not: b = temperature does not decide which element is right
why-not: d = deleting the check hides the problem

Q-ct-genai-14: c -- 176 / 200 = 88% [calc]
why-not: a = a reported number is recomputed from the counts
why-not: b = blocked tests are part of the run and have not passed
why-not: d = failed tests have not passed either
calc: 176/200*100

Q-ct-genai-15: d -- 1 repeated layout = few-shot; 2 checked steps = chaining; 3 unknown prompt = meta prompting
why-not: a = a repeated fixed layout is few-shot, and checked steps are chaining
why-not: b = meta prompting is for crafting prompts, not for repeating a layout
why-not: c = a task you cannot phrase is meta prompting, not chaining

Q-ct-genai-16: b -- recall compares with the relevant scenarios that exist
why-not: a = precision is the correctness of the output for a specific objective, not coverage of the existing scenarios
why-not: c = that is not the execution success rate: it counts the artefacts that run as they are
why-not: d = that describes the execution success rate; time efficiency is the time saved compared with manual effort

Q-ct-genai-17: c -- 15 / 20 = 75% [calc]
why-not: a = that is the share of invalid cases
why-not: b = that divides the generated cases by the valid ones
why-not: d = that is the count of valid cases written as a percentage
calc: 15/20*100

Q-ct-genai-18: b -- comparing two versions on the same metrics is A/B testing
why-not: a = that changes one prompt over time instead of comparing two versions
why-not: c = that examines one output for errors
why-not: d = that uses the model to produce the prompt

Q-ct-genai-19: d -- hallucination = wrong or irrelevant output; reasoning error = faulty logic; bias = skew from training data
why-not: a = A and B are swapped
why-not: b = C belongs to bias, not to hallucination
why-not: c = A belongs to reasoning errors and C to bias

Q-ct-genai-20: a -- a misread condition is faulty logic, so it is a reasoning error
why-not: b = the coupon type exists; the condition is misread
why-not: c = bias is a skew from training data
why-not: d = nothing in the case reveals sensitive data

Q-ct-genai-21: b -- chaining with verification catches reasoning errors early
why-not: a = temperature reduces variation, not faulty logic
why-not: c = retrieval mitigates invented facts
why-not: d = sanitizing mitigates privacy risks

Q-ct-genai-22: d -- temperature and seed are the two named settings
why-not: a = neither controls the sampling
why-not: b = neither makes the sampling repeatable
why-not: c = a higher top-p increases randomness

Q-ct-genai-23: b -- coverage is a quality concern, not a privacy concern
why-not: a = this is a named privacy concern
why-not: c = this is a named privacy concern
why-not: d = this is a named privacy concern

Q-ct-genai-24: c -- context manipulation, request manipulation and malicious code generation are described correctly
why-not: a = iii is false: data poisoning is not exceeding the context window
why-not: b = iii and v are false
why-not: d = v is false: request manipulation is not code generation

Q-ct-genai-25: c -- misleading input such as images is request manipulation
why-not: a = that manipulates training or evaluation data, not the request
why-not: b = that overloads the context window with long prompts
why-not: d = that makes the model produce harmful code

Q-ct-genai-26: a -- the secure operating environment can be the organization's own infrastructure
why-not: b = a public service still receives the data
why-not: c = the data is sent to the external service
why-not: d = the data still leaves the organization

Q-ct-genai-27: a -- fewer interactions and right-sized models lower energy use
why-not: b = bigger models use more energy than the task needs
why-not: c = reasoning steps add compute for each prompt
why-not: d = images consume far more energy than text

Q-ct-genai-28: c -- the EU AI Act is the regulation in the list
why-not: a = a standard for AI management systems
why-not: b = a standard for AI systems that use machine learning
why-not: d = a framework from the US

Q-ct-genai-29: d -- the back end processes input and manages those functions
why-not: a = it is the user interface
why-not: b = it generates the response from the prepared prompt
why-not: c = it stores embeddings for retrieval

Q-ct-genai-30: b -- retrieval is followed by generation
why-not: a = RAG changes the context, not the model
why-not: c = chunking happens in preprocessing, before any query
why-not: d = the generation step uses the LLM

Q-ct-genai-31: d -- agents call tools, autonomy varies, and semi-autonomous agents suit critical tasks
why-not: a = iii and iv are false
why-not: b = iii and iv are false
why-not: c = iii and iv are false

Q-ct-genai-32: a -- fine-tuning needs training data; adding context at question time describes RAG
why-not: b = this is correct
why-not: c = this is correct
why-not: d = this is correct

Q-ct-genai-33: c -- buying a tool with GenAI features is the second approach
why-not: a = that is a conversational interface
why-not: b = the team did not build the tool
why-not: d = fine-tuning is a technique, not a deployment approach

Q-ct-genai-34: a -- the cost of an approved tool is a budget matter, not a shadow AI risk
why-not: b = this is a risk of shadow AI
why-not: c = this is a risk of shadow AI
why-not: d = this is a risk of shadow AI

Q-ct-genai-35: b -- measurable objectives and metrics are named strategy aspects
why-not: a = the strategy collects metrics and refines prompts
why-not: c = models are selected in line with the objectives
why-not: d = quality gates review generated testware

Q-ct-genai-36: d -- 2,000 x 3 / 1,000,000 + 1,500 x 15 / 1,000,000 = 0.0285 [calc]
why-not: a = the decimal point is misplaced by one position
why-not: b = the decimal point is misplaced by the other direction
why-not: c = the prices of input and output tokens are swapped
calc: 2000*3/1000000+1500*15/1000000

Q-ct-genai-37: c -- initiation and usage definition fixes the use cases and rules of use
why-not: a = discovery comes before the use cases and rules are fixed
why-not: b = utilization comes after the rules of use are defined
why-not: d = the strategy is a separate aspect, not a phase of adoption

Q-ct-genai-38: c,e -- prompt engineering and data sanitization are both named skills
why-not: a = testers use models; they do not need to train one from scratch
why-not: b = that is not a tester skill from the syllabus
why-not: d = that is not a tester skill from the syllabus

Q-ct-genai-39: d -- communities of practice share prompt pattern libraries
why-not: a = the syllabus favours skills in the whole team
why-not: b = practice with various LLMs and SLMs is recommended
why-not: c = the syllabus favours hands-on practice

Q-ct-genai-40: b -- the manager's role grows with AI strategy, AI risk management and AI governance
why-not: a = those are tasks of AI engineers
why-not: c = the manager sets the strategy and does not do all the work
why-not: d = planning and risk management remain with the manager