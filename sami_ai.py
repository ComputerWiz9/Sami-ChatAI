import random
import json
import os

print("\n=== SamiAI - Mini Learning AI ===\n")
print("Type 'exit' to quit.\n")

memory_file = "ai_memory.json"

memory = {}

if os.path.exists(memory_file):
    with open(memory_file, "r") as f:
        memory = json.load(f)

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        break

    words = user_input.split()

    if len(words) == 0:
        continue

    if "sad" in words or "upset:" in words:
        print("SamiAI: I'm sorry you feel that way. Maybe some pizza will help?")
        continue

    if "happy" in words or "great" in words:
        print("SamiAI: That's lovely to hear!")
        continue

    if "tired" in words:
        print("SamiAI: Sounds like you need some coffee")
        continue

    for i in range(len(words) - 1):
        word = words[i]
        next_word = words[i + 1]

        if word not in memory:
            memory[word] = []

        memory[word].append(next_word)

    start_word = random.choice(words)

    if start_word in memory:
        sentence = [start_word]
        current_word = start_word

        for _ in range(5):
            if current_word in memory:
                next_word = random.choice(memory[current_word])
                sentence.append(next_word)
                current_word = next_word
            else:
                break

        print("SamiAI:", " ".join(sentence))
    else:
        responses = [
            "Interesting. Tell me more.",
            "I am learning new things",
            "Humans are fascinating",
            "That is some good information",
            "Processing human logic...",
            "I think I need coffee for this conversation",
            "Try laughing more",
            "That wasn't as joke",
            "Number, Numbers, Numbers, Numbers",
        ]
        print("SamiAI:", random.choice(responses))

with open(memory_file, "w") as f:
    json.dump(memory, f)

print("\nAI memory saved. Goodbye.\n")