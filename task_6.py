text = input()

words = text.split()

counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1

for key, value in counts.items():
    print((key, value), end=' ')



    