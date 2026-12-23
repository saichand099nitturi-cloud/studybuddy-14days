"""THE RUN FILE: the maths that turns weights into the next token.
Karpathy's example was about 500 lines of C. This is a small Python version.
There is no cricket, no facts and no grammar in here. Only maths.
All the knowledge is in the weights file.
"""
import json
from pathlib import Path

import numpy as np
from tokenizers import Tokenizer


def read_weights(path):
    """Open the weights file. It is a list of names, then the numbers themselves."""
    with open(path, "rb") as f:
        size_of_list = int.from_bytes(f.read(8), "little")
        names = json.loads(f.read(size_of_list))
        raw = f.read()
    names.pop("__metadata__", None)
    weights = {}
    for name, info in names.items():
        start, end = info["data_offsets"]
        numbers = np.frombuffer(raw[start:end], dtype=np.uint16)
        if info["dtype"] == "BF16":     # a short number format used for AI models
            numbers = (numbers.astype(np.uint32) << 16).view(np.float32)
        elif info["dtype"] == "F16":
            numbers = numbers.view(np.float16).astype(np.float32)
        else:
            raise ValueError(f"Unexpected number format: {info['dtype']}")
        weights[name] = numbers.reshape(info["shape"])
    return weights


def softmax(x):
    """Turn any scores into probabilities that add up to 1."""
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


class LLM:
    def __init__(self, folder):
        folder = Path(folder)
        self.config = json.loads((folder / "config.json").read_text(encoding="utf-8"))
        self.tokenizer = Tokenizer.from_file(str(folder / "tokenizer.json"))
        self.w = read_weights(folder / "model.safetensors")

    def normalise(self, x, name):
        size = np.sqrt((x * x).mean(axis=-1, keepdims=True) + self.config["rms_norm_eps"])
        return x / size * self.w[name]

    def next_token_probabilities(self, tokens):
        """Text so far goes in. A probability for EVERY possible next token comes out."""
        c, w = self.config, self.w
        n = len(tokens)
        heads, kv_heads = c["num_attention_heads"], c["num_key_value_heads"]
        head_size = c["hidden_size"] // heads

        # Position information, so the model knows the word order
        speed = 1 / c["rope_theta"] ** (np.arange(0, head_size, 2) / head_size)
        angles = np.outer(np.arange(n), speed)
        cos = np.concatenate([np.cos(angles)] * 2, axis=-1).astype(np.float32)
        sin = np.concatenate([np.sin(angles)] * 2, axis=-1).astype(np.float32)

        def rotate(x):
            half = head_size // 2
            return x * cos + np.concatenate([-x[..., half:], x[..., :half]], axis=-1) * sin

        no_peeking = np.triu(np.full((n, n), -np.inf, dtype=np.float32), 1)

        x = w["model.embed_tokens.weight"][tokens]      # each token becomes a row of numbers
        for i in range(c["num_hidden_layers"]):         # many layers = "deep" learning
            p = f"model.layers.{i}."

            # Attention: each token looks back at the earlier tokens
            h = self.normalise(x, p + "input_layernorm.weight")
            q = (h @ w[p + "self_attn.q_proj.weight"].T).reshape(n, heads, head_size).transpose(1, 0, 2)
            k = (h @ w[p + "self_attn.k_proj.weight"].T).reshape(n, kv_heads, head_size).transpose(1, 0, 2)
            v = (h @ w[p + "self_attn.v_proj.weight"].T).reshape(n, kv_heads, head_size).transpose(1, 0, 2)
            k = np.repeat(rotate(k), heads // kv_heads, axis=0)
            v = np.repeat(v, heads // kv_heads, axis=0)
            look_at = softmax(rotate(q) @ k.transpose(0, 2, 1) / head_size ** 0.5 + no_peeking)
            mixed = (look_at @ v).transpose(1, 0, 2).reshape(n, -1)
            x = x + mixed @ w[p + "self_attn.o_proj.weight"].T

            # Then more multiplication
            h = self.normalise(x, p + "post_attention_layernorm.weight")
            gate = h @ w[p + "mlp.gate_proj.weight"].T
            gate = gate / (1 + np.exp(-gate))
            x = x + (gate * (h @ w[p + "mlp.up_proj.weight"].T)) @ w[p + "mlp.down_proj.weight"].T

        last = self.normalise(x[-1], "model.norm.weight")
        return softmax(w["model.embed_tokens.weight"] @ last)

    def write(self, text, max_tokens=40, temperature=0.0, live=False):
        """Predict a token, add it to the text, predict again. That is all an LLM does."""
        random = np.random.default_rng()
        tokens = self.tokenizer.encode(text).ids
        start = len(tokens)
        for _ in range(max_tokens):
            chances = self.next_token_probabilities(tokens)
            if temperature == 0:
                token = int(chances.argmax())           # always the most likely token
            else:
                chances = softmax(np.log(chances + 1e-12).astype(np.float64) / temperature)
                token = int(random.choice(len(chances), p=chances))
            if token in (0, self.config["eos_token_id"]):  # the model says "I am finished"
                break
            tokens.append(token)
            if live:
                print(self.tokenizer.decode([token]), end="", flush=True)
        return self.tokenizer.decode(tokens[start:])
