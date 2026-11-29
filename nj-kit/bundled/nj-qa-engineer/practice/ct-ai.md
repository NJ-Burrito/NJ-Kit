# CT-AI practice bank

A 40-item mock exam for CT-AI v2.0, built on the official exam table: 40 questions [KB#775], with the chapter counts 6, 3, 7, 7, 6, 9 and 2 and the K1, K2 and K3 split of each chapter quoted in KB entries 1883 to 1889 (the K totals are their sum [calc]). Each item tests one objective. The objectives that the official table groups cannot all be reached by 40 questions, so AI-1.1.5, AI-1.1.7 and AI-3.2.1 are covered by tagged prompts of the Recall sheet on the page. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exam v2.2 (link only) remains the readiness test. A score on this bank is not a score on the exam. The key and the reasons are in practice/ct-ai.key.md.


### Q-ct-ai-01
type: mcq
objective: AI-1.1.1 · chapter: 1 · level: K2
stem: A team compares a rule-based tax calculator with an image classifier trained on photos. Which characteristic distinguishes the classifier from the calculator?

- a) Its outputs depend on fixed rules that experts wrote by hand
- b) Its outputs are the same for every run in every environment
- c) Its outputs depend on patterns learned from training data
- d) Its behaviour is fully defined once the source code is compiled
basis: concept: §AI-1.1.1

### Q-ct-ai-02
type: mcq
objective: AI-1.1.2 · chapter: 1 · level: K2
stem: A vendor claims that its chatbot "can solve any intellectual task a human can, without being retrained for each new task". How should a tester classify this claim?

- a) It describes general AI, which no deployed system offers today
- b) It describes narrow AI, which is the only kind that is deployed today
- c) It describes super AI, which improves itself without human control
- d) It describes a rule-based system, which is a kind of expert system
basis: concept: §AI-1.1.2

### Q-ct-ai-03
type: matching
objective: AI-1.1.3 · chapter: 1 · level: K2
stem: Match the AI technologies (1-4) with the tasks they suit best (A-D).

1. Convolutional neural network
2. Recurrent neural network
3. Reinforcement learning
4. Rule-based reasoning system

A. Learning an optimal behaviour by trial and error in an environment
B. Recognising objects in images
C. Structured decision support from explicit expert rules
D. Processing sequential data such as text or a time series

- a) 1-B, 2-D, 3-C, 4-A
- b) 1-B, 2-D, 3-A, 4-C
- c) 1-D, 2-B, 3-A, 4-C
- d) 1-B, 2-A, 3-D, 4-C
basis: concept: §AI-1.1.3

### Q-ct-ai-04
type: mcq
objective: AI-1.1.4 · chapter: 1 · level: K2
stem: A marketing team wants a tool that writes new product descriptions in the style of its existing texts. Which kind of AI fits?

- a) Image classification
- b) Generative AI
- c) ML regression
- d) Reinforcement learning
basis: concept: §AI-1.1.4

### Q-ct-ai-05
type: mcq
objective: AI-1.1.6 · chapter: 1 · level: K2
stem: A company must decide how to develop and host a model that works with highly sensitive personal data. Which choice is the best fit?

- a) Public cloud service from a provider
- b) Private cloud or on-premises hosting
- c) Pretrained third-party model through a public API
- d) Open-source model on developer laptops
basis: concept: §AI-1.1.6

### Q-ct-ai-06
type: not-stem
objective: AI-1.1.8 · chapter: 1 · level: K2
stem: Which of the following statements about AI regulations and standards is NOT correct?

- a) High-risk systems face requirements that include rigorous testing, data governance and human oversight
- b) The EU AI Act applies the same strict requirements to every AI-based system, whatever its risk
- c) Technical standards help to translate high-level aspirations into practical implementation
- d) Sector-specific regulations are emerging, for example in healthcare and finance
basis: concept: §AI-1.1.8

### Q-ct-ai-07
type: mcq
objective: AI-2.1.1 · chapter: 2 · level: K2
stem: A thermostat with a learned model is tested. When the sensor sends nonsense values, the system switches to a safe default mode instead of failing. Which ISO/IEC 25059 characteristic does this behaviour demonstrate?

