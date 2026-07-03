import string
sentence_without = []
sentence = input("please a sentence: ")
for letters in sentence:
    if letters not in string.punctuation:
        sentence_without.append(letters)
    else:
        pass
print("".join(sentence_without))
