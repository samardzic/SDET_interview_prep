# OOP Encapsulation

- Python fundamental concepts in OOP that we need to understand:

	- Inheritance
	- Encapsulation
	- Polymorphism
	- Abstraction

## Definition

1. First definition
	- Bundling data (attributes) and methods (functions) that operate on the data into a single unit, known as a class. 
	This is achieved by making attributes private and providing controlled access through methods.
	- Encapsulation allows control over how the internal state of an object is accessed or modified. 
	This is done by using getter and setter methods to interact with private attributes, ensuring that changes follow defined rules.
	- Encapsulation can be used to hide the values or state of a structured data object inside a class, preventing direct access to them by clients in a way that could expose hidden implementation details or violate state invariance maintained by the methods.
	- The general idea of this mechanism is simple. For example, you have an attribute that is not visible from the outside of an object. You bundle it with methods that provide read or write access. Encapsulation allows you to hide specific information and control access to the object’s internal state.

2. Second definition
	- If you’re familiar with any object-oriented programming language, you probably know these methods as getter and setter methods. 
	- As the names indicate, a getter method retrieves an attribute and a setter method changes it.
	- There are three type of modifiers that you can use to define the visibility of classes, methods and attributes
		- private
		- protected
		- public
	- Protect the internal state of an object from external interference and misuse. 
	- Restricting direct access to some of an object’s components and preventing unintended interference or misuse of the internal state.



3. Third definition

	- To better understand encapsulation, view it as a medicine capsule that can’t viewed from the outside. 
	- Similarly, in the realm of programming, encapsulation involves bundling data variables and the methods that manipulate the data into a single private unit, like a capsule. 
	- It conceals the inner workings and exposes only what is necessary.
	- Encapsulation is important because it provides a powerful way to store, hide, and manipulate data while giving you increased control over it.

!["OOP Encapsulation"](.//00_media//oop_encapsulation_01.png)


!["OOP Encapsulation"](.//00_media//oop_encapsulation_02.jpg)



<br/>

## Protected members

- Protected members are those members of the class that cannot be accessed outside the class but can be accessed from within the class and its subclasses. 
- To accomplish this in Python, just follow the convention by prefixing the name of the member by a _```single underscore _```_



- However, you can define a property using property decorator and make it protected, as shown below.

```
	class Student:
		def __init__(self,name):
			self._name = name
		@property
		def name(self):
			return self._name
		@name.setter
		def name(self,newname):
			self._name = newname
```

<br/>


## Private Members

- Java private keyword is an access modifier. It can be assigned to variables, methods, and inner classes. 
- It is the most restricted type of access modifier.
- The private access modifier is accessible only within the same class.
- We cant assign private to outer class and interface.
- The best use of private keyword is to create a fully encapsulated class in Java by making all the data members of that class private.

<br/>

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

	>>> AttributeError: "Employee" object has no attribute "_Employee__name"
```  



<br/><br/>
  