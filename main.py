import random
 
listwords = [
    "Nebula", "Glitch", "Syntax", "Quantum", "Cipher",
    "Echo", "Vector", "Pixel", "Binary", "Flicker",
    "Zenith", "Vortex", "Logic", "Matrix", "Beacon"
]

random.shuffle(listwords)
counter_correct = 0
counter_wrong = 0

for word in listwords:
    print(f"Type this word: {word}")
    user_input = input("Type: ")
    if user_input == word:
        print("Correct!")
        counter_correct += 1
    else:
        print("Incorrect...")
        counter_wrong += 1

print(f"Correct: {counter_correct} | Incorrect: {counter_wrong}")
print(f"Accuracy: {(counter_correct/15)*100}%")