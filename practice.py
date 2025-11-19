text = "  Python3, Java8, C++, Go!  "
text = text.strip()
text = text.replace(",", " ")
words = text.split()
valid_words = [word for word in words if word.isalpha()]
result = ", ".join(valid_words)
print(result)
