"""
LAB 7: BASE MODEL vs ASSISTANT

1. We ask the same question to both versions of the model.
2. The base model only continues your text.
3. The assistant was trained further, so it tries to answer.
4. Both use the same run file and have the same number of weights.
5. Only the values of the weights are different.
6. This model is very small, so it can be wrong. That is hallucination.

REMEMBER: pre-training gives knowledge. Further training gives behaviour.
"""
from run_file import LLM

question = input("Ask something (Enter = What is the capital of France?): ") or "What is the capital of France?"

print("\nBASE MODEL (only continues your text):")
LLM("models/base").write(question, max_tokens=50, live=True)

print("\n\nASSISTANT (trained to answer):")
chat = f"<|im_start|>user\n{question}<|im_end|>\n<|im_start|>assistant\n"
LLM("models/assistant").write(chat, max_tokens=50, live=True)
print()
