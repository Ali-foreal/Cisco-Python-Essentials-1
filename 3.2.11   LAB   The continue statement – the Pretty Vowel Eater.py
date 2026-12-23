word = input("your word: ")

word = word.upper()

unacceptible = ["I", "O", "U", "E", "A"]


for i in word:
    if i in unacceptible :
        continue
    
    print(i, end="")
