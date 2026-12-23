"""
LAB 1: NORMAL PROGRAM (not AI)

1. You type a sum, like 2 + 3.
2. The program splits it into three parts: 2, + and 3.
3. It checks which sign you typed.
4. For each sign, a human already wrote the exact steps.
5. It follows those steps and prints the answer.
6. The same input always gives the same answer. It is a fact, not a guess.
7. If you type a sign with no rule, like ^, it gets stuck.

REMEMBER: a human wrote every step. No judgement and no learning.
"""

expression = input("Type a sum like 2 + 3 (with spaces): ")
left, sign, right = expression.split()
a = float(left)
b = float(right)

print(f"\nStep 1: I split your text into {left!r}, {sign!r} and {right!r}")
print(f"Step 2: I look for the rule written for {sign!r}")

if sign == "+":
    answer = a + b
elif sign == "-":
    answer = a - b
elif sign == "*":
    answer = a * b
elif sign == "/":
    answer = a / b
else:
    answer = "No human wrote a rule for this sign, so I am stuck."

print(f"Step 3: Answer = {answer}")
