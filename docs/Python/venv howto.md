
## Create specific Python version virtual Env
<br/>


### Installation setup

1. From list of installers:
- Download Windows installer (64-bit)
- Download Windows installer (ARM64)
- Download Windows embeddable package (64-bit)
- Download Windows embeddable package (32-bit)
- Download Windows embeddable package (ARM64)
- Download Windows installer (32 -bit)


2. Select ```Windows embeddable package (64-bit)``` - python-3.12.3-embed-amd64.zip

3. Unzip the file to some specific location (for example): ```c:\Python_3.12```

4. Check for python version:
```
	C:\python_3.12> .\python --version
```
OR
```
	C:\python_3.12> C:\python_3.12\python --version
```
<br/>

### Install PIP

Download PIP installer from:
https://bootstrap.pypa.io/get-pip.py

and copy "get-pip.py" to: *"C:\python_3.12" folder*

then run the command:
From folder "C:\python_3.12>" run the command *"C:\python_3.12\python.exe .\get-pip.py"*
Pip is installed.
<br/>
### Create Venv

Creation pattern is as follows: <br/>
```virtualenv "Location of python binaries" "location where we want to create venv"```

<br/>

Navigate to folder in which you want to create venv (for example *"C:\Test_Python_3.12"*)

Create Virtual environment with following command:
```
	C:\Test_Python_3.12> virtualenv -p C:\Python_3.12\python.exe venv312
```

Or

```
	C:\Test_Python_3.12> virtualenv -p C:\Python_3.12\python.exe C:\Test_Python_3.12\venv312
```

Now you can use new python interpreter




