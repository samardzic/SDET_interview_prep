def name():
    try:
        return str(input("\nWhat is your name: " ))
    except ValueError:
        raise TypeError("\nAGE must be an String")

def age():
    try:
        return int(input("How old are you: "))
    except ValueError:
        raise TypeError("AGE must be an integer")


year = str( ( 2020 - age() ) + 100 )
print( name() + " will be 100 years old in the year " + year )



# name = input( "What is your name: " )
# age = int( input( "How old are you: " ) )
# year = str( ( 2020 - age ) + 100 )
# print( name + " will be 100 years old in the year " + year )