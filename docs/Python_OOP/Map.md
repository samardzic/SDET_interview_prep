## map() function

The ```map()``` function executes a specified function for each item in an iterable. The item is sent to the function as a parameter.

Syntax:
```
    map(function, iterables)

    map(function, iterable[, iterable1, iterable2,..., iterableN])
```

Example 1:
```

    def myfunc(n):
        return len(n)

    x = map(myfunc, ('apple', 'banana', 'cherry'))
```

```
Parameter	Description
function	Required. The function to execute for each item
iterable	Required. A sequence, collection or an iterator object. 
            You can send as many iterables as you like, just make sure the function has one parameter for each iterable.
```


Example 2:
Make new fruits by sending two iterable objects into the function:

```
def myfunc(a, b):
  return a + b

x = map(myfunc, ('apple', 'banana', 'cherry'), ('orange', 'lemon', 'pineapple'))

#convert the map into a list, for readability:
print(list(x))

Output: 
['appleorange', 'bananalemon', 'cherrypineapple']
```