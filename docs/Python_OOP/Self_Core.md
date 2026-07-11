# SELF in details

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


## Self Core functionality explained

- [Explain Source](https://www.youtube.com/watch?v=oaiQ5hYKHTE)


<br/>

```

class Employee:

    def set_salary(self, value):
        self.salary = value


e = Employee()

e.set_salary(2000)
print(e.salary)

```

<br/>


- In class ```set_salary``` method has 2 parameters
  When calling ```e.set_salary(2000)``` we are passing 1 argument


<br/>
<br/>

![Self Core](00_media/self_core_01.png)
![Self Core](00_media/self_core_03.png)
![Self Core](00_media/self_core_04.png)
![Self Core](00_media/self_core_05.png)
![Self Core](00_media/self_core_06.png)





