beatles = []

beatles.append("John Lennon")
beatles.append("Paul McCartney")
beatles.append("George Harrison")

print(beatles)

new_members = ["Sutcliffe", "Pete Best"]

for i in new_members:
    beatles.append(i)
    
print(beatles)

del beatles[-1]
del beatles[-2]

print(beatles)

beatles.insert(0, "Ringo Starr")

print(beatles)