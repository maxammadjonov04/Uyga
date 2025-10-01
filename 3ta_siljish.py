a=input(">>> ")
natija=""
for i in a:
    i=str(int(i)+3)
    if i >= "10":
        i=str(int(i)%10)
        natija+=i
    else:
        natija += str((int(i)+3))
    
print(natija)