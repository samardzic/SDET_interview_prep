# Classes in Python

## Class

-  _```Class```_ is a building block of Object Oriented Programs. 
- _```Class```_ is a user-defined data type that contains the data members and member functions that operate on the data members.
-  _```Class```_ is a blueprint/template for how something should be defined.
- _```Class```_(parent) is a blueprint for the **objects**(child) (new **instance** of the **Class**).
- It doesn't actually contain any data.
- Class names are written in CapitalizedWords notation by convention.
- Every element in a Python program is an object of a class.
- A number, string, list, dictionary, etc., used in a program is an object of a corresponding built-in class
- **```Class attributes```** are the variables defined directly in the class that are shared by all objects of the class
- Class attributes can be accessed using the class name as well as using the objects.

```
class Student:
    schoolName = 'XYZ School'


# Direct access to Class attributes
print(Student.schoolName)

# Access to Class attributes through Class object
std = Student()
print(std.schoolName)
```

```
# Class defined without any members
class Student:
    pass
```

<br/>


## Class Objects

- Class objects support two kinds of operations: 
	- ```attribute references``` and 
	- ```instantiation```.


### Class object Attribute references
- Attribute references use the standard syntax used for all attribute references in Python: ```obj.name```. 
Valid attribute names are all the names that were in the class's namespace when the class object was created. 
So, if the class definition looked like this:

```
class MyClass:
    """A simple example class"""
    i = 12345

    def f(self):
        return 'hello world'
```

- `MyClass.i and MyClass.f ` are valid attribute references, returning an integer and a function object

- `__doc__` is also a valid attribute, returning the docstring belonging to the class: "A simple example class".


### Class object instantiation

Class instantiation uses function notation. 
Just pretend that the class object is a parameterless function that returns a new instance of the class. 
For example (assuming the above class)
` x = MyClass()` creates a new instance of the class and assigns this object to the local variable x.

The instantiation operation ("calling" a class object) creates an empty object. 


<br/>




## Class Instantiation (creation of Class instance)

- Instance is an object that is built from a class and contains real data.
- In this case all the methods, including ```__init__```, have the first parameter as _```self```_
- The PASS keyword. pass is often used as a placeholder indicating where code will eventually go.
- It allows you to run this code without Python throwing an error.
  
<br/>

```
class Dog:
 pass

# Call the class to construct an object
Dog()
```

```
# Creating a class named Scaler
class Scaler:
  a = 10
  b = 25
  c = 50

# Creating an Class object named "obj1"
obj1 = Scaler()

# Accessing the class properties(attributes)
print(obj1.a)
print(obj1.b)

# Creating an Class object named "obj2"
obj2 = Scaler()

# Accessing the class properties(attributes)
print(obj2.c)
```
<br/>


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

    # __init__() runs the process of instance (Class object)initialization
    # Its first argument, self, holds the new Class instance that results from calling .__new__().
    # The rest of the arguments to .__init__() are normally used to initialize instance attributes.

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
