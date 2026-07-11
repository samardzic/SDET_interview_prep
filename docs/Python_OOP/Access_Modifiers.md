# Access Modifiers

-  This concept of private instance variables and public methods ensures the principle of data encapsulation.
- All members/attributes in a Python class are public by default. All public members/attributes can be accessed from outside the class environment.
- Access Modifiers are ***underscores "_" *** simbols in the naming of class members
- This nameing simbols are defining members/attributes behaviour and accesability.

<br/>

- A Class in Python has three types of access modifiers:
    - Public Access Modifier (no underscores: ```attributr_name```)
    - Protected Access Modifier (single underscore: ```_attribute_name```)
    - Private Access Modifier (double underscore: ```__attrinute_name```)




## Public Access Modifier


- Public attributes are accessible from outside the class. 
- The object of the same class is required to invoke a public method. 
- This arrangement of private instance variables and public methods ensures the principle of data encapsulation.

```
    class Teacher:
        def __init__(self, name, salary):
            self.name = name
            self.salary = salary


    teacher = Teacher("Simon", 12500)
    print(teacher.name)

    # Output
    Simon
```
<br/>


## Private Access Modifier

- A ```double underscore "__"``` makes the variable private as well as secure. 
- Attributes of the class which is declared private are accessible within the class. 
- It is not possible to access them outside the class because it will throw an error.

```
    class Student:
        __schoolName = 'XYZ School' # private class attribute

        def __init__(self, name, age):
            self.__name=name  # private instance attribute
            self.__salary=age # private instance attribute
        def __display(self):  # private method
            print('This is private method.')

    std = Student("Bill", 25)
    print(std.__schoolName) #AttributeError
    print(std.__name)   #AttributeError
    print(std.__display())  #AttributeError

    # Output
    AttributeError: 'Student' object has no attribute '__name'
```
 
<br/>



## Protected Access Modifier

- The attributes of the class is declared protected by adding a ```single underscore "_" ```.
- This prevents it from being access. 
- The protected attributes of the class can be accessed by other members within the class.
- Also, thay can be accessible to the class derived from it. 



<br/>


## Overall example


```
class Teacher:
    public_attribute = None
    _protected_attribute = None
    __private_attribute = None

    def __init__(self, public_attribute, protected_attribute, private_attribute):
        self.public_attribute = public_attribute
        self._protected_attribute = protected_attribute
        self.__private_attribute = private_attribute

    def dispPublicMembers(self):
        print("This is public member: ", self.public_attribute)

    def _dispProtectedMembers(self):
        print("This is protected member: ", self._protected_attribute)

    def __dispPrivateMembers(self):
        print("This is private member: ", self.__private_attribute)

    def accessPrivateMembers(self):
        self.__dispPrivateMembers()


tech = Teacher(1, 2, 3)
print(tech.public_attribute)


class Child(Teacher):
    def __init__(self, public_attribute, protected_attribute, private_attribute):
        Teacher.__init__(self, public_attribute, protected_attribute, private_attribute)

    def accessProtectedMembers(self):
        self._dispProtectedMembers()


# Attributes/Members accessible to the class derived from Teacher class
obj1 = Child("Hello", "Simon", 100000)
obj1.dispPublicMembers()
obj1.accessProtectedMembers()
obj1.accessPrivateMembers()
```