- a) AI robustness
- b) Transparency
- c) User controllability
- d) Functional adaptability
basis: concept: §AI-2.1.1

### Q-ct-ai-08
type: roman
objective: AI-2.1.2 · chapter: 2 · level: K2
stem: Which statements about AI in safety-related systems are true?

i. Vague specifications are a major safety challenge.
ii. Non-determinism and self-learning make the behaviour harder to predict.
iii. Limited explainability makes it harder to justify a decision.
iv. Evolving standards are not a challenge, because AI is fully covered today.
v. Code inspection alone is enough to show that a learned model is safe.

- a) i, iii and iv only
- b) ii, iii and v only
- c) i, ii and iii only
- d) i, ii and v only
basis: concept: §AI-2.1.2

### Q-ct-ai-09
type: mcq
objective: AI-2.2.1 · chapter: 2 · level: K2
stem: Which statement is the BEST example of an acceptance criterion for the user controllability of a drone?

- a) A supervisor can take control of the drone within half a second of the override
- b) The drone reaches 95 percent accuracy in recognising obstacles in daylight
- c) The drone writes its model version to a status endpoint after every start-up
- d) The drone returns to its base within ten seconds when the sensor sends invalid values
basis: concept: §AI-2.2.1

### Q-ct-ai-10
type: mcq
objective: AI-3.1.1 · chapter: 3 · level: K2
stem: A model predicts the selling price of a house from its features. Which statement is correct?

- a) Supervised learning, classification
- b) Unsupervised learning, clustering
- c) Supervised learning, regression
- d) Reinforcement learning, policy learning
basis: concept: §AI-3.1.1

### Q-ct-ai-11
type: mcq
objective: AI-3.1.2 · chapter: 3 · level: K2
stem: After evaluation, the accuracy of a model is below the acceptance criterion. What does the ML workflow allow the team to do?

- a) Continue to deployment and fix the accuracy later in monitoring
- b) Tune the hyperparameters on the test dataset until the criterion is met
- c) Close the workflow, since evaluation is the last activity
- d) Return to data preparation or model generation and repeat the following steps
basis: concept: §AI-3.1.2

### Q-ct-ai-12
type: mcq
objective: AI-3.1.4 · chapter: 3 · level: K2
stem: A support team wants an LLM to answer questions from its own manuals without changing the model. Which approach fits?

- a) Retrieval-augmented generation
- b) Fine-tuning
- c) Pretraining a new model
- d) Quantization
basis: concept: §AI-3.1.4

### Q-ct-ai-13
type: multi(select 2)
objective: AI-3.2.3 · chapter: 3 · level: K2
stem: Which TWO statements about the datasets used to develop an ML model are correct?


- a) The validation dataset is used to evaluate and tune the model.
- b) The test dataset is used to adjust the hyperparameters.
- c) The training dataset is used to test the tuned model.
- d) The test (holdout) dataset is used to test the tuned model.
- e) All three datasets should be identical so that results can be compared.
basis: concept: §AI-3.2.3

### Q-ct-ai-14
type: mcq
objective: AI-3.4.1 · chapter: 3 · level: K2
stem: Which operation does a single neuron in a hidden layer of a deep neural network perform?

- a) Applies the loss function to its inputs and updates the weights of the earlier layer
- b) Compares its inputs with a rule written by an expert and returns true or false
- c) Selects the largest of its inputs and passes it unchanged to the next layer
- d) Computes a weighted sum of its inputs plus a bias, then applies an activation function
basis: concept: §AI-3.4.1

### Q-ct-ai-15
type: matching
objective: AI-3.4.3 · chapter: 3 · level: K2
stem: Match the neural network coverage measures (1-3) with their descriptions (A-C).

1. Neuron coverage
2. K-multisection neuron coverage
3. Neuron boundary coverage

A. The proportion of sections of each neuron's output range that were activated
B. The proportion of neurons whose output exceeds a threshold
C. Whether outputs go beyond the minimum or maximum seen in training

- a) 1-A, 2-B, 3-C
- b) 1-B, 2-C, 3-A
- c) 1-C, 2-A, 3-B
- d) 1-B, 2-A, 3-C
basis: concept: §AI-3.4.3

