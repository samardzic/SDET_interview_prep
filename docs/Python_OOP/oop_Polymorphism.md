# OOP Polymorphism

<br/>


## What is Polymorphism

- Polymorphism allows child classes to provide their own implementation for methods defined in a parent class. 
This is called **method overriding**.
- Polymorphism refers to a _```subclass's```_ ability to adapt a method that already exists in its _```superclass```_ to meet its needs. 
- To put it another way, a _**subclass can use a method from its superclass as is or modify it as needed**_.
- We can create class objects that are inherited from the same parent class and have the same names but different behaviors.
- Polymorphism is achieved through method overriding and method overloading.

```
    class Bird:
        def fly(self):
            print("Bird flies")

    class Sparrow(Bird):
        def fly(self):
            print("Sparrow flies at low altitude")

    class Eagle(Bird):
        def fly(self):
            print("Eagle flies at high altitude")

    for bird in [Sparrow(), Eagle()]:
        bird.fly()
```



```
    class Book:
        def __init__(self, title, quantity, author, price):
            self.title = title
            self.quantity = quantity
            self.author = author
            self.__price = price
            self.__discount = None

        def set_discount(self, discount):
            self.__discount = discount

        def get_price(self):
            if self.__discount:
                return self.__price * (1-self.__discount)
            return self.__price

        def __repr__(self):
            return f"Book: 
                {self.title}, Quantity: {self.quantity}, Author: {self.author}, 
                Price: {self.get_price()
                }"





    class Academic(Book):

        def __init__(self, title, quantity, author, price, branch):
            super().__init__(title, quantity, author, price)
            self.branch = branch

        def __repr__(self):
            return f"Book: 
                {self.title}, Branch: {self.branch}, Quantity: {self.quantity}, 
                Author: {self.author}, Price: {self.get_price()
                }"
```