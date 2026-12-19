# Learning log

## 13 Dec: bigram model
- Trained on RTX 4060. Loss 4.68 to 2.45, then stuck: it only sees one character back.

## 15 Dec: single-head attention
- 22,721 parameters, looks back 32 characters. Loss 2.30, more real words.

## 18 Dec: BardGPT, full tiny GPT
- 4 blocks, 6 heads, 128-char context, 1,827,137 parameters.
- Val loss 1.49 (bigram 2.45, single head 2.30). Overfitting starts after ~3,500 steps.