### Q-ct-ai-16
type: mcq
objective: AI-3.3.1 · chapter: 3 · level: K3
stem: A classifier is tested on 1000 cases. The confusion matrix shows TP = 60, FP = 20, FN = 40 and TN = 880. What is the precision of the classifier?

- a) 0.94
- b) 0.6
- c) 0.25
- d) 0.75
basis: concept: §AI-3.3.1

### Q-ct-ai-17
type: mcq
objective: AI-4.1.1 · chapter: 4 · level: K2
stem: A recommender system retrains every night on the day's user behaviour. Compared with a system that is locked after release, what is the main consequence for testing?

- a) The system is easier to test, because new data arrives every night
- b) Tests are needed only after the first retraining has taken place
- c) Results may not hold after the next retraining, so tests must be repeated or the system monitored
- d) Test cases must be rewritten after every retraining, because the interface changes
basis: concept: §AI-4.1.1

### Q-ct-ai-18
type: mcq
objective: AI-4.1.2 · chapter: 4 · level: K2
stem: A tester runs a classification test 100 times and 93 results are correct. Why is a statistical approach needed to judge this result?

- a) The system has no requirements, so a percentage is the only possible criterion
- b) Each run is a sample of a non-deterministic system, so the result needs a margin of error
- c) Equivalence partitioning cannot be applied to AI-based systems, so sampling replaces test design
- d) A single failed test shows that the model must be replaced, so counts are needed
basis: concept: §AI-4.1.2

### Q-ct-ai-19
type: not-stem
objective: AI-4.1.3 · chapter: 4 · level: K2
stem: Which of the following is NOT a typical cause of the test oracle problem for AI-based systems?

- a) A fully specified algorithm with exact expected outputs for every input
- b) Probabilistic outputs that differ from one run of the same input to the next
- c) Incomplete specifications that leave the intended behaviour open to interpretation
- d) Subjective results that different domain experts rate in different ways
basis: concept: §AI-4.1.3

### Q-ct-ai-20
type: mcq
objective: AI-4.2.1 · chapter: 4 · level: K2
stem: A tester designs inputs for a chat assistant. Which factors must be varied besides the prompt text to cover the input space?

- a) The learning rate and the batch size
- b) The sampling temperature and the context window
- c) The number of layers and the activation function
- d) The split ratio of the datasets and the label noise
basis: concept: §AI-4.2.1

### Q-ct-ai-21
type: mcq
objective: AI-4.2.2 · chapter: 4 · level: K3
stem: A team red teams an LLM-based loan assistant before release. Its plan lists four steps in this order: (1) assemble a diverse team, (2) prompt the system with adversarial inputs, (3) analyze the failures that were found, (4) create datasets from the failures. A reviewer says that one red teaming step is missing. Which step is missing, and where does it belong?

- a) Provide safe access to the system, between steps 1 and 2
- b) Provide safe access to the system, after step 4
- c) Retrain the model on the failures, between steps 3 and 4
- d) Open the assistant to live customers, between steps 1 and 2
basis: concept: §AI-4.2.2

### Q-ct-ai-22
type: mcq
objective: AI-4.3.1 · chapter: 4 · level: K2
stem: Which pair matches the test levels that chapters 5 and 6 of the CT-AI v2.0 syllabus develop for machine learning systems?

- a) Data pipeline testing and ML framework testing
- b) Component testing and ML framework testing
- c) Data pipeline testing and system integration testing
- d) Input data testing and ML model testing
basis: concept: §AI-4.3.1

### Q-ct-ai-23
type: mcq
objective: AI-4.3.2 · chapter: 4 · level: K2
stem: In risk-based testing of an ML system, a team finds a risk of an imbalanced training dataset. Where does this risk belong and which test mitigates it?

- a) Model risks, mitigated by adversarial testing
- b) Input data risks, mitigated by label correctness testing
- c) Operational risks, mitigated by drift testing
- d) Input data risks, mitigated by data representativeness testing
basis: concept: §AI-4.3.2

