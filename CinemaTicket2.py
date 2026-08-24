age = int(input("Age: "))
day = input("Day type (weekday/weekend): ")

if age < 5:
    price = 0
elif age <= 12:
    if day == "weekday":
        price = 1500
    elif day == "weekend":
        price = 2000
elif age <= 59:
    if day == "weekday":
        price = 2500
    elif day == "weekend":
        price = 3500
else:
    if day == "weekday":
        price = 3500
    elif day == "weekend":
        price = 1800
print(f"Price: {price}")