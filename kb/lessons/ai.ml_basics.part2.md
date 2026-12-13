---
id: lesson.ai_ml_basics.part2
topic: ai.ml_basics
part: 2
title: "Is the model any good? Test data, overfitting and the confusion matrix"
est_minutes: 35
---

## Learn
In part 1 a model learned a rule from labelled examples. Now the harder question: **will it work on data it
has never seen?** That is the only thing that matters, and it's where most ML projects go wrong.

### Split the data: train, validation, test
Never grade a model on the examples it trained on. It's like studying with the answer key, then taking the
same exam: a perfect score proves nothing. So the labelled data is split before training starts:
| Set | Typical share | Used for |
| --- | --- | --- |
| **Training set** | the majority | Learning the parameters |
| **Validation set** | a smaller slice | Comparing model versions and settings while you build |
| **Test set** | a smaller slice, locked away | One final, honest score at the end |

If you keep tweaking until the *test* score looks good, the test set quietly becomes training data, and the
score is no longer honest.

### Overfitting and underfitting
- **Overfitting:** the model memorises the training examples, noise included, instead of the general pattern.
  Training score excellent, test score poor. Like a student who memorised last year's practice quiz word for
  word and freezes when the questions are reworded.
- **Underfitting:** the model is too simple to capture the pattern at all. Poor on training *and* test data.
- The fix for overfitting is usually more (and more varied) data, a simpler model, or stopping training earlier.

### Data leakage
**Leakage** is when a feature secretly contains the answer. Example: a fraud model that uses the field
"chargeback filed", which only exists *after* fraud is confirmed. It scores brilliantly in testing and is
useless in real life, because at prediction time that field is always empty.

### The confusion matrix
For a yes/no classifier, every prediction lands in one of four boxes. Take "fraud" as the positive class:
| | Actually fraud | Actually legitimate |
| --- | --- | --- |
| **Model says fraud** | True positive (TP) | False positive (FP): a false alarm |
| **Model says legitimate** | False negative (FN): a miss | True negative (TN) |

From those four counts:
- **Accuracy** = (TP + TN) / everything. Share of all predictions that were right.
- **Precision** = TP / (TP + FP). When it raises an alert, how often is it real?
- **Recall** = TP / (TP + FN). Of all the real fraud, how much did it catch?

**Analogy (SOC work):** you already know this trade-off from alert tuning. Low precision means analysts drown in
false positives and start ignoring alerts. Low recall means attacks slip through quietly. Moving the
threshold trades one for the other: lower it and recall rises while precision falls; raise it and the reverse.

### The base-rate trap
When the thing you're looking for is rare (fraud, intrusions, a disease), **accuracy lies**. If 2% of
transactions are fraud, a "model" that always says *legitimate* is 98% accurate and catches nothing. For rare
events, look at precision and recall, not accuracy.

### Bias and drift
- **Biased data:** a model learns whatever patterns the training data holds, including unfair ones. If past
  loan decisions were skewed against a neighbourhood, a model trained on them repeats the skew (more in
  ai.ethics_policy).
- **Drift:** the world changes after training. Attackers change tactics, customers change habits. A fraud model
  that was great last year degrades quietly, so models need monitoring and retraining, like signatures need
  updates.

## Example: a fraud model that looks great and isn't (yet)
A bank tests a fraud model on 1,000 transactions it never trained on. 20 are really fraud, 980 are legitimate.
The model flags 30 transactions; 15 of them are real fraud.

1. TP = 15 (flagged and fraud). FP = 30 - 15 = 15 (flagged, but legitimate).
2. FN = 20 - 15 = 5 (fraud it missed). TN = 980 - 15 = 965.
3. Check: 15 + 15 + 5 + 965 = 1,000. Good.
4. **Accuracy** = (15 + 965) / 1,000 = 980 / 1,000 = **98%**.
5. **Precision** = 15 / 30 = **50%**: half its alerts are false alarms.
6. **Recall** = 15 / 20 = **75%**: it catches three of every four frauds.

Now compare the lazy "never fraud" model: TP = 0, TN = 980, accuracy = 980 / 1,000 = **98%** too, with recall
0%. Same accuracy, completely different value. The bank should judge the model by recall (fraud caught) and
precision (analyst workload), and decide which matters more for this job.

## Practice
1. Why must the test set be kept apart from training?
2. A model scores 99% on training data and 61% on test data. What's the likely problem?
3. A spam filter sends a real job offer to the spam folder. Which box of the confusion matrix is that (spam = positive)?
4. 10,000 logins, 50 are attacks. A detector flags 100 logins, 40 of which are attacks. Work out precision and recall.
5. A churn model uses the feature "account closed date". What's wrong?
6. Your phishing model's recall falls month after month though nothing in it changed. What is this called?

*Answers:* 1. Otherwise you're grading it on answers it memorised, so the score doesn't show how it does on new data · 2. Overfitting · 3. False positive · 4. Precision = 40 / 100 = 40%; recall = 40 / 50 = 80% · 5. Data leakage: that field only exists after the customer has already left · 6. Drift (the data changed after training).

## Apply it
Audit a real classifier you use every day: your Gmail spam filter.
1. Open the Spam folder. Count the messages from the last 7 days, and how many are actually legitimate
   (false positives).
2. Look through the inbox for the same 7 days. Count spam or phishing that got through (false negatives).
3. Treat the rest of the spam folder as true positives. Work out **precision** = TP / (TP + FP) and,
   from the misses, **recall** = TP / (TP + FN).
4. Write two sentences: which mistake costs you more (a missed bill or a phishing email in the inbox?) and
   which way you'd want Google to move the threshold for you.

Use your own mailbox only, and don't open links or attachments in anything suspicious while you count.

## Bridges
Precision and recall are the same ideas behind SIEM alert tuning in sec.network_defense and CySA+ work, and
they connect to math.statistics through `bridge.stats_three_ways`. Biased training data leads straight into
ai.ethics_policy, and attacks on training data (data poisoning) are covered in ai.ai_security.

## Summary
- Split data into training, validation and test sets; the test set gives the only honest score.
- Overfitting = memorised the training data; underfitting = too simple. Leakage = a feature that contains the answer.
- Confusion matrix: TP, FP (false alarm), FN (miss), TN. Precision = TP/(TP+FP); recall = TP/(TP+FN).
- For rare events, accuracy misleads; use precision and recall and pick the trade-off that fits the cost of each mistake.
- Models inherit bias from their data and degrade as the world drifts, so they need monitoring.
