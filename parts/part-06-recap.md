# Part 6 Recap — Machine Learning

**Page type:** Part recap  
**Editorial status:** Draft for author review after Pass 10  
**Related concepts:** FND-76–93

## From a real question to a model in use

Machine learning begins with a task, not an algorithm. A real-world goal is translated into examples and, where appropriate, targets to learn. Features describe the information available to the model at prediction time. Supervised learning uses examples with known targets; unsupervised learning explores structure without a supplied target label; reinforcement learning learns through actions and feedback from an environment.

A model is a function with adjustable parameters. During training, it makes predictions, measures a loss or objective and updates its parameters repeatedly. Training, validation and test data have different roles: fitting a model, guiding development choices and providing held-out evidence are not interchangeable activities.

## Learning is not the same as memorising

The aim is to generalise: to perform usefully on new examples from the intended setting. Underfitting misses useful patterns; overfitting follows the training examples too closely; regularisation can discourage unnecessary complexity, but too much restraint can also hide real structure. Data leakage creates false confidence when information unavailable in real use or improperly separated evaluation data influences development. Even a well-evaluated model may become less useful when the population, inputs or relationship between inputs and outcomes changes.

## Different tasks need different representations and evidence

Classification predicts a category; regression estimates a numerical quantity. Clustering groups examples according to a chosen notion of similarity, while dimensionality reduction creates a representation with fewer dimensions. Decision trees use feature-based splits; ensembles combine several models. Embeddings represent items as vectors so that selected relationships can be compared.

These methods do not reveal unquestionable truth. Results depend on the task, examples, representation, assumptions and evaluation choices.

## A model has a lifecycle

Evaluation asks whether predictions work for the intended task. Calibration asks whether predicted probabilities match observed frequencies across comparable groups. Neither a single score nor a well-calibrated probability guarantees a good decision. After deployment, service reliability and model behaviour must be monitored separately. Changes require investigation and controlled updates; automatic retraining is not a substitute for understanding what changed.

## The central mental model

**Frame the task → prepare valid examples → choose a learning approach → train and test honestly → evaluate for the intended use → deploy and monitor → learn from new evidence.**

Machine learning is a disciplined way to learn useful patterns from data. Its quality depends as much on framing, data, evaluation and operating context as on the model itself.

---

*This recap is an editorial draft prepared from the Pass 10 topic sequence. It must be reviewed alongside the approved Pass 9 and Pass 10 teaching content before author approval.*
