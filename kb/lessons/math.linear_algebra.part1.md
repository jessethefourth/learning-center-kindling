---
id: lesson.math_linear_algebra.part1
topic: math.linear_algebra
part: 1
title: "Vectors, length and the dot product"
est_minutes: 35
---

## Learn
Linear algebra is the maths of lists of numbers and what you can do with them. AI models, 3D
graphics and search engines are built on it. You don't need proofs; you need a feel for the core
operations.

### A vector is a list of numbers
A **vector** is an ordered list, such as (3, 4). It can mean two things at once:
- **An arrow or a point:** (3, 4) is 3 steps right and 4 steps up. Graphics use vectors for positions,
  directions and velocities.
- **A record of features:** a login event could be (failed attempts, new country? 0/1, hour of day) =
  (3, 1, 2). Each position is a *dimension*. A machine-learning (ML) model only sees numbers, so every
  input it gets (an image, a sentence, a transaction) is first turned into a vector.

Order matters: (3, 4) and (4, 3) are different vectors, just as the columns of a spreadsheet row have
fixed meanings.

### The basic operations
| Operation | Rule | Example |
| --- | --- | --- |
| Add | Add matching positions | (2, 1) + (1, 3) = (3, 4) |
| Scale | Multiply every entry by a number | 2 × (2, 1) = (4, 2) |
| Length (magnitude) | √(sum of squares), which is Pythagoras | ‖(3, 4)‖ = √(9 + 16) = 5 |
| **Dot product** | Multiply matching positions, then add | (2, 1) · (1, 3) = 2×1 + 1×3 = 5 |

### Why the dot product matters
The dot product measures **how much two vectors point the same way**:
- large and positive → similar direction;
- zero → at right angles ("perpendicular"), unrelated;
- negative → opposite directions.

Two everyday uses:
1. **A weighted score.** A risk score of (2, 10, 1) weights on (failed attempts, new country, hour)
   is just weights · features. Most ML models start with exactly this.
2. **Similarity.** Divide the dot product by both lengths to get the **cosine similarity**, a number
   from −1 to 1 that ignores length and keeps only direction.

### Embeddings
An **embedding** is a vector a model produces to represent meaning, often with hundreds or thousands
of dimensions. Things with similar meaning get vectors pointing in similar directions, so "find
similar documents" becomes "find vectors with high cosine similarity". This is how semantic search
works, and how an AI assistant finds the right passage to quote.

**Analogy (kitchen):** describe each dish as a flavour vector (sweet, salty, sour, bitter, umami).
Two dishes whose vectors point the same way taste alike, even if one is a big portion (longer
vector) and the other a small one. Cosine similarity compares the flavour profile, not the portion.

## Example: which word is closest to "cat"?
Toy 3-dimensional embeddings (real ones are much longer):
cat = (1, 2, 2), kitten = (2, 1, 2), car = (2, −2, 1).

1. Lengths: ‖cat‖ = √(1 + 4 + 4) = 3; ‖kitten‖ = √(4 + 1 + 4) = 3; ‖car‖ = √(4 + 4 + 1) = 3.
2. cat · kitten = 1×2 + 2×1 + 2×2 = 8. Cosine = 8 ÷ (3 × 3) = 8/9 ≈ **0.89**: very similar.
3. cat · car = 1×2 + 2×(−2) + 2×1 = 0. Cosine = **0**: unrelated.

In Python with NumPy (the standard library for arrays of numbers):

```python
import numpy as np
cat, kitten = np.array([1, 2, 2]), np.array([2, 1, 2])
cos = cat @ kitten / (np.linalg.norm(cat) * np.linalg.norm(kitten))   # @ means dot product
print(round(cos, 2))   # 0.89
```

## Practice
1. (1, 2) + (3, −1) = ?
2. 3 × (2, −1, 0) = ?
3. What is the length of (6, 8)?
4. (1, 2, 3) · (4, 0, −1) = ?
5. Are (2, 3) and (3, −2) perpendicular? How can you tell?
6. A login has features (3 failed attempts, new country = 1, hour flag = 0) and a model uses weights
   (2, 10, 1). What's the risk score?

*Answers:* (4, 1) · (6, −3, 0) · 10 (√(36 + 64)) · 1 (4 + 0 − 3) · yes: their dot product is 2×3 + 3×(−2) = 0 · (2, 10, 1) · (3, 1, 0) = 6 + 10 + 0 = 16.

## Apply it
Pick five foods you cook often and score each from 0 to 5 on sweet, salty, sour and spicy, giving
four-number vectors. In a spreadsheet (`=SUMPRODUCT(A2:D2, A3:D3)` is a dot product) or in Python
with NumPy (`nix-shell -p "python3.withPackages (ps: [ ps.numpy ])"` gives you a temporary shell with
it), compute the cosine similarity of every pair. Do the pairs the maths calls most similar match
your palate? You've just built a tiny recommendation engine.

## Bridges
Machine learning (ai.ml_basics) feeds feature vectors into weighted sums, and large language models
(ai.llm_basics) use embeddings for meaning and search. In security, the same similarity maths
groups look-alike malware samples and phishing emails.

## Summary
- A vector is an ordered list of numbers: a point or arrow, or a record of features.
- Add and scale entry by entry; length is Pythagoras on all the entries.
- The dot product multiplies matching entries and adds; it's both a weighted score and a similarity measure.
- Cosine similarity (dot product ÷ both lengths) compares direction only; embeddings use it to find similar meaning.
