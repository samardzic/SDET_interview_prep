# Exceptions

## syntax errors and exceptions


- Python exception handling is the process of identifying and responding to errors in a program. In other words, it is a way to deal with errors that might occur in your program. 
- In a ```try statement with an except clause``` that mentions a particular class, that clause also handles any exception classes derived from that class (but not exception classes from which it is derived). Two exception classes that are not related via subclassing are never equivalent, even if they have the same name.

- Python by using the Python ```try and except keywords```. 
- You can create custom exceptions, which can be used to define your own specific error messages

- In Python, all exceptions must be instances of a class that derives from ```BaseException```.
- All built-in, non-system-exiting exceptions are derived from the ```Exception class```. 
- Exceptions have their own, descriptive names. For example, if you try to divide a number by zero, you will get a ```ZeroDivisionError exception```, which is also a subclass of the Exception class.

```
BaseException
 +-- SystemExit
 +-- KeyboardInterrupt
 +-- Exception
      +-- ArithmeticError
      |    +-- FloatingPointError
      |    +-- OverflowError
      |    +-- ZeroDivisionError
```