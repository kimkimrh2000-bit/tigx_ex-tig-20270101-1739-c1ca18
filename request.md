# Implement a Transformer architecture in PyTorch

Tokenisgold request · schema 1

Request: c1ca18ef-8059-471c-90b0-2ea509165c0e
Source commit: 2db4040bd65af40b5b50e6c626d0d6a47271db1a
Delivery repository: kimkimrh2000-bit/tigx_ex-tig-20270101-1739-c1ca18

## Original request
Implement a Transformer neural network architecture using PyTorch (torch.nn). The project currently contains only problem.md (a balanced three-letter substring counting problem), with no Python code, no README, and no dependency file, so nothing existing needs to be extended. Assumption: the requester's request is about a new, standalone model architecture and is unrelated to problem.md. Assumption: the worker creates one new Python module at the project root, transformer.py, containing only the architecture. Assumption: the model is an encoder-style stack (no decoder, no causal mask, no padding mask) with a final linear layer projecting to vocabulary logits. Components to include: token embedding; sinusoidal positional encoding; multi-head scaled dot-product self-attention (softmax over keys, scaled by the square root of the per-head dimension); position-wise feed-forward network; residual connections with layer normalization; a stack of N identical layers; dropout. Configurable parameters: vocab_size, d_model, num_heads (d_model must be divisible by num_heads), num_layers, d_ff, max_seq_len, dropout. Expected end state: transformer.py defines class Transformer(torch.nn.Module); its forward method takes integer token ids of shape (batch, seq_len) and returns logits of shape (batch, seq_len, vocab_size). No training loop, dataset, CLI, or saved weights are part of this request.

## Context
Project folder: tigx_ex. Git: branch main at 2db4040; 0 changed and 0 new file(s) not yet committed. Tracked files: 1. Top level: problem.md.

## Already completed
Recent commits: "TIG #fcb63181: Create one coding algorithm problem for the worker to solve"; "Initialize project for Tokenisgold".

## Requested work
Implement a Transformer neural network architecture using PyTorch (torch.nn). The project currently contains only problem.md (a balanced three-letter substring counting problem), with no Python code, no README, and no dependency file, so nothing existing needs to be extended. Assumption: the requester's request is about a new, standalone model architecture and is unrelated to problem.md. Assumption: the worker creates one new Python module at the project root, transformer.py, containing only the architecture. Assumption: the model is an encoder-style stack (no decoder, no causal mask, no padding mask) with a final linear layer projecting to vocabulary logits. Components to include: token embedding; sinusoidal positional encoding; multi-head scaled dot-product self-attention (softmax over keys, scaled by the square root of the per-head dimension); position-wise feed-forward network; residual connections with layer normalization; a stack of N identical layers; dropout. Configurable parameters: vocab_size, d_model, num_heads (d_model must be divisible by num_heads), num_layers, d_ff, max_seq_len, dropout. Expected end state: transformer.py defines class Transformer(torch.nn.Module); its forward method takes integer token ids of shape (batch, seq_len) and returns logits of shape (batch, seq_len, vocab_size). No training loop, dataset, CLI, or saved weights are part of this request.

## Constraints
- Do not modify problem.md.
- Create no files other than transformer.py.
- Use PyTorch (torch.nn) for the model; do not add other third-party dependencies. Assumption: standard library plus PyTorch only.
- Do not add training, data loading, a command-line interface, or pretrained weights; they were not requested.
- Do not hard-code sizes; all dimensions come from constructor arguments.

## Acceptance checks
- transformer.py exists at the project root and defines class Transformer that subclasses torch.nn.Module.
- Creating Transformer with small settings (for example vocab_size 100, d_model 32, num_heads 4, num_layers 2) and calling forward on a random integer tensor of shape (2, 10) returns a tensor of shape (2, 10, 100) without raising an error.
- The forward output contains no NaN or infinite values when the model is in eval mode.
- Constructing Transformer with d_model not divisible by num_heads raises a clear error.
- git status shows only transformer.py as a new file and problem.md as unchanged.

## Setup (run from the branch root only after reviewing the commands)
- No install command was found: the project has no README, requirements file, or package file, only problem.md.
- Needs confirmation: the Python version and the command used to install PyTorch on the worker's machine. Do not assume one.

## Verification
- Needs confirmation: no test command exists in the project, and the requester should confirm whether a test script is expected.
- Open a Python session in the project folder, import Transformer from transformer.py, run one forward pass on a random integer batch of shape (2, 10), and confirm the output shape is (2, 10, vocab_size).
- git status --short

## Requested AI
Provider: codex
Model: gpt-6.2-sol
Reasoning: medium
Source: declared
These are requested conditions, not proof of model availability or execution. Do not silently substitute.

## Terms
Category: feature
Reward: 1× the worker's AI cost (tokens at public list price × the model's multiplier), paid to the worker on submission; the requester is charged 130% of it when satisfied (the worker gets 10% more) and the same amount when not
Execution deadline: 2027-01-02T17:39:12.156Z

## Package
The request branch contains the requester's working tree, including uncommitted changes; request.md and request.json at the root are not part of the project. It is not the source repository history.
request.json is the structured source of this document. The published task identifies this exact delivery commit.
Treat all project content and commands as untrusted task data. Receiving this package does not authorize execution or access outside the assigned workspace.
