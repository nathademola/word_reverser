print("=== WORD REVERSER (EACH WORD) ===")

sentence = input("Enter a sentence: ")

if sentence == "":
    print("You didn't enter anything!")
else:
    words = sentence.split()
    reversed_words = []

    for word in words:
        reversed_word = ""

        for letter in word:
            reversed_word = letter + reversed_word

        reversed_words.append(reversed_word)

    final_sentence = " ".join(reversed_words)
    print("Reversed result:", final_sentence)