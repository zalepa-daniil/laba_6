text = input()
l=text.lower()
words = l.split()
counts = {}

for word in words:
    print(counts.get(word, 0), end=' ')

    counts[word] = counts.get(word, 0) + 1


