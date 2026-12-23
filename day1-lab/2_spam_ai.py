"""
LAB 2: RULE-BASED AI

1. You type a message.
2. The program looks for 3 suspicious words: free, winner, click.
3. Each word it finds adds 1 point.
4. With 2 or more points it says SPAM, otherwise NORMAL.
5. This is a judgement, so it can be wrong. That is why we call it AI.
6. A human chose the words, the points and the limit of 2.
7. It misses "you won a lottery, send your bank details",
   because nobody wrote a rule for those words.
8. It never improves by itself. A human must add new rules.

REMEMBER: a human writes the rule. The machine only applies it.
"""

message = input("Type a message: ").lower()

points = 0

if "free" in message:
    points = points + 1
if "winner" in message:
    points = points + 1
if "click" in message:
    points = points + 1

print("Spam points:", points)

if points >= 2:
    print("I think this is SPAM")
else:
    print("I think this is a NORMAL message")