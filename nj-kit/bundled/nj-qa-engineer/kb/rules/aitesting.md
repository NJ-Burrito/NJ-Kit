# Rule pack: aitesting (testing AI systems and testing with generative AI)

### R-AITESTING-001 · Report precision, recall and F1 beside accuracy
**Rule:** Report precision, recall and F1-score from the confusion matrix next to accuracy, and check class balance before trusting an accuracy figure.
**When:** Evaluating or reporting the functional performance of a classification model.
**Because:** #794
**Strength:** binding
**Decay:** evergreen
**Tags:** ml-testing, metrics, confusion-matrix, ct-ai

### R-AITESTING-002 · Keep a hold-out test set the model never sees
**Rule:** Keep separate training, validation and test datasets, each with its own job: train, tune, then test the tuned model on data it never saw.
**When:** Splitting data for training, tuning and testing an ML model.
**Because:** #1486
**Strength:** binding
**Decay:** evergreen
**Tags:** ml-testing, datasets, cross-validation, ct-ai

### R-AITESTING-003 · Use metamorphic testing where the oracle is weak
**Rule:** Derive follow-up tests from a passed source test with a metamorphic relation when the expected output is hard to know, and validate the relations themselves because wrong or incomplete relations give false confidence.
**When:** Testing a system whose correct output cannot be stated exactly.
**Because:** #798
**Strength:** advisory
**Decay:** evergreen
**Tags:** metamorphic-testing, test-oracle, ct-ai

### R-AITESTING-004 · Test for bias with disparate impact analysis
**Rule:** Identify sensitive attributes, generate counterfactual inputs, compare the model output and check for a statistically significant change.
**When:** Testing an AI system that makes decisions about people.
**Because:** #1863
**Strength:** binding
**Decay:** evergreen
**Tags:** bias, fairness, ml-testing, ct-ai

### R-AITESTING-005 · Monitor drift after release
**Rule:** Compare operational input distributions with training data and watch for data drift and concept drift in operation, because the model keeps being used after the project ends.
**When:** An ML model is in production.
**Because:** #799
**Strength:** binding
**Decay:** evergreen
**Tags:** drift, monitoring, ml-operations, ct-ai

### R-AITESTING-006 · Keep the pseudo-oracle independent
**Rule:** Build a pseudo-oracle for back-to-back testing from an independent implementation, and compare variants on the same inputs with statistical tests in A/B testing.
**When:** Comparing a new model or system version with a reference.
**Because:** #800
**Strength:** advisory
**Decay:** evergreen
**Tags:** back-to-back, ab-testing, test-oracle, ct-ai

### R-AITESTING-007 · Never paste production data into a public chatbot
**Rule:** Minimise, anonymise or pseudonymise data before it goes to a generative AI tool and use only approved tools.
**When:** Using an LLM to generate or review tests from real data or documents.
**Because:** #716
**Strength:** binding
**Decay:** volatile, recheck 2027-04-15
**Tags:** genai, privacy, data-protection, ct-genai

### R-AITESTING-008 · Verify generated tests against the test basis
**Rule:** Check every LLM-generated test against the test basis and run it, because hallucinations, reasoning errors and bias can look plausible.
**When:** Accepting AI-generated test cases, data or analysis.
**Because:** #715
**Strength:** binding
**Decay:** volatile, recheck 2027-04-15
**Tags:** genai, hallucination, review, ct-genai

### R-AITESTING-009 · Repeat runs and count review time
**Rule:** Evaluate GenAI output over repeated runs with statistically relevant samples and count generation plus review time when reporting efficiency, because LLMs are non-deterministic.
**When:** Judging a prompt or claiming time saved by generative AI.
**Because:** #714
**Strength:** advisory
**Decay:** volatile, recheck 2027-04-15
**Tags:** genai, metrics, non-determinism, ct-genai
