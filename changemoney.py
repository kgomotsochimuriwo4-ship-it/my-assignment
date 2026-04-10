currency = input("Enter currency (usd, zwg, pound): ")
amount = float(input("Enter amount: "))

if currency == "usd":
    print("ZWG:", amount * 13.5)

elif currency == "zwg":
    print("ZWG:", amount * 0.75)

elif currency == "pound":
    print("ZWG:", amount * 17)

else:
    print("Invalid currency")