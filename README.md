# Day 68: Stacking and Blending

Part of my 100 Days of Machine Learning learning journal. These are my own
study notes and practice code for this day, written in my own words.

## What this topic is about

Today is about combining different models with a meta-learner. The goal is to understand the idea well enough to
explain it simply, use it in code, and know where it fits in a real machine
learning project. Small, correct examples matter more than memorised
definitions, so the practice file builds the core idea step by step on
synthetic data and prints the result.

## Key concepts

- Many weak models, one strong vote
- Diversity between base models
- Bagging versus boosting
- Variance reduction through averaging
- How stacking and blending connects to the days before and after it in this journal

## Worked example

Example: if 70 of 100 trees vote 'yes', a random forest predicts 'yes' with roughly 70 percent vote share.

## Practice file

`practice.py` contains an original, runnable Python demo for this topic.
It creates small synthetic data, applies the main idea of stacking and blending,
and prints the output so the result can be checked by running:

```bash
python practice.py
```

## Source credit

Learning reference (my fork): https://github.com/Pururajchauhan/100-days-of-machine-learning
The original course material belongs to its original author. The notes and
code in this repository are my own original practice, not copied material.
