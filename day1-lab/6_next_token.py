"""
LAB 6: WATCH AN LLM PREDICT THE NEXT TOKEN

1. You type the start of a sentence.
2. The text is cut into tokens, and each token becomes a number.
3. The model gives a probability to every token it knows.
4. We print the top 5 guesses with their percentages.
5. Temperature 0 always takes the top guess.
6. Temperature 1 picks with some luck, so the tries differ.

REMEMBER: an LLM predicts one token, adds it to the text, and repeats.
"""
from run_file import LLM

llm = LLM("models/base")
text = input("Start a sentence (Enter = The capital of France is): ") or "The capital of France is"

tokens = llm.tokenizer.encode(text).ids
print("\nYour text as tokens:", [llm.tokenizer.decode([t]) for t in tokens])
print("What the model really sees:", tokens)

chances = llm.next_token_probabilities(tokens)
print(f"\nIt gave a probability to all {len(chances):,} possible tokens. The top 5:")
for token in chances.argsort()[::-1][:5]:
    percent = chances[token] * 100
    print(f"   {llm.tokenizer.decode([int(token)])!r:15} {percent:5.1f}%  {'#' * int(percent / 2)}")

print("\nTemperature 0, two tries (always takes the top one):")
for _ in range(2):
    print("  ", repr(llm.write(text, max_tokens=12)))
print("\nTemperature 1, two tries (sampling, some luck involved):")
for _ in range(2):
    print("  ", repr(llm.write(text, max_tokens=12, temperature=1)))
