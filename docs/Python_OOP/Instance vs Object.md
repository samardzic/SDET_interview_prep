## Instance vs Object


## First explenation

- Instance:  <br/> 
    instance means just creating a reference(copy) of the parent Class. <br/> 
    The term "instance" really describes a relationship with the ```Class``` not a thing.
- Object: means that actual memory location is associated with the object (is a run-time entity of the class) by using the new operator.

In simple words, Instance refers to the copy of the ```Class``` at a particular time whereas object refers to the memory address of the ```Class```.

---------------

```
    # class definition
    class Student:
        name = ""

    # creating object
    student1 = Student()
    student1.name = "Rahul";

    print("student1.name: " + student1.name);
```


## Second explenation

Programming languages are modeled in terms of types and values. 

- Data members and methods of a class cannot be used directly. We need to create an object of the class to use them. In simple terms, they are the actual world entities that have a state and behavior.

- At the theoretical level, a value is a representation for some quantum of information.
Type is a set of values. 

- When we say value X is an instance of type Y, we are simply saying that X is a member of the set of values that is the type Y.

- So that's what the term "instance" really means: it describes a relationship not a thing.

- The type system of the Java programming language supports two kinds of types, primitive types and reference types. 

- The reference types are further divided into the classes and array types. A Java object is an instance of a reference type.


---------

## Third explenation

A class is a blueprint that is needed to make an object(= instance).

- The difference between an object and an instance is, an object is a thing and an instance is a relation.

- In other words, instance describes the relation of an object to the class that the object was made from.

------------

### Four-th explenation

Class is Data Type,You use this type to create object.

 - Instance is Logical 
 - object is Physical (occupies some memory).
 - Instance refers to Reference of an object.
 - Object is actually pointing to memory address of that instance.
 - We can create an instance for abstract class as well as for interface, but we cannot create an
 object for those.
 - Object is instance of class and instance means representative of class i.e object.
 - You can’t pass instance over the layers but you can pass the object over the layers
 - You can’t store an instance but you can store an object
 - A single object can have more than one instance.
 - Instance will have the both class definition and the object definition where as in object it will have only the object definition.

Syntax of Object:
```
Classname var=new Classname();
```

But for instance creation it returns only a pointer refering to an object, syntax is :
```
Classname varname;
```