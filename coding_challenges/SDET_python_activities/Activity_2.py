def odd_number():
    try:        
        return int(input("Enter a number: "))
    except ValueError:
        raise TypeError("\nInput must be of an Integer type")

number = odd_number()
if (number % 2) > 0:
    print(f"{number} is an odd number.")
else:
    print(f"{number} is an even number.")


# num = int(input("Enter a number: "))
# mod = num % 2
# if mod > 0:
#     print("You picked an odd number.")
# else:
#     print("You picked an even number.")