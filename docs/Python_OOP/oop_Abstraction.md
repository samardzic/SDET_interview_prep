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

<br/><br/><br/>




# OOP Abstraction - Simple Introduction
## The Four Principles of OOP
Object-Oriented Programming (OOP) is built around four core principles:
1. Encapsulation
2. Abstraction
3. Inheritance
4. Polymorphism

<br/><br/>


##  What is Abstraction?
**Abstraction means showing only what is necessary while hiding the complex implementation details.**
Think about driving a car.
As a driver, you only use:
- Steering wheel
- Brake pedal
- Gas pedal

You **don't need to know** how the following work:
- Engine
- Transmission
- Fuel injection
- Electronics

```text
Driver
   │
   ▼
[ Gas ] [ Brake ] [ Steering ]
Hidden:
- Engine
- Gearbox
- Fuel system
- Electronics

The car provides a simple interface while hiding the complicated implementation.
This is abstraction.
```



### Example 1 – Coffee Machine

Without Abstraction

The user has to know every individual step.
```
class CoffeeMachine:
	 def heat_water(self):
		 print("Heating water...")
    def grind_beans(self):
        print("Grinding beans...")
    def brew(self):
        print("Brewing coffee...")


Usage:
machine = CoffeeMachine()
machine.heat_water()
machine.grind_beans()
machine.brew()

Output:
Heating water...
Grinding beans...
Brewing coffee...
```

With Abstraction

The machine exposes only one simple operation.

class CoffeeMachine:
    def make_coffee(self):
        self._heat_water()
        self._grind_beans()
        self._brew()
    def _heat_water(self):
        print("Heating water...")
    def _grind_beans(self):
        print("Grinding beans...")
    def _brew(self):
        print("Brewing coffee...")

Usage:

machine = CoffeeMachine()
machine.make_coffee()

Output:

Heating water...
Grinding beans...
Brewing coffee...

The user only calls make_coffee() without worrying about the internal steps.

⸻

Example 2 – TV

Without abstraction:

tv.turn_on_power()
tv.initialize_screen()
tv.connect_speakers()
tv.load_operating_system()
tv.show_home_screen()

With abstraction:

tv.turn_on()

Internally:

def turn_on(self):
    self._power()
    self._initialize_screen()
    self._connect_speakers()
    self._load_os()

The user doesn’t need to know what happens behind the scenes.

⸻

Example 3 – ATM

When withdrawing money, you simply do:

atm.withdraw(100)

You don’t see the internal operations:

* Validate your card
* Verify your PIN
* Check account balance
* Update the database
* Dispense cash
* Print a receipt
* Log the transaction

All these details are hidden behind a simple operation.

⸻

Abstract Classes in Python

Python provides the abc (Abstract Base Classes) module to support abstraction.

An abstract class defines what methods every subclass must implement, without providing the implementation itself.

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

Every subclass must implement speak().

class Dog(Animal):
    def speak(self):
        print("Woof!")

Usage:

dog = Dog()
dog.speak()

Output:

Woof!

⸻

What happens if a subclass doesn’t implement the method?

class Cat(Animal):
    pass

Trying to create an object:

cat = Cat()

Results in:

TypeError:
Can't instantiate abstract class Cat
with abstract method speak

Python prevents creating objects from incomplete classes.

⸻

Real-Life Analogy – Remote Control

Imagine a TV remote.

You press one button:

[ ON ]

The TV starts.

You don’t know or care about:

* Electrical signals
* CPU initialization
* Operating system startup
* Display initialization
* Speaker activation

You only know:

Press ON
↓
TV turns on

This is abstraction.

⸻

Why Use Abstraction?

Abstraction makes software:

* Easier to use
* Easier to understand
* Less error-prone
* Easier to maintain
* Easier to modify internally without affecting users

Users interact with what the object does, not how it does it.

⸻

Summary

Without Abstraction	With Abstraction
User performs every step	User performs one simple action
Internal details are exposed	Internal details are hidden
More difficult to use	Easier to use
Higher chance of mistakes	Cleaner and safer interface

⸻

Key Takeaway

Abstraction hides the implementation details and exposes only the functionality that users need.

Think of it as:

“Tell me what I can do, not how it is done.”

Real-world examples

* 🚗 Driving a car
* ☕ Using a coffee machine
* 📺 Turning on a TV
* 🏧 Withdrawing money from an ATM

All of these provide a simple interface while hiding the complex work happening behind the scenes.

:::
If you're creating study notes, I can also prepare a complete **OOP Handbook** in the same Markdown style, with one chapter each for **Encapsulation, Abstraction, Inheritance, and Polymorphism**, including diagrams, Python examples, and interview questions.
