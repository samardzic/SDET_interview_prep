# Class Constructors


## Class Constructor in general

- _```__init__()```_ is similar to _```Construstors```_ for the _```Class```_, as in other programming languages (C++, Java)
- The _```__init__()```_ doesn't create an object but is automatically called after the object is created.
- Constructors are used for initializing the object's state.
- The task of constructors is to initialize (assign values) to the data members of the class when an object of the class is created.
- Like methods, a constructor also contains a collection of statements(i.e. instructions) that are executed at the time of Object creation.
- It is run as soon as an object of a class is instantiated.
- The method is useful to do any initialization you want to do with your object.
- Creating (_```__new__```_) and initializing (_```__init__```_) objects of a given class is often referred to as object construction or instantiation.
- The tool responsible for running this instantiation process is commonly known as a class constructor.
- When you call a class _```SomeClass()```_ you're calling the class constructor, which creates, initializes, and returns a new object by triggering Python's internal instantiation process.

```
class Student:

    # constructor method
    def __init__(self):
        print('Constructor invoked')

s1 = Student()
>>> Result: Constructor invoked

s2 = Student()
>>> Result: Constructor invoked
```

<br/>



## Class Constructors low-level

Python _```__new__```_ and _```__init__```_:
 

- Instance creator: _```.__new__()```_ creates a new empty Class object. The process continues with the 
- Instance initializer: _```.__init__()```_ takes the constructor’s arguments to initialize the newly created object.

------------



1. ```__new__``` is for Class object creation
2.  ```__init__``` is for Class object initialization
    - initialize (assign values) to the data members of the class when an object of the class is created.
3. ```__new__``` is invoked before ```__init__```.  ```__new__``` returns a new Class instance and ```__init__``` invoked afterwards to initialize inner state.
4. ```__new__``` is good for immutable object as they cannot be changed once they are assigned. So we can return new instance which has new state.
5. We can use ```__new__``` and ```__init__``` for both mutable object as its inner state can be changed.


# point.py


```
class Point:

    def __new__(cls, *args, **kwargs):
        print("1. Create a new instance of Point.")
        return super().__new__(cls)

    def __init__(self, x, y):
        print("2. Initialize the new instance of Point.")
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"{type(self).__name__}(x={self.x}, y={self.y})"
```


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
    # Its first argument, self, holds the new Class instance that results from 
    # calling .__new__().
    # The rest of the arguments to .__init__() are normally used to initialize 
    # instance attributes.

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



## Class Constructor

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


## Types of Constructor in Python

We have three types of constructors in Python: 

1. Non-Parameterized
2. Parameterized
3. Default Constructors


### Non-Parameterized Constructor in python

- Constructors with no parameters other than ```self``` are called Non-Parameterized Constructors. 
- The values of attributes inside the non-parameterized constructors are defined when creating the class and can not be modified while instantiating.


```
class Dress:

   def __init__(self):
       self.cloth = "Cotton"
       self.type = "T-Shirt"

   def get_details(self):
       return f"Cloth = {self.cloth}\nType = {self.type}"

t_shirt = Dress()
print(t_shirt.get_details())


Output:
    Cloth = Cotton
    Type = T-Shirt

```

In the above code example, ```__init__()``` method doesn’t take any other arguments except ```self```. 


### Parameterized Constructor in Python

- Constructors with at least two parameters including self are called Parameterized Constructors. 
- The arguments for the parameters should be passed while creating the object. 
- The values of attributes inside these constructors can be modified while instantiating with the help of parameters. 
- Since the attributes can be modified, each object can have different values and be unique.

```
class Dress:

   def __init__(self, cloth, type, quantity=5):
       self.cloth = cloth
       self.type = type
       self.quantity = quantity

   def get_details(self):
       return f"{self.quantity} {self.cloth} {self.type}(s)"

shirt = Dress("silk", "shirt", 20)
t_shirt = Dress("cotton", "t-shirt")
print(shirt.get_details())
print(t_shirt.get_details())


Output
    20 silk shirt(s)
    5 cotton t-shirt(s)
```

In the above code example, ```__init__()``` method takes multiple parameters and because of this, the objects shirt and t_shirt both have different values.


### Default Constructor in Python

- A constructor is a necessary tool for object creation. 
- If we don’t define a constructor, then Python creates a non-parameterized constructor with an empty body. 
- This constructor is called Default Constructor.
- Although we haven’t created a constructor in the above code example, Python still initialized the object shirt by creating an empty constructor.


```
class Dress:

   cloth = "silk"
   type = "shirt"

   def details(self):
       return f"A {self.cloth} {self.type}"

shirt = Dress()
print(shirt.details())


Output
    A silk shirt
```