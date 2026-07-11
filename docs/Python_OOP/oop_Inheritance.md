# OOP Inheritance

- Inheritance is a concept in object-oriented programming in which a class (child) inherits attributes and behaviors from another class (parent) without needing to implement them again.
- Inheritance is the ability of one class (child) to inherit another class (parent).
- Inheritance provides reusability of code and allows us to create complex relationships among objects.
- Inheritance means that the child class inherits all the accessible attributes and methods of the parent class.
- Inheritance enables child classes to specialize or extend the behavior of parent classes.
- Inheritance allows the child class to override methods of the parent class, enabling different behavior in the child class.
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

