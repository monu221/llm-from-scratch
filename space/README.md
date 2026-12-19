---
title: BardGPT
emoji: 🎭
colorFrom: indigo
colorTo: yellow
sdk: gradio
app_file: app.py
pinned: false
---

# BardGPT

BardGPT is a small GPT-style language model (4 transformer blocks, 6 attention heads, 128-character context, 1.8M parameters) built from scratch in PyTorch and trained on Tiny Shakespeare, about 1.1 million characters of his plays. It works one character at a time and reaches a validation loss of 1.49.

Type a start (for example a character name such as `ROMEO:`), pick a temperature and a length, and press **Generate**. Lower temperatures give safer, more repetitive text; higher ones give more variety and more mistakes. BardGPT picks up names, play format and spelling, but not meaning.

Credits: based on Andrej Karpathy's "Let's build GPT" tutorial.
