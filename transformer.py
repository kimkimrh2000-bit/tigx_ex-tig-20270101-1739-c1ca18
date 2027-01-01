"""Bidirectional Transformer encoder with per-token vocabulary logits."""

import math

import torch
from torch import nn


class Transformer(nn.Module):
    def __init__(
        self,
        vocab_size: int,
        d_model: int,
        num_heads: int,
        num_layers: int,
        d_ff: int = 2048,
        max_seq_len: int = 512,
        dropout: float = 0.1,
    ):
        super().__init__()
        if min(vocab_size, d_model, num_heads, num_layers, d_ff, max_seq_len) <= 0:
            raise ValueError("All model dimensions and layer counts must be positive")
        if d_model % num_heads:
            raise ValueError("d_model must be divisible by num_heads")

        self.embedding = nn.Embedding(vocab_size, d_model)
        self.embedding_scale = math.sqrt(d_model)
        self.dropout = nn.Dropout(dropout)

        positions = torch.arange(max_seq_len).unsqueeze(1)
        frequencies = torch.exp(
            torch.arange(0, d_model, 2) * (-math.log(10000.0) / d_model)
        )
        angles = positions * frequencies
        encoding = torch.empty(max_seq_len, d_model)
        encoding[:, 0::2] = angles.sin()
        encoding[:, 1::2] = angles[:, : d_model // 2].cos()
        self.register_buffer("positional_encoding", encoding, persistent=False)

        self.layers = nn.ModuleList(
            nn.TransformerEncoderLayer(
                d_model=d_model,
                nhead=num_heads,
                dim_feedforward=d_ff,
                dropout=dropout,
                batch_first=True,
            )
            for _ in range(num_layers)
        )
        self.output = nn.Linear(d_model, vocab_size)

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        """Map integer IDs of shape (batch, seq_len) to (batch, seq_len, vocab_size)."""
        if token_ids.ndim != 2:
            raise ValueError("token_ids must have shape (batch, seq_len)")
        seq_len = token_ids.size(1)
        if seq_len > self.positional_encoding.size(0):
            raise ValueError("Sequence length exceeds max_seq_len")

        hidden = self.embedding(token_ids) * self.embedding_scale
        hidden = self.dropout(hidden + self.positional_encoding[:seq_len])
        for layer in self.layers:
            hidden = layer(hidden)
        return self.output(hidden)
