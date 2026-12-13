---
id: lesson.ai_ml_basics.part1
topic: ai.ml_basics
part: 1
title: "What machine learning is: data, features, labels and training"
est_minutes: 35
---

## Learn
Most software follows **rules a person wrote**. Kindling's recommender is an example: `docs/RECOMMENDER.md`
lists the factors (career pull, value per effort, bridges...) and a human chose their weights (0.25, 0.20,
0.15...). The code in `backend/app/services/recommender.py` just applies them.

**Machine learning (ML)** flips that around. Instead of writing the rule, you give the computer many
**examples with the right answers**, and it works out a rule that fits them. If Kindling learned its weights
from which recommendations you actually finished, that would be ML.

### The vocabulary
| Term | Plain meaning | Security example |
| --- | --- | --- |
| **Example** (row, sample) | One case in the data | One email |
| **Feature** | A measurable fact about the example, fed into the model | Number of links, sender seen before (yes/no), "urgent" words |
| **Label** | The right answer for that example | Phishing or legitimate |
| **Model** | The rule the computer ends up with: a formula with adjustable numbers | "Score = 2 x (mismatched link) + 1 x (urgent words) ..." |
| **Parameters** (weights) | The adjustable numbers inside the model | The 2 and the 1 above |
| **Training** | Adjusting the parameters until the model's answers match the labels as well as possible | |
| **Loss** | A single number measuring how wrong the model is on the training data; training tries to shrink it | Count of misclassified emails |
| **Inference** (prediction) | Using the finished model on new examples it hasn't seen | Scoring today's inbox |

