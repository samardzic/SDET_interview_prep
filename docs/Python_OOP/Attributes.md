# Attributes


### Access Modifiers

- Access Modifiers are simbols in the naming of the attributes
- This neming simbols are defining attributes behaviour and accesability.

<br/>

- A Class in Python has three types of access modifiers:
    - Public Access Modifier
    - Protected Access Modifier
    - Private Access Modifier




- All members in a Python class are public by default. Any member can be accessed from outside the class environment.


## Public Attributes and Public Access Modifier


- Public attributes are accessible from outside the class. The object of the same class is required to invoke a public method. This arrangement of private instance variables and public methods ensures the principle of data encapsulation.

 


## Private Attributes
 
- Sometimes we need to prevent the subclass from accessing certain attributes.
- We can do this by prefixing the attribute name with double underscores _```__some_attribute```_. 
- Subclasses can not access these attributes and these attributes are called _```Private Attributes```_.

```
class Person:
    __name = "John" # Private attribute

class Employee(Person):
    def get_name(self):
        return self.__name

emp = Employee()

print(emp.get_name())

>>> AttributeError: ‘Employee’ object has no attribute ‘_Employee__name’
```  



<br/><br/>

## Class Attributes

- class attributes are class variables that are inherited by every object of a class. 
- The value of class attributes remain the same for every new object.
- _```Class attributes```_ are defined outside the _```__init__()```_ function. 

```
class Student:
    school = "freeCodeCamp.org"
    
    def __init__(self, name, course):
        self.name = name
        self.course = course
    
Student1 = Student("Jane", "JavaScript")
Student2 = Student("John", "Python")

print(Student1.name) # Jane
print(Student2.name) # John

```

<br/><br/>

## Instance Attributes

- Instance attributes are defined at Class constructor level - _```__init__()```_ function.
- Instance attributes are variables that allow us to define different values for each object of a class.

```
class Student:
    school = "freeCodeCamp.org"
    
    def __init__(self, name, course):
        self.name = name
        self.course = course
    
Student1 = Student("Jane", "JavaScript")
Student2 = Student("John", "Python")

print(Student1.name) # Jane
print(Student2.name) # John
```


<br/><br/>

