# Python General

<br/>

## Class

- A _```Class```_ is a blueprint/template for how something should be defined.
- Its a blueprint for the **objects** (new **instance** of the **Class**).
- It doesn't actually contain any data.
- Class names are written in CapitalizedWords notation by convention.
- Every element in a Python program is an object of a class.
- A number, string, list, dictionary, etc., used in a program is an object of a corresponding built-in class
- **```Class attributes```** are the variables defined directly in the class that are shared by all objects of the class
- Class attributes can be accessed using the class name as well as using the objects.

```
class Student:
    schoolName = 'XYZ School'


// Direct access to Class attributes
print(Student.schoolName)

// Access to Class attributes through Class object
std = Student()
print(std.schoolName)
```

```
# Class defined without any members
class Student:
    pass
```

<br/>

## Class Instantiation (creation of Class instance)

- Instance is an object that is built from a class and contains real data.
- In this case all the methods, including ```__init__```, have the first parameter as _```self```_
- The PASS keyword. pass is often used as a placeholder indicating where code will eventually go.
- It allows you to run this code without Python throwing an error.

```
class Dog:
 pass

// Call the class to construct an object
Dog()
```

```
// Creating a class named Scaler
class Scaler:
  a = 10
  b = 25
  c = 50

// Creating an Class object named "obj1"
obj1 = Scaler()

// Accessing the class properties(attributes)
print(obj1.a)
print(obj1.b)

//Creating an Class object named "obj2"
obj2 = Scaler()

// Accessing the class properties(attributes)
print(obj2.c)
```

#### Accessing Class Object's functions

```
# Creating a class named Scaler
class Scaler:
  def __init__(self, name, age, hobby):
    self.name = name
    self.age = age
    self.hobby= hobby

  def new(self):
    print("Hey my name is " + self.name + ". I Love " + self.hobby)

obj2 = Scaler("Vikram", 24, "coding")
obj2.new()

>>> Hey my name is Vikram. I Love coding
```

You trigger Pythons instantiation process whenever you call a Python class to create a new instance.
This process runs through two separate steps, which you can describe as follows:

1. **Create a new instance of the target class**
   
   - To run the first step, Python classes have a special method called _```.__new__()```_, which is responsible for creating and returning a new empty object.

2. **Initialize the new instance with an appropriate initial state**
   
   - Then in second step another special method, _```.__init__()```_, takes the resulting object, along with the class constructors arguments.
   - The _```.__init__()```_ method takes the new object as its first argument, self. Then it sets any required instance attribute to a valid state using the arguments that the class constructor passed to it.
- In short, Python's instantiation process starts with a call to the class constructor, which triggers the instance creator, _```.__new__()```_, to create a new empty object.
  The process continues with the instance initializer, ._```__init__()```_, which takes the constructors arguments to initialize the newly created object.

- The _```Class```_ object shares all the _behavior_ and _attributes_ of the _```Class```_, such as the _variables_ and _values_ present in the class.

- Also, the _```object```_ inherits the _functions_ mentioned in the class, along with the _class's behavior_.

<br/>

## Class Initialization

- Every time a new _```Class```_ object is created, ```.__init__()``` sets the initial state of the object by assigning the values of the object's properties.
- Instance initializer, _```__init__()```_,takes the constructor's arguments to initialize the newly created object.
- That is, ```.__init__()``` initializes each new instance of the class.
- Use the _```__init__()```_ method to initialize the object's attributes

<br/>

## INIT method

- The properties that all _```Class```_ objects must have are defined in a method called ```.__init__()```
- Every time a new _```Class```_ object is created, ```.__init__()``` sets the initial state of the object by assigning the values of the object's properties.
- That is, ```.__init__()``` initializes each new instance of the class.
- Python will automatically call the _```__init__()```_ method immediately after creating a new object.
- Use the _```__init__()```_ method to initialize the object's attributes
- The _```__init__()```_ doesn't create an object but is automatically called after the object is created.
- _```__init__()```_ should return None.
- However, you don't need to return None explicitly, because methods and functions without an explicit return statement just return None implicitly in Python  
- Additionally, keep in mind that _```__init__()```_ must not explicitly _```return```_ anything different from _```None```_, or you'll get a _```TypeError exception```_:

```
class Rectangle:
    """__init__() runs the process of instance (Class object)initialization
    Its first argument, self, holds the new Class instance that results from calling .__new__().
    The rest of the arguments to .__init__() are normally used to initialize instance attributes. """

    def __init__(self, width, height):
        self.width = width
        self.height = height
```

- In _```__init__()```_ we can also run any transformation over the input arguments to properly initialize the instance attributes.
- We can validate the supplied _```width```_ and _```height```_ and make sure that they're correct before initializing the corresponding attributes

