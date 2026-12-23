"""
LAB 4: NEURAL NETWORK (the idea behind deep learning)

1. We load 1,797 real handwritten digits (0 to 9) with their answers.
2. Each picture is 8 x 8 = 64 pixels, and each pixel is a number.
3. We hide 25% of the pictures, to use later as an exam.
4. We build a small neural network with two hidden layers.
5. Its weights start as random numbers, so it is almost guessing.
6. In each round it sees the training pictures and adjusts its weights a little.
7. We repeat this for 30 rounds.
8. The exam score climbs from about 18% to about 97%.
9. It ends with 6,570 weights, and no human typed any of them.
10. Nobody told it to look for curves or lines. It used only the pixels.

REMEMBER: the machine finds the rule AND what to look at.
"""
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
 
digits = load_digits()      # 1,797 real handwritten digits, 8x8 pixels each
x_train, x_test, y_train, y_test = train_test_split(
    digits.data / 16, digits.target, test_size=0.25, random_state=0)
 
print("One picture, as you see it:\n")
picture = x_test[0].reshape(8, 8)
for row in picture:
    print("   " + "".join(" .:*#"[int(p * 4)] * 2 for p in row))
print("\nThe same picture, as the machine sees it (first 2 rows):")
print((picture[:2] * 16).astype(int))
 
model = MLPClassifier(hidden_layer_sizes=(64, 32), random_state=0, max_iter=1)
print("\nLearning = turning the knobs a little, again and again:")
for round_number in range(1, 31):
    model.partial_fit(x_train, y_train, classes=range(10))
    if round_number in (1, 5, 10, 20, 30):
        correct = model.score(x_test, y_test) * 100
        print(f"   after round {round_number:2}: {correct:.0f}% correct on pictures it never saw")
 
weights = sum(w.size for w in model.coefs_) + sum(b.size for b in model.intercepts_)
print(f"\nThis network has {weights:,} weights. The first 5 are just numbers:")
print("  ", model.coefs_[0][20][:5].round(3))
print(f"\nThe picture above: I say {model.predict(x_test[:1])[0]}, the real answer is {y_test[0]}")
 