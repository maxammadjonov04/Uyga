contacts = {"Ali": "+998901112233","Vali": "+998909998877","Hasan": "+998938889900"
}
a = input()

for i, x in contacts.items():
    if a.lower() == i.lower():
        print(x)
        break
else:
    print("Topilmadi")