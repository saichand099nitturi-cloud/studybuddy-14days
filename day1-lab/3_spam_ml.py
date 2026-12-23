"""
LAB 3: MACHINE LEARNING

1. We give 16 example messages: 8 spam and 8 normal.
2. Each one has its correct answer, called a label.
3. A human decides what to look at: the words.
4. CountVectorizer turns the messages into a table of word counts,
   because a machine can only work with numbers.
5. fit() is the learning. It compares spam with normal messages.
6. It gives every word its own points, called a weight.
   Plus means spam, minus means normal.
7. For a new message, it adds up the weights of its words.
8. predict() gives the final answer: SPAM or NORMAL.
9. It now catches the lottery message that Lab 2 missed.
10. It learns only during fit(), not from the messages you type later.

REMEMBER: a human gives examples. The machine finds the rule.
"""
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
 
spam = [
    "congratulations you won a lottery claim your prize",
    "you won a prize send your bank details now",
    "claim your free gift click this link",
    "winner winner click here to claim cash",
    "your bank account is blocked click this link",
    "send your bank details to get the lottery money",
    "free cash prize for you claim now",
    "urgent your account is blocked send your password",
]
normal = [
    "are you free for dinner tonight",
    "send me the report before the meeting",
    "can we move the meeting to tomorrow",
    "i will call you after the match",
    "did you watch the cricket match last night",
    "the pipeline failed please check the logs",
    "mom said dinner is ready",
    "thanks for your help on the report",
]
 
messages = spam + normal
labels = ["SPAM"] * len(spam) + ["NORMAL"] * len(normal)
 
counter = CountVectorizer()                 # turns each message into word counts
model = LogisticRegression()
model.fit(counter.fit_transform(messages), labels)    # <- THE LEARNING IS HERE
 
points = sorted(zip(model.coef_[0], counter.get_feature_names_out()), reverse=True)
print("Points the MACHINE gave to words (I typed none of these):")
for point, word in points[:6]:
    print(f"   {word:10} {point:+.2f}  towards SPAM")
for point, word in points[-4:]:
    print(f"   {word:10} {point:+.2f}  towards NORMAL")
 
message = input("\nType a message: ")
print("I think this is", model.predict(counter.transform([message]))[0])