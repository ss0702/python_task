units = int(input("enter electricity units: "))

bill = 0 

if units > 0:                     # first 100 units
    if units <= 100:
        bill = units * 2

    
    elif units <= 200:           # next 100 units (101-200)
        bill = (100 * 2) + (units - 100) * 3


    elif units <= 500:           # next 300 units (201-500)
        bill = (100 * 2) + (100 * 3) + (units - 200) * 5


    else:
        bill = (100 * 2) + (100 * 3) + (300 * 5) + (units - 500) * 8     # above 500 units


    bill = bill + 50   #add fixed charge


    print(f"Total electricity bill for {units} units is: {bill}")


