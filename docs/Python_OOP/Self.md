# SELF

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

