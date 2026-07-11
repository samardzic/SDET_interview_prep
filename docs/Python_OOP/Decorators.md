# Decorators in Python

## What are decorators

- Decorator is a design pattern that adds additional responsibilities to an object dynamically
- Decorator adds additional responsibilities/functionalities to a function dynamically without modifying a function
- It allows us to modify the functionality of a function by wrapping it in another function.
- Decorator is a function that takes another function and extends the behavior of that function without explicitly modifying it.
- Decorator in Python is a function that receives another function as an argument.

- The outer function is called the decorator, which takes the original function as an argument and returns a modified version of it.
- Python decorator is a function that takes in a function and returns it by adding some functionality






<br/><br/>

### Property Decorator @property

- The _```@property```_ decorator is a built-in decorator in Python for the _```property()```_ function. 
- Use _```@property```_ decorator on any method in the class to use the method as a property.

You can use the following three decorators to define a property:

- _```@property```_: Declares the method as a property.
- _```@<property-name>.setter```_: Specifies the setter method for a property that sets the value to a property.
- _```@<property-name>.deleter:```_ Specifies the delete method as a property that deletes a property.



