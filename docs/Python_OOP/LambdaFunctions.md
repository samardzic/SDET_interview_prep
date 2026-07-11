# Lambda Functions

<br/>


## What are Lambda Functions

- [Python Lambda Expressions](https://www.pythontutorial.net/python-basics/python-lambda-expressions/)
- [Lambda Functions in Python](https://dbader.org/blog/python-lambda-functions)
- [How to Use Python Lambda Functions Real Python](https://realpython.com/python-lambda/)


## Definition

- Lambda functions are similar to user-defined functions but without a name. 
- They're commonly referred to as anonymous functions.
- A lambda expression typically contains ***one or more arguments***, but it can have ***only one expression***.
- A lambda function can take any number of arguments, but can only have one expression.


You can define a lambda function like this:
```
    lambda argument(s) : expression
```
<br/>


The following shows the lambda expression syntax:
```
    lambda argument: expression
```


It’s equivalent to the following function without the "anonymous" name:
```
    def anonymous(argument):
        return expression
```


- ```lambda``` is a keyword in Python for defining the anonymous function.
- ```argument(s)``` is a placeholder, that is a variable that will be used to hold the value you want to pass into the function expression. A lambda function can have multiple variables depending on what you want to achieve.
- ```expression``` is the code you want to execute in the lambda function.


## Where to use Lambdas