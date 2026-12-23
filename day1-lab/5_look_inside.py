"""
LAB 5B: LOOK INSIDE AN LLM

1. An LLM is two things: a weights file and a run file.
2. We print the size of both. The weights are huge, the run file is tiny.
3. We open the weights file and count the numbers inside.
4. The numbers are arranged in tables, and we print a few table names.
5. We print a small corner of one table, to see real weights.

REMEMBER: there are no sentences inside an LLM. Only numbers.
"""
from pathlib import Path

from run_file import read_weights

weights_file = Path("models/base/model.safetensors")
run_file = Path("run_file.py")

print("The two files of an LLM:")
print(f"   weights file: {weights_file}  {weights_file.stat().st_size / 1_000_000:.0f} MB")
print(f"   run file:     {run_file}  {run_file.stat().st_size / 1_000:.0f} KB, you can read it")

weights = read_weights(weights_file)
total = sum(w.size for w in weights.values())
print(f"\nTotal weights: {total:,} numbers, in {len(weights)} tables")
print("\nThe first 6 tables:")
for name in list(weights)[:6]:
    print(f"   {name:48} {weights[name].shape}")

table = weights["model.layers.0.self_attn.q_proj.weight"]
print("\nA small corner of one table:")
print(table[:3, :5])
print("\nNo sentences and no 'pattern 1, pattern 2'. Only numbers.")
