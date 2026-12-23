"""
LAB 5A: DOWNLOAD A REAL (SMALL) LLM

1. SmolLM2-135M is a small open-weight LLM. Anyone can download it.
2. It comes from Hugging Face, which is like GitHub for AI models.
3. We download two versions of it:
   base      = after pre-training only
   assistant = the same model, trained further to follow instructions
4. For each version we take 3 files:
   model.safetensors = the weights (the memory)
   tokenizer.json    = the list of tokens it knows
   config.json       = its size and shape
5. Everything is saved in the "models" folder here, about 550 MB in total.

REMEMBER: with an open-weight model, you can hold the actual files.
"""
import urllib.request
from pathlib import Path

VERSIONS = {"base": "SmolLM2-135M", "assistant": "SmolLM2-135M-Instruct"}
FILES = ["config.json", "tokenizer.json", "model.safetensors"]


def show_progress(blocks, block_size, total):
    done = min(blocks * block_size, total) / 1_000_000
    print(f"\r   {done:.0f} of {total / 1_000_000:.0f} MB", end="")


for folder, name in VERSIONS.items():
    for file in FILES:
        target = Path("models") / folder / file
        if target.exists():
            print(f"{target} is already here")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        print(f"Downloading {target}")
        partial = target.with_suffix(".part")
        url = f"https://huggingface.co/HuggingFaceTB/{name}/resolve/main/{file}"
        urllib.request.urlretrieve(url, partial, show_progress)
        partial.rename(target)
        print()

print("\nDone. Open the models folder and look at the files.")
