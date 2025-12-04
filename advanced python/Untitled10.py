{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "fa17c132-4bb4-4397-b8af-c374b95707b4",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "1"
      ]
     },
     "execution_count": 2,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "class MyClass:\n",
    "    myvar = 1\n",
    "myinstance = MyClass()\n",
    "myinstance.myvar"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "4d08243b-da76-4426-97ae-1d2193385603",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "__main__.MyClass"
      ]
     },
     "execution_count": 4,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "myinstance.__class__ #python  has an inbuilt class attribut"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "6f461c07-e9ee-4592-895a-3792cf034eef",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'myvar']\n"
     ]
    }
   ],
   "source": [
    "print(dir(myinstance)) # a list of attributes\n",
    "# they provide specific functionality to your class"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "e6dfc17c-d404-4f5a-b69f-4e5b305df619",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Help on class module in module builtins:\n",
      "\n",
      "__class__ = class module(object)\n",
      " |  __class__(name, doc=None)\n",
      " |  \n",
      " |  Create a module object.\n",
      " |  \n",
      " |  The name must be a string; the optional doc argument can have any type.\n",
      " |  \n",
      " |  Methods defined here:\n",
      " |  \n",
      " |  __delattr__(self, name, /)\n",
      " |      Implement delattr(self, name).\n",
      " |  \n",
      " |  __dir__(...)\n",
      " |      __dir__() -> list\n",
      " |      specialized dir() implementation\n",
      " |  \n",
      " |  __getattribute__(self, name, /)\n",
      " |      Return getattr(self, name).\n",
      " |  \n",
      " |  __init__(self, /, *args, **kwargs)\n",
      " |      Initialize self.  See help(type(self)) for accurate signature.\n",
      " |  \n",
      " |  __repr__(self, /)\n",
      " |      Return repr(self).\n",
      " |  \n",
      " |  __setattr__(self, name, value, /)\n",
      " |      Implement setattr(self, name, value).\n",
      " |  \n",
      " |  ----------------------------------------------------------------------\n",
      " |  Static methods defined here:\n",
      " |  \n",
      " |  __new__(*args, **kwargs) from builtins.type\n",
      " |      Create and return a new object.  See help(type) for accurate signature.\n",
      " |  \n",
      " |  ----------------------------------------------------------------------\n",
      " |  Data descriptors defined here:\n",
      " |  \n",
      " |  __annotations__\n",
      " |  \n",
      " |  __dict__\n",
      "\n"
     ]
    }
   ],
   "source": [
    "help('__class__')"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "fcc610e9-1aae-49ef-a9a9-e0abbea30490",
   "metadata": {},
   "source": [
    "## creating class methods\n",
    "- a class  method can only work with class data\n",
    "- you can pass it adata as as an argument\n",
    "- it cannot however acces the instance data\n",
    "- class methods are essentially self contained"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "e808520a-bf79-400b-b486-f6ee1901e558",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Hello developer\n"
     ]
    }
   ],
   "source": [
    "class myclass:\n",
    "    def sayhello():\n",
    "        print('Hello developer')\n",
    "myclass.sayhello()\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "a0266481-9f4b-4db0-afac-e16545a1278b",
   "metadata": {},
   "source": [
    "## creating instance methods\n",
    "- it is part of the individual instances\n",
    "- they are used to manipulate the data that the class manages\n",
    "- you cant use instance objects untill you instantiate the a object from the class\n",
    "- all instances accept a single argument as a minimum self\n",
    "- the self argument points at the particular instance that the application is using to manipulate data\n",
    "- "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "ae741365-e384-4afd-80c0-836561ff924a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Hello developer\n"
     ]
    }
   ],
   "source": [
    "class myclass:\n",
    "    def sayhello(self):\n",
    "        print('Hello developer')\n",
    "myinstance = myclass()\n",
    "myinstance.sayhello()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "8202cf03-a88b-465f-b563-0499d6ad9dce",
   "metadata": {},
   "source": [
    "## working with constructors\n",
    "- is a special kind of method that python calls when it instantiates an object by using the definaions found in your class\n",
    "- python relieson he constructor to perform taks such as initialising (assining values to) any instance variables that the object will need when it starts\n",
    "- the namme of a constructor is always __init__()\n",
    "- it can accept arguments when necesarry to create objects\n",
    "- every class must have a constructoe "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "63ebcec9-91ad-41e0-992b-3bb9ca0194a3",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Hello there!\n",
      "Hello Engineer!\n",
      "Hello Developer!\n"
     ]
    }
   ],
   "source": [
    "class myclass:\n",
    "    Greeting = \"\"\n",
    "    def __init__(self,Name =\"there\"):\n",
    "        self.Greeting = Name + \"!\"\n",
    "    def sayhello(self):\n",
    "        print(\"Hello {0}\".format(self.Greeting))\n",
    "myinstance = myclass()\n",
    "myinstance.sayhello()\n",
    "myinstance2 = myclass(\"Engineer\")\n",
    "myinstance2.sayhello()\n",
    "myinstance.Greeting = \"Developer!\"\n",
    "myinstance.sayhello()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "26230b7a",
   "metadata": {},
   "source": [
    "## creating class variables\n",
    "- they provide a global acces to data that your class manipulates in some way\n",
    "- you initialize global variables by using the constructor to ensure that they contain a known good value"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "f8fca1c5",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "'karanja'"
      ]
     },
     "execution_count": 12,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "class myclass:\n",
    "    Greeting = \"\"\n",
    "    def sayhello(self):\n",
    "        print(\"hello {0}\".format(self.Greeting))\n",
    "myclass.Greeting = 'karanja'\n",
    "myclass.Greeting\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "205e46e7",
   "metadata": {},
   "source": [
    "## creating instance variables\n",
    "- instance variables are always defined as part of a method\n",
    "- the input arguments to a method are considered instance variables since they exist only when the method exists"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 13,
   "id": "fac8e954",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "hello karanja\n"
     ]
    }
   ],
   "source": [
    "myisinstance = myclass()\n",
    "myisinstance.sayhello()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "051b4a14",
   "metadata": {},
   "source": [
    "## using methods with variable argument list\n",
    "- sometimes you create methods that can take a variable number of arguments\n",
    "- there are two kinds of variable arguments\n",
    "- *args --> provides a list of unnamed arguments\n",
    "- **kwargs --> provides a list of named arguments"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "53bbef30",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "The sum of value 1 plus 4 is 5\n"
     ]
    }
   ],
   "source": [
    "class myclass:\n",
    "    def doadd(self,value1 = 0 ,value2 = 0):\n",
    "        sum = value1 + value2\n",
    "        print(\"The sum of value {0} plus {1} is {2}\".\n",
    "              format(value1,value2,sum))\n",
    "myinstance = myclass()\n",
    "myinstance.doadd(1,4)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c0c6cb02",
   "metadata": {},
   "source": [
    "## using methods with variable argument list "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "bb16ed90",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "0. Red\n",
      "1. Green\n",
      "2. Blue\n",
      "George,Red\n",
      "Sue,Blue\n",
      "zarah,Green\n"
     ]
    }
   ],
   "source": [
    "class myclass:\n",
    "    def printlist(*args):\n",
    "        for Count, item in enumerate(args):\n",
    "            print(\"{0}. {1}\".format(Count,item))\n",
    "    def printlist2(**kwargs):\n",
    "        for Name, value in kwargs.items():\n",
    "            print(\"{0},{1}\".format(Name, value))\n",
    "myclass.printlist(\"Red\",\"Green\",\"Blue\")\n",
    "myclass.printlist2(George = \"Red\", Sue = \"Blue\",zarah = \"Green\")\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "53b0c7ad",
   "metadata": {},
   "outputs": [],
   "source": [
    "import turtle\n",
    "\n",
    "t = turtle.Turtle()\n",
    "s = turtle.Screen()\n",
    "colors = ['orange','red','magenta','blue','magenta','yellow',\n",
    "          'green','cyan','purple']\n",
    "s.bgcolor('black')\n",
    "t.pensize(2)\n",
    "t.speed(0)\n",
    "for x in range (360):\n",
    "    t.pencolor(colors[x%6])\n",
    "    t.width(x//100+1)\n",
    "    t.forward(x)\n",
    "    t.right(59)\n",
    "    turtle.hideturtle()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "5014ed1c",
   "metadata": {},
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "bedc0ba0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "    August 1999\n",
      "Mo Tu We Th Fr Sa Su\n",
      "                   1\n",
      " 2  3  4  5  6  7  8\n",
      " 9 10 11 12 13 14 15\n",
      "16 17 18 19 20 21 22\n",
      "23 24 25 26 27 28 29\n",
      "30 31\n",
      "\n"
     ]
    }
   ],
   "source": [
    "import calendar \n",
    "yy = 1999\n",
    "mm = 8\n",
    "print(calendar.month(yy,mm))"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "244543f1",
   "metadata": {},
   "source": [
    "## creating a class"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "f2dfa1df",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Red Green Blue  + yellow purple cyan  = Red Green Blue yellow purple cyan \n"
     ]
    }
   ],
   "source": [
    "class myclass:\n",
    "    def __init__(self, *args):\n",
    "        self.input = args\n",
    "    def __add__(self,other):\n",
    "        output = myclass()\n",
    "        output.input = self.input + other.input\n",
    "        return output\n",
    "    def __str__(self):\n",
    "        output = \"\"\n",
    "        for item in self.input:\n",
    "            output += item\n",
    "            output += \" \"\n",
    "        return output\n",
    "value1 = myclass(\"Red\", \"Green\",\"Blue\")\n",
    "value2 = myclass(\"yellow\",\"purple\",\"cyan\")\n",
    "value3 = value1 + value2\n",
    "print(\"{0} + {1} = {2}\".format(value1,value2,value3))\n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "1922843f",
   "metadata": {},
   "source": [
    "## creating external classes\n",
    "- it begins by creating two instance variables Name and Age\n",
    "- if user fails to input this values they default to Karanja and 24\n",
    "- This feature is called an accessor\n",
    "- it provides acces to an underlying value \n",
    "- setName() and setAge() are setters which provide write only acces to the underlying value\n",
    "- combination of methods like this allow you to check inputs for correct type and range \n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "860656bb",
   "metadata": {},
   "outputs": [],
   "source": [
    "class myclass:\n",
    "    def __init__(self,Name='Karanja',Age=\"25\"):\n",
    "        self.Name = Name\n",
    "        self.Age = Age\n",
    "    def getname(self):\n",
    "        return self.Name\n",
    "    def setname(self,Name):\n",
    "        self.Name = Name\n",
    "    def getAge(self):\n",
    "        return self.Age \n",
    "    def setAge(self,Age):\n",
    "        self.Age = Age\n",
    "    def __str__(self):\n",
    "        return \"{0} is aged {1}.\".format(self.Name,self.Age)\n",
    "           "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "f62ce309-a37d-4feb-8e57-654b6cb35258",
   "metadata": {},
   "outputs": [
    {
     "ename": "ModuleNotFoundError",
     "evalue": "No module named 'BPPD_16'",
     "output_type": "error",
     "traceback": [
      "\u001b[1;31m---------------------------------------------------------------------------\u001b[0m",
      "\u001b[1;31mModuleNotFoundError\u001b[0m                       Traceback (most recent call last)",
      "Cell \u001b[1;32mIn[1], line 1\u001b[0m\n\u001b[1;32m----> 1\u001b[0m \u001b[38;5;28;01mimport\u001b[39;00m \u001b[38;5;21;01mBPPD_16\u001b[39;00m\u001b[38;5;21;01m.\u001b[39;00m\u001b[38;5;21;01mformatdata\u001b[39;00m\n",
      "\u001b[1;31mModuleNotFoundError\u001b[0m: No module named 'BPPD_16'"
     ]
    }
   ],
   "source": [
    "import BPPD_16.formatdata"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0b3464bf-50b9-4b3b-b0a2-ff8fafa59ee7",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1362c36c-d51f-476a-b2be-09d4314c071a",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.11.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
