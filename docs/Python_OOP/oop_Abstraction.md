# OOP Abstraction

- Inheritance,
- Encapsulation 
- Polymorphism 
- Abstraction.

## Definition and Summary

1. First definition
    - Hiding the complexity of implementation details and showing only the essential features or behaviors that are necessary for the user. 
    - So when you call the function you don't have to understand exactly what it is doing.
    - Abstraction focuses on defining what an object does rather than how it does it. 
    - It simplifies complex systems by reducing them to essential characteristics. 
    - You can create a reusable, simple to understand, and easily changeable 
    - Abstraction means displaying only essential information and hiding the details. 
    - Data abstraction refers to providing only essential information about the data to the outside world, hiding the background details or implementation.

<br/>

!["OOP Encapsulation"](.//00_media//oop_abstraction.png)



### Abstraction Implementation

Abstraction is implemented through:

- Interfaces 
- abstract classes (abstract keyword)

<br/>



### Abstraction in general

1. Objects are the building blocks of Object-Oriented Programming. 
    - An object contains properties and methods. 
    - We can hide them from the outer world through access modifiers. 
    - We can provide access only for required functions and properties to the other programs. 
    - This is the general procedure to implement abstraction in OOPS.

<br/>

2. There are two types of abstraction:
    - Data Abstraction
    - Process Abstraction
<br/>




### Data Abstraction

- When the object data is not visible to the outer world, it creates data abstraction. 
- If needed, access to the Objects’ data is provided through some methods.



### Process Abstraction

- We don’t need to provide details about all the functions of an object. 
- When we hide the internal implementation of the different functions involved in a user operation, it creates process abstraction.



## Abstract Classes

- By default, Python does not provide abstract classes.
- Python comes with a module that provides the base for defining Abstract Base classes, named ABC.
- ABC works by decorating methods of the base class as abstract and then registering concrete classes as implementations of the abstract base.
- A method becomes abstract when decorated with the keyword _```@abstractmethod```_


[Abstract Classes in Python](https://www.geeksforgeeks.org/abstract-classes-in-python/)