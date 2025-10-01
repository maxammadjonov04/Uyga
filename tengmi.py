son=int(input("Nechta soz kiritasiz: "))
for i in range(son):
    a="".join(sorted(input(">>> "))).lower()
    b="".join(sorted(input(">>> "))).lower()
    if a==b:
        print(True)
    else:
        print(False)