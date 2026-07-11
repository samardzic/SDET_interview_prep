# Class Properties

- Property in the _```Class```_ is defined using the _```property()```_ function.
- The _```property()```_ method in Python provides an interface to instance attributes
- It encapsulates instance attributes and provides a property
- The _```property()```_ method takes the _```get, set and delete```_ methods as arguments and returns an object of the _```property Class```_
- It is recommended to use the _```property decorator```_ instead of the _```property()```_ method.

```
class Student:
    def __init__(self):
        self.__name=''
    def setname(self, name):
        print('setname() called')
        self.__name=name
    def getname(self):
        print('getname() called')
        return self.__name
    name=property(getname, setname)
```

#### Property Parameters:

- fget: (Optional) Function for getting the attribute value. Default value is none.
- fset: (Optional) Function for setting the attribute value. Default value is none.
- fdel: (Optional) Function for deleting the attribute value. Default value is none.
- doc: (Optional) A string that contains the documentation. Default value is none.


<br/>

#### Property Return Value:

- Returns the property attribute from the given
	- getter, 
	- setter, 
	- deleter.




<br/><br/>




### Declare a Property


