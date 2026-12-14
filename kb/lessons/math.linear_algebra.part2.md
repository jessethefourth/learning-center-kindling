---
id: lesson.math_linear_algebra.part2
topic: math.linear_algebra
part: 2
title: "Matrices: transforming vectors in graphics and neural networks"
est_minutes: 35
---

## Learn
A **matrix** is a grid of numbers with rows and columns. Its **shape** is written rows × columns: a
matrix with 2 rows and 3 columns is 2 × 3. A spreadsheet of 100 customers with 5 features each is a
100 × 5 matrix, with one row vector per customer.

### Matrix times vector
Multiplying a matrix by a vector means **taking the dot product of each row with the vector**. Each
row gives one number of the answer.

```
| 1  2 |   | 5 |   | 1×5 + 2×6 |   | 17 |
| 3  4 | × | 6 | = | 3×5 + 4×6 | = | 39 |
```

**Shape rule:** the number of columns in the matrix must equal the length of the vector. A 2 × 3
matrix takes a 3-number vector and returns a 2-number vector. In general an (m × n) matrix times an
(n × p) matrix gives (m × p); the inner numbers must match and the outer numbers are the result's
shape.

### A matrix is a transformation
Think of a matrix as a machine that moves every point. Graphics engines and game engines move, rotate
and scale every corner of every 3D model this way, many times a second.
| Matrix (rows) | What it does to (x, y) |
| --- | --- |
| [2, 0], [0, 3] | Scale: stretch x by 2 and y by 3 |
| [0, −1], [1, 0] | Rotate 90° anticlockwise: (x, y) → (−y, x) |
| [1, 0], [0, −1] | Mirror across the x-axis: (x, y) → (x, −y) |
| [1, 0], [0, 1] | **Identity**: changes nothing, like multiplying by 1 |

Doing one transformation after another is **matrix multiplication**, and **order matters**:
rotate-then-scale is usually not the same as scale-then-rotate.

### A neural-network layer is a matrix
One layer of a neural network computes **y = W x + b**:
- x is the input vector (the features);
- W is a weight matrix: each row is one "neuron", which takes a dot product (weighted score) of the inputs;
- b is a bias vector added on;
- then an *activation* such as ReLU (replace negatives with 0) is applied.

Training a model means adjusting the numbers in W and b. A large model is mostly huge matrices, and
GPUs are popular for AI because they do enormous numbers of these multiply-and-add steps in parallel.

**Analogy (banking):** a matrix is a set of scoring rules applied to one customer at once. Each
row is one score (credit risk, fraud risk, marketing fit) with its own weights; feed in the customer's
feature vector and out comes a vector of scores.

## Example: one tiny neural-network layer
Input x = (3, 1, 2). Weights W has two rows: [1, 2, 0] and [0, 1, −1]. Bias b = (1, 1).
1. Shape check: W is 2 × 3 and x has 3 entries, so it works; the output has 2 entries.
2. Row 1 · x = 1×3 + 2×1 + 0×2 = **5**.
3. Row 2 · x = 0×3 + 1×1 + (−1)×2 = **−1**.
4. Add the bias: (5, −1) + (1, 1) = (6, 0).
5. ReLU: no negatives remain, so the output is **(6, 0)**.

```python
import numpy as np
W = np.array([[1, 2, 0], [0, 1, -1]])
x = np.array([3, 1, 2])
b = np.array([1, 1])
print(np.maximum(W @ x + b, 0))   # [6 0]
```

And order mattering, with S = scale x by 2 ([2, 0], [0, 1]) and R = rotate 90°: start at (1, 0).
Rotate then scale: R gives (0, 1), then S gives (0, 1). Scale then rotate: S gives (2, 0), then R gives
(0, 2). Different results.

## Practice
1. A matrix has 3 rows and 4 columns. What is its shape, and how long must a vector be to multiply it?
2. [1, 2], [3, 4] (as rows) times (1, 1) = ?
3. Rotate (0, 2) by 90° anticlockwise using [0, −1], [1, 0].
4. What is the shape of a (2 × 3) matrix times a (3 × 5) matrix?
5. What does the matrix [0, 1], [1, 0] do to (5, 7)?
6. A layer has weights W = [2, 0], [1, 1] and no bias. What does it output for x = (1, −3) after ReLU?

*Answers:* 3 × 4; length 4 · (3, 7) · (−2, 0) · 2 × 5 · swaps the entries: (7, 5) · W x = (2, −2); ReLU turns it into (2, 0).

## Apply it
In a Python shell with NumPy (`nix-shell -p "python3.withPackages (ps: [ ps.numpy ])"`, then
`python3`), make the four corners of a square: `sq = np.array([[0,0],[1,0],[1,1],[0,1]]).T` (`.T`
flips rows and columns, so each column is one corner). Multiply it by the scale, rotate and mirror
matrices from the table with `M @ sq` and sketch the corners on paper each time. Then check that
rotating four times by 90° (`R @ R @ R @ R`) gives the identity matrix.

## Bridges
This is the machinery inside the models of ai.ml_basics and ai.llm_basics. In graphics and web work,
CSS `transform: matrix(...)` uses the same idea to rotate and scale page elements. In networking
and security, the "weights × features" pattern shows up again in anomaly-scoring tools.

## Summary
- A matrix is a grid of numbers with a shape of rows × columns.
- Matrix × vector = the dot product of each row with the vector; inner dimensions must match.
- Matrices are transformations: scale, rotate, mirror; combining them is matrix multiplication, where order matters.
- A neural-network layer is y = W x + b followed by an activation; training adjusts W and b.