### Q-ct-ai-24
type: mcq
objective: AI-5.1.1 · chapter: 5 · level: K2
stem: A dataset contains negative ages, text in a numeric column and values outside a permitted range. Which test approach mitigates this input data risk?

- a) Label correctness testing
- b) Disparate impact analysis
- c) Dataset constraint testing
- d) Metamorphic testing
basis: concept: §AI-5.1.1

### Q-ct-ai-25
type: roman
objective: AI-5.1.2 · chapter: 5 · level: K2
stem: Which statements about testing for bias are true?

i. Disparate impact analysis changes a sensitive attribute and checks whether the result changes significantly.
ii. Disparate impact analysis analyzes the results of multiple tests for a statistically significant result.
iii. Bias can come from data defects as well as from the algorithm or framework.
iv. Bias testing is unnecessary if the training data was reviewed once.
v. A single counterfactual test proves that the model is unbiased.

- a) i, iii and iv only
- b) i, ii and iii only
- c) ii, iii and v only
- d) i, ii and v only
basis: concept: §AI-5.1.2

### Q-ct-ai-26
type: mcq
objective: AI-5.1.3 · chapter: 5 · level: K2
stem: Which approach is an example of data pipeline testing?

- a) Injecting a fault into an upstream job to see how the later stages react
- b) Asking domain experts to relabel a sample of the images in the dataset
- c) Computing the F1 score of the trained model on the test dataset
- d) Comparing the output of two models trained on different data
basis: concept: §AI-5.1.3

### Q-ct-ai-27
type: mcq
objective: AI-5.1.4 · chapter: 5 · level: K2
stem: A face-recognition model performs worse in production than in testing. Investigation shows that the test images came mostly from one age group. Which test would have found this problem earlier?

- a) Data representativeness testing of the test dataset
- b) Rollback testing of the deployment before the release to production
- c) Dataset constraint testing of the age values in the test dataset
- d) Adversarial testing of the model with perturbed face images
basis: concept: §AI-5.1.4

### Q-ct-ai-28
type: mcq
objective: AI-5.1.5 · chapter: 5 · level: K3
stem: An order dataset has these rows (id, quantity, total): (101, 2, 20.0), (102, -1, -5.0), (103, 3, 12.0), (103, 1, 8.0), (105, 1, missing). Three constraint tests run: (1) quantity must be at least 1, (2) order ids must be unique, (3) no attribute may be missing. Which ids do the tests report, in the order of the tests?

- a) (1) 102, (2) 105, (3) 103
- b) (1) 101, (2) 102, (3) 105
- c) (1) 102, (2) 103, (3) 105
- d) (1) 103, (2) 102, (3) 105
basis: concept: §AI-5.1.5

### Q-ct-ai-29
type: mcq
objective: AI-5.1.6 · chapter: 5 · level: K2
stem: Two annotators label the same images and often disagree. What does low inter-annotator agreement indicate?

- a) A model that will overfit to the training images
- b) Unclear labelling guidelines, ambiguous images or poor annotation quality
- c) A test dataset that is too small for the chosen metric
- d) A classifier with low precision on the test dataset
basis: KB#2079

### Q-ct-ai-30
type: mcq
objective: AI-6.1.1 · chapter: 6 · level: K2
stem: A model gives very different answers when the input is perturbed by tiny, deliberate changes. Which test approach addresses this model risk?

- a) Drift testing
- b) Back-to-back testing
- c) Label correctness testing
- d) Adversarial testing
basis: concept: §AI-6.1.1

### Q-ct-ai-31
type: mcq
objective: AI-6.1.2 · chapter: 6 · level: K2
stem: A team reviews the Model Card of an ML model. What is the purpose of the review?

- a) To find gaps in the information on function, accuracy and interface
- b) To measure the accuracy of the model on the test dataset
- c) To tune the hyperparameters using the reported figures
- d) To find defects in the training code by static analysis
basis: concept: §AI-6.1.2

### Q-ct-ai-32
type: multi(select 2)
objective: AI-6.1.3 · chapter: 6 · level: K2
stem: Which TWO statements about ML functional performance testing of a probabilistic system are correct?


