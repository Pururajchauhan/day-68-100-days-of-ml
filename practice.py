"""
Day 68: Stacking and Blending
100 Days of Machine Learning - original practice code by Pururaj Chauhan.
Reference fork: https://github.com/Pururajchauhan/100-days-of-machine-learning
(original course material belongs to its original author; this code is my own)
"""

import numpy as np

rng = np.random.default_rng(68)
y_true = rng.integers(0, 2, 100)
# Five weak models, each right about 65-75 percent of the time.
votes = np.column_stack([
    np.where(rng.random(100) < acc, y_true, 1 - y_true)
    for acc in (0.65, 0.68, 0.70, 0.72, 0.75)
])
majority = (votes.mean(axis=1) >= 0.5).astype(int)

print("Topic: Stacking and Blending")
for i in range(votes.shape[1]):
    print(f"Model {i + 1} accuracy: {(votes[:, i] == y_true).mean():.3f}")
print("Majority-vote accuracy:", round((majority == y_true).mean(), 3))
print("Lesson: combining diverse weak models beats most single models.")
