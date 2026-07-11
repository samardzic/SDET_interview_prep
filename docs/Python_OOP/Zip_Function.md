## ZIP Function

- Python’s ```zip() function``` creates an iterator that will aggregate elements from two or more iterables. You can use the resulting iterator to quickly and consistently solve common programming problems, like creating dictionaries.
- The ```zip() function``` returns a zip object, which is an ```iterator of tuples``` where the first item in each passed iterator is paired together, and then the second item in each passed iterator are paired together etc.
- Returns an iterator of tuples, where the i-th tuple contains the i-th element from each of the argument sequences or iterables. The iterator stops when the shortest input iterable is exhausted.


### Syntax

```
zip(iterator1, iterator2, iterator3 ...)
```
<br/>

### Parameter Values
|Parameter | Description |
|---	|---	|
| iterable1, iterable2, iterable3 ...| Iterable objects that will be joined together|
 	
- If one tuple contains more items, these items are ignored
- The function takes in iterables as arguments and returns an iterator. This iterator generates a series of tuples containing elements from each iterable. 
- zip() can accept any type of iterable, such as: 
    - files, 
    - lists, 
    - tuples, 
    - dictionaries, 
    - sets, and so on.


### Example

#### First example
```
    first_list = ["cow", "horse", "dog", "bird"]
    second_list = ["horns", "hows", "bark"]

    x = zip(first_list, second_list)

    print(type(x))
    print(tuple(x))

   # Result: 
   # <class 'zip'>, 
   # (('cow', 'horns'), ('horse', 'hows'), ('dog', 'bark')) 
```
<br/>


#### Second example
```
    numbers = [1, 2, 3]
    letters = ['a', 'b', 'c']
    zipped = zip(numbers, letters)
    zipped  # Holds an iterator object

    print(zipped)
    # <zip object at 0x7fa4831153c8>

    type(zipped)
    # <class 'zip'>

    list(zipped)
    # [(1, 'a'), (2, 'b'), (3, 'c')]
```


- If you’re working with sequences like ```lists, tuples, or strings```, then your iterables are guaranteed to be evaluated from left to right. 
- This means that the resulting list of tuples will take the form: 
    - ```[(numbers[0], letters[0]), (numbers[1], letters[1]),..., (numbers[n], letters[n])]```


#### Zip with Dictionary

```
    fields = ['name', 'last_name', 'age', 'job']
    values = ['John', 'Doe', '45', 'Python Dev']

    a_dict = dict(zip(fields, values))
    print(a_dict)

    new_job = ['Python Consult']
    field = ['job']

    a_dict.update(zip(field, new_job))
    print(a_dict)

    # Result
    # {'name': 'John', 'last_name': 'Doe', 'age': '45', 'job': 'Python Dev'}
    # {'name': 'John', 'last_name': 'Doe', 'age': '45', 'job': 'Python Consult'}
```