```
class Rectangle:

    def __init__(self, width, height):
     if not (isinstance(width, (int, float)) and width > 0):
            raise ValueError(f"positive width expected, got {width}")
        self.width = width
        if not (isinstance(height, (int, float)) and height > 0):
         raise ValueError(f"positive height expected, got {height}")
        self.height = height

rectangle = Rectangle(-21, 42)

Traceback (most recent call last):
ValueError: positive width expected, got -21
```

<br/>

## SELF

- In object-oriented programming, whenever we define methods for a class, we use _```self```_ as the first parameter in each case.

- The ```self``` parameter is a reference to the current instance of the _```Class```_

- It is used to access variables that belongs to the _```Class```_

- Self is a convention and not a Python keyword.

- The first argument which is passed in the function of the Class must be the object itself.

- So it's conventionally called _```self```_, passed as the first argument, followed by the subsequent arguments (such as age, hobby, etc.).

- The _```self```_ refers to the current instance of the class.  

```
class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"I am a cat. My name is {self.name}. I am {self.age} years old.")

    def make_sound(self):
        print("Meow")
```

We know that class is a blueprint for the objects.
This blueprint can be used to create multiple numbers of objects.
Let's create two different objects from the above class.

```
cat1 = Cat('Andy', 2)
cat2 = Cat('Phoebe', 3)
```

The _```self```_ keyword is used to represent an **instance** (**object**) of the given _```Class```_.
In this case, the two _```Cat```_ objects _```cat1```_ and _```cat2```_ have their own name and age attributes.

If there was no _```self```_ argument, the same _```Class```_ couldn't hold the information for both these objects.
However, since the _```Class```_ is just a blueprint, _```self```_ allows access to the attributes and methods of each object in python.

This allows each object to have its own attributes and methods.
Thus, even long before creating these objects, we reference the objects as self while defining the class.

<br/>

## Constructor

- _```__init__()```_ is similar to _```Construstors```_ for the _```Class```_, as in other programming languages(C++, Java)
- The _```__init__()```_ doesn't create an object but is automatically called after the object is created.
- Constructors are used for initializing the object's state.
- The task of constructors is to initialize (assign values) to the data members of the class when an object of the class is created.
- Like methods, a constructor also contains a collection of statements(i.e. instructions) that are executed at the time of Object creation.
- It is run as soon as an object of a class is instantiated.
- The method is useful to do any initialization you want to do with your object.
- Creating and initializing objects of a given class is often referred to as object construction or instantiation.
- The tool responsible for running this instantiation process is commonly known as a class constructor.
- When you call a class (SomeClass()) you're calling the class constructor, which creates, initializes, and returns a new object by triggering Python's internal instantiation process.

```
class Student:

 // constructor method
    def __init__(self):
        print('Constructor invoked')

s1 = Student()
Result: Constructor invoked

s2 = Student()
Result: Constructor invoked
```

<br/>

## Super

- The Python _```super()```_ function returns objects represented in the parent’s class
- Python _```super()```_ returns a temporary object of the **superclass** that then allows you to call that **superclass's** methods.

```
class Emp():
    def __init__(self, id, name, Add):
        self.id = id
        self.name = name
        self.Add = Add

# Class freelancer inherits EMP
class Freelance(Emp):
    def __init__(self, id, name, Add, Emails):
        super().__init__(id, name, Add)
        self.Emails = Emails

Emp_1 = Freelance(103, "Suraj kr gupta", "Noida" , "KKK@gmails")
print('The ID is:', Emp_1.id)
print('The Name is:', Emp_1.name)
print('The Address is:', Emp_1.Add)
print('The Emails is:', Emp_1.Emails)
```

```
// Python program to demonstrate super function
class Animals:
    // Initializing constructor
    def __init__(self):
        self.legs = 4
        self.domestic = True
        self.tail = True
        self.mammals = True

    def isMammal(self):
        if self.mammals:
            print("It is a mammal.")

    def isDomestic(self):
        if self.domestic:
            print("It is a domestic animal.")

class Dogs(Animals):
    def __init__(self):
        super().__init__()

    def isMammal(self):
        super().isMammal()

class Horses(Animals):
    def __init__(self):
        super().__init__()

    def hasTailandLegs(self):
        if self.tail and self.legs == 4:
            print("Has legs and tail")

// Driver code
Tom = Dogs()
Tom.isMammal()
Bruno = Horses()
Bruno.hasTailandLegs()

// Output:
// It is a mammal.
// Has legs and tail
```

<br/>

## CLS

- something

<br/>

## Inheritance