### Three families of ML
- **Supervised learning:** the data has labels. Two common jobs:
  - **classification** predicts a category (phishing / legitimate, fraud / not fraud);
  - **regression** predicts a number (tomorrow's bandwidth use, a house price).
- **Unsupervised learning:** no labels. The model finds structure on its own, such as **clustering** (grouping
  similar hosts) or **anomaly detection** (this login looks unlike all the others). Useful in security,
  where you rarely have a neat list of labelled attacks.
- **Reinforcement learning:** an agent tries actions, gets a reward or penalty, and learns which actions pay
  off (game-playing systems, robot control).

### How training works: guess, measure, adjust, repeat
1. Start the parameters at some guess (often random).
2. Run the training examples through the model and compute the **loss**.
3. Nudge each parameter in the direction that lowers the loss. The standard method, **gradient descent**,
   works out which direction is "downhill" for every parameter at once.
4. Repeat thousands or millions of times until the loss stops improving.

No step "understands" phishing. The model only finds numbers that separate the examples it was shown.
That's why **data quality matters more than anything else**: garbage in, garbage out. If your training emails
are all from 2019, the model learns 2019's phishing tricks.

**Analogy (kitchen):** a recipe card is traditional software: fixed rules. A new line cook learning to season
by taste is ML. The chef tastes each plate (the label), says "too salty" or "needs acid" (the loss), and the
cook adjusts the next one. After hundreds of plates the cook seasons well without a written rule, but only for
the dishes they practiced on. Put them on a station they've never seen and the instinct may be wrong.

### Where ML shows up in your world
Spam filters, card fraud alerts at your bank, EDR tools that flag unusual process behaviour, voice assistants,
and large language models (LLMs), which are supervised models trained to predict the next piece of text.

## Example: learning an alert threshold from data
You want a rule: "alert if failed logins in one hour >= *t*". Instead of guessing *t*, learn it from ten
hours of labelled history (A = attack, N = normal):

| Failed logins | 1 | 2 | 3 | 4 | 6 | 7 | 9 | 12 | 15 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Label | N | N | N | N | N | A | N | A | A | A |

- The **feature** is the failed-login count, the **label** is A/N, the model has one **parameter**, *t*.
- The **loss** is the number of mistakes: false alarms (N flagged) plus missed attacks (A not flagged).

Try some values:
| *t* | Flags | False alarms | Missed | Loss |
| --- | --- | --- | --- | --- |
| 5 | 6, 7, 9, 12, 15, 20 | 2 (6, 9) | 0 | 2 |
| 7 | 7, 9, 12, 15, 20 | 1 (9) | 0 | **1** |
| 8 | 9, 12, 15, 20 | 1 (9) | 1 (7) | 2 |
| 10 | 12, 15, 20 | 0 | 1 (7) | **1** |
| 13 | 15, 20 | 0 | 2 (7, 12) | 2 |

Training picks the lowest loss: *t* = 7 and *t* = 10 tie with one mistake each. The data can't break the tie,
so a human does: in security a missed attack usually costs more than a false alarm, so choose **7**. Real
training works the same way, just with millions of parameters and a smarter search than "try them all".

Notice the hour with 9 failed logins labelled N. Maybe a user forgot their new password. No threshold
gets every example right, and that's normal: real data is noisy.

## Practice
1. A bank's model reads amount, merchant country and time of day and outputs "fraud" or "not fraud".
   What are the features, what is the label, and is this classification or regression?
2. A tool groups 5,000 servers into clusters by their traffic pattern, with no labels given. Which family of ML is this?
3. Predicting next month's electricity bill in dollars: classification or regression?
4. In the example, what is the loss at *t* = 4?
5. Fill in the training loop: guess the parameters, ____, adjust, repeat.
6. A phishing model was trained only on English emails. Why might it do badly on Spanish ones?

*Answers:* 1. Features: amount, merchant country, time of day; label: fraud / not fraud; classification · 2. Unsupervised learning (clustering) · 3. Regression · 4. 3 (false alarms on 4, 6 and 9; nothing missed) · 5. measure the error (compute the loss) · 6. It only learned patterns present in its training data; Spanish emails look different, so its learned rule doesn't fit them.

## Apply it
Run the training from the example yourself. Save this as `learn_threshold.py` in your home folder and run
`python3 learn_threshold.py`:

```python
# Each pair: (failed logins in one hour, label). "A" = attack, "N" = normal.
data = [(1, "N"), (2, "N"), (3, "N"), (4, "N"), (6, "N"),
        (7, "A"), (9, "N"), (12, "A"), (15, "A"), (20, "A")]

best = None
for t in range(1, 22):                      # try every threshold
    false_alarms = sum(1 for x, y in data if x >= t and y == "N")
    missed = sum(1 for x, y in data if x < t and y == "A")
    errors = false_alarms + missed          # this is the "loss"
    print(f"t={t:2}  false alarms={false_alarms}  missed={missed}  errors={errors}")
    if best is None or errors < best[1]:
        best = (t, errors)

print("Learned threshold:", best[0], "with", best[1], "error(s)")
```

Then experiment, writing down the learned threshold each time:
1. Change `(9, "N")` to `(9, "A")`. What threshold does it learn now, and how many errors?
2. Add five more normal hours with 8 failed logins each. Does the threshold move?
3. Change the loss to `errors = false_alarms + 3 * missed` (a missed attack now costs three times as
   much). How does that change the choice?

You've just done what every ML system does: pick a loss that reflects what you care about, and let the data
choose the parameter.

## Bridges
ML is statistics put to work (`bridge.stats_three_ways`): the same ideas that explain averages and spread in
math.statistics explain model accuracy, A/B tests in marketing analytics and risk in investing. Large language
models (ai.llm_basics) are this same training loop at enormous scale.

## Summary
- Traditional software follows rules people write; ML learns a rule (the model's parameters) from labelled examples.
- Features are the inputs, labels are the right answers, the loss measures how wrong the model is.
- Supervised (classification or regression), unsupervised (clustering, anomaly detection) and reinforcement learning are the three families.
- Training repeats guess, measure loss, adjust, usually with gradient descent.
- A model only knows what its training data showed it: data quality decides results.
