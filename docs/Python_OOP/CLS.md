# CLS


## Python CLS vs SELF

- Some methods in Python receive the self keyword as a parameter, others cls and others nothing at all.
- In simple terms, it comes down to method types. 
    - ```self``` is used to access an ```instance method```, 
    - ```cls``` is used to access a ```class method``` and 
    - nothing is applied when it’s a ```static method```.

<br/>

- Function and method arguments:
    - Always use self for the first argument to instance methods.
    - Always use cls for the first argument to class methods.

<br/>

- ```cls``` implies that method belongs to the class 
- ```self``` implies that the method is related to instance of the class,therefore member with cls is accessed by class name where as the one with self is accessed by instance of the class

<br/>


### Difference Between Cls and Self Python Methods

- cls is a keyword that’s used to access a class method, which is a code template for creating objects.
- self is a keyword that’s used to access an instance method, which retrieves all the attributes of a class.  



## Self

- The self parameter is used to refer to the instance of the class itself. 
- It represents the instance of the class on which methods are called. 
- When a method is called on an instance of a class, the instance itself is automatically passed as the first argument to the method.
- By convention, self is the name used for this parameter, although any name can technically be used.

```	
    class MyClass:
        def __init__(self, value):
            self.value = value
        
        def display(self):
            print(self.value)
    
    # Creating an instance of MyClass
    obj = MyClass(10)
    
    # Calling the display method on the instance
    obj.display()  # Output: 10
```

- In this example, self refers to the instance obj of the MyClass class. 
- When the display() method is called on obj, self implicitly refers to obj, allowing access to its attributes and methods within the method definition.

<br/>


## Cls

- cls parameter is used to refer to the class itself within the class definition. 
- It is commonly used in class methods, which are methods that are bound to the class rather than its instances. 
- Like self, cls is the conventional name used for this parameter, but any name can be chosen.

```	
    class MyClass:
        count = 0
        
        @classmethod
        def increment_count(cls):
            cls.count += 1
    
    # Calling the class method
    MyClass.increment_count()
    
    # Accessing class attribute using the class itself
    print(MyClass.count)  # Output: 1
```

- In this example, cls refers to the MyClass class itself within the increment_count() class method. 
- By using cls, we can access class-level attributes and perform operations that affect the class as a whole.
