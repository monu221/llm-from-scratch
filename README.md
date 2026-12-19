# BardGPT

**BardGPT** is a small GPT-style language model I built from scratch in PyTorch and trained on my own GPU (RTX 4060 laptop), to understand how LLMs work inside. It learned to write in the style of Shakespeare ("the Bard") from about 1.1 million characters of his plays.

## What I built

| Stage | Model | Parameters | Validation loss |
|---|---|---|---|
| 1 | Bigram (next character from the current one) | 4,225 | ~2.45 |
| 2 | Single-head self-attention, 32-character context | 22,721 | ~2.30 |
| 3 | **BardGPT**: 4 transformer blocks, 6 heads, 128-character context | 1,827,137 | **1.49** |

Trained on Tiny Shakespeare (about 1.1 million characters), character-level tokenisation, 90/10 train/validation split.

## Sample output

```
BENVOLIO:
My lord, is my kinsman, my lord, I'll not see him.

ROMEO:
It beseech to-night.
```

BardGPT learns character names, play format, spelling and fragments of grammar, but not meaning.

## What I learned

- An LLM predicts the next token; text generation is that prediction in a loop.
- Self-attention: each position uses a query and keys to decide which earlier positions matter, with a causal mask so it never sees the future.
- Multi-head attention, feed-forward layers, residual connections and layer norm are what make deeper models trainable.
- Validation loss shows overfitting: after ~3,500 steps, train loss kept falling while validation loss levelled off at ~1.50.

## Files

- `tiny_gpt.ipynb`: the notebook, from bigram to BardGPT
- `learning-log.md`: notes after each session

Following Andrej Karpathy's "Let's build GPT" approach, typed and run step by step.