- a) The acceptance criterion is stated with a metric, a margin of error and a confidence level.
- b) A single passed test case is sufficient evidence of the required accuracy.
- c) The test dataset must be independent of the training and validation datasets.
- d) The test dataset should be a random sample of the training data.
- e) The result is best reported as a simple passed or failed ratio without a confidence level.
basis: concept: §AI-6.1.3

### Q-ct-ai-33
type: mcq
objective: AI-6.1.4 · chapter: 6 · level: K2
stem: Which description fits adversarial testing of an ML system?

- a) Comparing two model variants on live traffic and applying a statistical test to their metrics
- b) Running the new model beside the old one on live requests without affecting the responses
- c) Comparing the outputs of a second implementation of the model on generated inputs
- d) Crafting slightly perturbed inputs that make the model fail, in a black-box or white-box form
basis: concept: §AI-6.1.4

### Q-ct-ai-34
type: mcq
objective: AI-6.1.5 · chapter: 6 · level: K3
stem: A model predicts delivery time in minutes. The source test (distance 10 km, same weather, same hour) returned 25 minutes. The team adds the monotonicity relation "a longer distance must not give a shorter prediction". Which follow-up test and expectation are valid?

- a) Distance 8 km, everything else unchanged; the prediction must be exactly 20 minutes
- b) Distance 12 km, all else unchanged; the prediction must be at least 25 minutes
- c) Distance 12 km and heavier traffic; the prediction must be at most 25 minutes
- d) Distance 12 km, everything else unchanged; the prediction must be exactly 30 minutes
basis: concept: §AI-6.1.5

### Q-ct-ai-35
type: mcq
objective: AI-6.1.7 · chapter: 6 · level: K2
stem: After a new regulation, customers behave differently, so the same input data now leads to different correct outputs, while the input distributions look unchanged. Which phenomenon is this?

- a) Data drift
- b) Overfitting
- c) Label noise
- d) Concept drift
basis: concept: §AI-6.1.7

### Q-ct-ai-36
type: mcq
objective: AI-6.1.8 · chapter: 6 · level: K2
stem: A model reaches high accuracy on the validation dataset but significantly lower accuracy on the test dataset. What is suspected?

- a) Overfitting to the validation set
- b) Underfitting to the training data
- c) Concept drift in operation
- d) Data drift in the inputs
basis: concept: §AI-6.1.8

### Q-ct-ai-37
type: not-stem
objective: AI-6.1.9 · chapter: 6 · level: K2
stem: Which of the following statements about A/B testing of ML systems is NOT correct?

- a) It checks that an updated variant performs as well as or better than the previous variant
- b) It needs a pseudo-oracle that shares no software components with the system under test
- c) Its acceptance criteria can be ML functional performance metrics
- d) It uses statistical techniques such as the t-test or the Mann-Whitney U test
basis: concept: §AI-6.1.9

### Q-ct-ai-38
type: mcq
objective: AI-6.1.10 · chapter: 6 · level: K2
stem: A team builds a second implementation of a model with a different framework and compares its outputs with the original on generated inputs. Which technique is this, and what does it need?

- a) A/B testing; it needs two variants running on live traffic and a statistical test
- b) Back-to-back testing; it needs generated test inputs but no expected results
- c) Metamorphic testing; it needs a source test and a relation between source and follow-up results
- d) Shadow testing; it needs the new model to run beside the old one on live requests
basis: concept: §AI-6.1.10

### Q-ct-ai-39
type: mcq
objective: AI-7.1.1 · chapter: 7 · level: K2
stem: A team is unsure whether it installed the ML framework correctly. Which test is a typical mitigation for a defective framework installation or build?

- a) Adversarial testing
- b) Smoke testing
- c) Disparate impact analysis
- d) Drift testing
basis: concept: §AI-7.1.1

### Q-ct-ai-40
type: mcq
objective: AI-7.1.2 · chapter: 7 · level: K2
stem: A new model version is sent to only a small share of users first, to limit the impact of defects. Which form of ML deployment testing is this?

- a) Canary testing
- b) Shadow testing
- c) A/B testing
- d) Smoke testing
basis: concept: §AI-7.1.2