- Inheritance is a concept in object-oriented programming in which a class inherits attributes and behaviors from another class without needing to implement them again.
- Inheritance is the ability of one class to inherit another class.
- Inheritance provides reusability of code and allows us to create complex relationships among objects.
- The class which got inherited is called a _```parent class```_ or _```superclass```_ or _```base class```_.
- The class which inherited the parent class is called a _```child class```_ or _```subclass```_ or _```derived class```_ or _```extended class```_.


```
class ParentClass:
    string_output = "Printout from the Parent Class"

    def display(self):
        return self.string_output


class ChildClass(ParentClass):
    pass


child = ChildClass()

print(child.display())
```

<br/>

### __init__() Inheritance

 - The _```child's __init__()```_ function overrides the inheritance of the _```parent's __init__()```_ function.
- To keep the inheritance of the **parent's** _```__init__()```_ function, add a call to the **parent's** _```__init__()```_ function

```
class Student(Person):
  def __init__(self, fname, lname):
    Person.__init__(self, fname, lname) 
```
  
- Python also has a _```super()```_ function that will make the _```child class```_ inherit all the methods and properties from its parent.
<br/>

```
class Student(Person):
  def __init__(self, fname, lname):
    super().__init__(fname, lname) 
```


<br/>

### 1. Single Inheritance in Python

- When one child class inherits only one parent class, it is called single inheritance. It is the most basic type of inheritance.

```
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age


class Professor(Person):

    def isProfessor(self):
        return f"{self.name} is a Professor"

someone = Professor("John", 30)

print(someone.isProfessor())

>>> John is a Professor
```  

<br/>

### 2. Multiple Inheritance in Python

- When one child class inherits two or more parent classes, it is called Multiple Inheritance.
- In the bellow code example, _```SubClass```_ has inherited both _```SuperClass1 and SuperClass2```_.

```
class SuperClass1:
    num1 = 3


class SuperClass2:
    num2 = 5


class SubClass( SuperClass1, SuperClass2):
    def addition(self):
        return self.num1 + self.num2

obj = SubClass()
print(obj.addition())
```

<br/><br/>

## Attributes


### Private Attributes

- Subclass can access all attributes of its parent class. 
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

### Class Attributes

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

### Instance Attributes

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




## Decorators in Python

- Decorator is a design pattern that adds additional responsibilities to an object dynamically
- Decorator adds additional responsibilities/functionalities to a function dynamically without modifying a function
- Decorator is a function that takes another function and extends the behavior of that function without explicitly modifying it.
- Decorator in Python is a function that receives another function as an argument.


























<br/><br/>

### Class Properties

- Property in the _```Class```_ is defined using the _```property()```_ function.
- The _```property()```_ method in Python provides an interface to instance attributes
- It encapsulates instance attributes and provides a property
- The _```property()```_ method takes the _```get, set and delete```_ methods as arguments and returns an object of the _```property Class```_
- It is recommended to use the _```property decorator```_ instead of the _```property()```_ method.

```
class Student:
    def __init__(self):
        self.__name=''
    def setname(self, name):
        print('setname() called')
        self.__name=name
    def getname(self):
        print('getname() called')
        return self.__name
    name=property(getname, setname)
```

#### Property Parameters:

- fget: (Optional) Function for getting the attribute value. Default value is none.
- fset: (Optional) Function for setting the attribute value. Default value is none.
- fdel: (Optional) Function for deleting the attribute value. Default value is none.
- doc: (Optional) A string that contains the documentation. Default value is none.


<br/>

#### Property Return Value:

- Returns the property attribute from the given
	- getter, 
	- setter, 
	- deleter.




<br/><br/>

### Property Decorator @property

- The _```@property```_ decorator is a built-in decorator in Python for the _```property()```_ function. 
- Use _```@property```_ decorator on any method in the class to use the method as a property.

You can use the following three decorators to define a property:

- _```@property```_: Declares the method as a property.
- _```@<property-name>.setter```_: Specifies the setter method for a property that sets the value to a property.
- _```@<property-name>.deleter:```_ Specifies the delete method as a property that deletes a property.


### Declare a Property


<br/><br/>

## Metaclasses

- something

<br/>

## PS

Get-ExecutionPolicy -List
Set-ExecutionPolicy -Scope LocalMachine -ExecutionPolicy Unrestricted
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
Set-Executionpolicy unrestricted
unblock-file --path .\activate

<br/>

## FooBar

- The terms foobar, foo, bar, baz, and others are used as metasyntactic variables and placeholder names in computer programming or computer-related documentation.
- They have been used to name entities such as variables, functions, and commands whose exact identity is unimportant and serve only to demonstrate a concept.
- It is possible that foobar is a playful allusion to the World War II-era military slang FUBAR (Fucked Up Beyond All Repair)



## Lambda Functions