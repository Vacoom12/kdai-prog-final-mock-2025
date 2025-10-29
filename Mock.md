# PROG FINAL MOCK EXAM

This is the mocking exam for your final exam on 31<sup>st</sup> October. They may not be the directly guideline to the real exam but hopefully they will be a good warm up for you to prepare yourself.

## Final Exam Scope

- Lectures 1 - 13 focusing on Python (except numpy and other external libraries).
- PP-03 to PP-09 focusing on Python.
- All the relevant labs should be reviewed.

![ExamImg](/img/ExamPeek.png "Exam")

## Tips

- Write it by yourself, try not to use generative AI :)
- There are solution files too!
- I don't recommend you to put all the mock solution in the exam since **I also don't know how does the exam look like**. This one will just help you practice.
- Happy Programming krub

**fr it's not good to put these in the note**
```
Vacoom — 2:58 AM
i just like making another lab exercise or pp assignment
yay

pnx — 2:58 AM
good
cuz if they use this
they will ด่า u 4 sure
```

## Task 1 - Hi~

Write a python program to get 3 inputs, a name, a birth year, and a favorite thing. Display output like the following example. 

Example input:
```
Vacoom
2006
Chaewon
```

Example output:
```
Hi, Watashi wa Vacoom
I'm 19 years old
Wo ai Chaewon mak mak
Kamsahamnida to meet you :3
```

## Task 2 - Tournament of Power 

In the Tournament of Power, each team will send their strongest warrior to face each other. Each of the warrior will have their own power scale.
Get inputs that will represent warrior's name and their power (float) from two teams. Compare who is stronger and find the differce between their power (display as 2 decimal places).

Example input 1:
```
Yamcha
7000
Goku
10
```

Example output 1:
```
Yamcha win!
6990.00
```

Example input 2:
```
Kirito
50
Sung Jin Woo
50.1
```

Example output 2:
```
Sung Jin Woo win!
0.10
```

Example input 3:
```
pnxguide
111
pnxbig
111
```

Example output 3:
```
Tie!
```

## Task 3 - Even the number is odd!?

Hachiware give Chiiwaka a task to find the sum of odd and even number? Since chiikawa still not good at math. Can you help him?

Example input 1:
```
FROM: 1
TO: 10
```

Example output 1:
```
SUM ODD: 25
SUM EVEN: 30
```

Example input 2:
```
FROM: 2
TO: 12
```

Example output 2:
```
SUM ODD: 42
SUM EVEN: 35
```

## Task 4 - Why Sundays Are So Depressing

I kinda miss the nine-to-five, yeah<br>
Do those things that you can't hide<br>
I scramble, fight just like a child<br>
Hey, ah, na-na-na-na, ah-ah

Task:
- Create a list of the days in a week.
- Display the first days, last days, and middle days using indexing.
- Display the first three days and last two days using slicing.
- Use a for loop to print all snacks in the list (one per line).

Example output:
```
All Days: ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']

First day of the week: Sunday
Last day of the week: Saturday
Middle day of the week: Wednesday
First 3 days of the week: ['Sunday', 'Monday', 'Tuesday']
Last 2 days of the week: ['Friday', 'Saturday']

Day list:
Sunday
Monday
Tuesday
Wednesday
Thursday
Friday
Saturday
```

## Task 5 - Pyramidhead

Write a python program to get a integer input and  display a following pattern based on input.

Example input 1:
```
5
```

Example output 1:
```
*
* *
* * *
* * * *
* * * * *
* * * *
* * *
* *
*
```

Example input 2:
```
2
```

Example output 2:
```
*
* *
*
```

## Task 6 - Han Long Tua

Write a python program to get 2 integer inputs, **x** and **n**. Display all the number that are divisible by **x** from 1 to **n** in the same line seperate by a space.

Example input:
```
3
33
```

Example output:
```
3 6 9 12 15 18 21 24 27 30 33
```

## Task 7 - Reverse, esreveR

Write a python program to get a string input **N** times. Display the table including 3 column, Text (10 width excluding padding), Reverse (10 width excluding padding), and Lenght Column (6 width excluding padding). 

If the output in Text or Reverse column exceed the default width. Increase the width base on longest output in the column.

Example input:
```
4
Una
dlroW olleH
reverse
poipoipoi
```

Example output:
```
+-------------+-------------+--------+
|    Text     |   Reverse   | Length |
+-------------+-------------+--------+
| Una         | anU         |   3    |
| Hello World | dlroW olleH |   11   |
| reverse     | esrever     |   7    |
| poipoipoi   | iopiopiop   |   9    |
+-------------+-------------+--------+
```

## Task 8 - Number Guesser

Write a python program that will random a number from 0 - **n**. You have to guess the correct number. The program will ask until you are correct. It will also display if the guessing number is too low or too high.

Example 1:
```
Enter maximum number: 10
Enter your guess: 5
Too high!
Enter your guess: 2
Too low!
Enter your guess: 3
Correct!
```

## Task 9 - Geo Guesser

There is 2-D list that contains numbers (1 - 25) represent the position on the map. Write a python program that will random position on the map. You have 6 chances to guess the correct number.
The program will also display if the guessing number is correct, incorrect or out of chances. Use the following 2-D list to create a map.

Map
```
geoMap = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15],
    [16, 17, 18, 19, 20],
    [21, 22, 23, 24, 25]
]
```

Example:
```
Attempt 0: Enter your guess: 12
Incorrect!
Attempt 1: Enter your guess: 1
Incorrect!
Attempt 2: Enter your guess: 2
Incorrect!
Attempt 3: Enter your guess: 3
Incorrect!
Attempt 4: Enter your guess: 4
Incorrect!
Attempt 5: Enter your guess: 5
Incorrect!
Out of chances! The correct position was 13
```

## Task 10 - 

Hououin want to see the score statistics of his student. You, the lab member No.007, He want to to create 3 function to find average score, lowest score, and highest score of <b>n</b> students.
Input scores must be float and display the results in 2 decimal places

Example input:
```
3
1
2
3
```

Example output
```
Average score: 2.00
Highest score: 3.00
Lowest score: 1.00
```

## Task 11 - I'm burning hot

Eunchae is learning about temperature scales but always gets confused between Celsius, Fahrenheit, and Kelvin.
Can you help Eunchae by writing a Python program that can convert temperatures between all three units?

Task:
- Ask the user to choose a conversion type from a menu.
- Ask for a temperature value to convert.
- Use **functions** to handle each conversion formula.
- Display the converted temperature result in 2 decimal places.
- Catch the invalid choice input.

C -> F
```
F = (C * 9/5) + 32
```

F -> C
```
C = (F - 32) * 5/9
```

C -> K
```
K = C + 273.15
```

K -> C
```
C = K - 273.15
```

F -> K
```
K = (F - 32) * 5/9 + 273.15
```

K -> F
```
F = (K - 273.15) * 9/5 + 32
```

Example:
```
Temperature Converter
1. Celsius -> Fahrenheit
2. Fahrenheit -> Celsius
3. Celsius -> Kelvin
4. Kelvin -> Celsius
5. Fahrenheit -> Kelvin
6. Kelvin -> Fahrenheit
Enter your choice: 2
Enter temperature: 88
88.0F = 31.11C
```

## Task 12 - The quadratic equation or smth idk i forgot this math topic...

A quadratic equation is a second-degree polynomial equation in a single variable, with the standard form **ax^2+bx+c=0**, where **a** is not equal to zero. 
The solutions to a quadratic equation, also called roots, can be found using the quadratic formula.<br>
Write a python to solve the quadratic equation by getting 3 inputs (a, b, and c). Display the result in 2 decimal places.

$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

The formula within the square root is called **discriminant**
- discriminant > 0 : two real root
- discriminant = 0 : one real root
- discriminant < 0 : no real root

Task:
- Ask the user to input a, b, and c.
- Calculate the discriminant.
- Display the result according to the discriminant:
    - Two roots (if > 0)
    - One root (if = 0)
    - “No real answer” (if < 0)
- Display all numeric answers rounded to 2 decimal places.

Example input 1:
```
Enter a: 5
Enter b: 10
Enter c: 2
```

Example output 1:
```
-0.23 and -1.77
```

Example input 2:
```
Enter a: 5
Enter b: 4
Enter c: 3
```

Example output 2:
```
No real answer
```

## Task 13 - 4444444444444444444444444444

Write a Python program that defines four functions to calculate the area of these shapes:
- Circle → π × radius²
- Rectangle → width × height
- Triangle → ½ × base × height
- Trapezoid → ½ × (base₁ + base₂) × height

Task: 
- Write functions to calculate each shape. You must use type hint to indicate the parameter and returning value to $float$
- Ask the user to choose a shape. The input may be in lowercase, uppercase, or contain leading/trailing spaces. If the input does not match any valid shape, exit the program.
- Requests the correct inputs for that shape,
- Prints the result formatted to 2 decimal places.

Example input 1:
```
Choose shape (circle, rectangle, triangle, trapezoid):    TrapEzoiD
Enter base 1: 10 
Enter base 2: 20
Enter height: 15
```

Example output 1:
```
Area of trapezoid: 225.00
```

Example input 2:
```
Choose shape (circle, rectangle, triangle, trapezoid): Minecraft
```

Example output 2:
```
Invalid shape.
```

## Task 14 - Gu Chop Kreung Bin

Create a **Fighter.py** and create class named **Fighter** that represents a fighter jet. Each fighter has the following attributes:
- model (string): the model name of the aircraft
- speed (integer): the maximum speed in km/h
- manufacturer (string): the company that built the aircraft

Task:
- The class must include an initializer that assigns these attributes.
- Add a method description() that print a short string in the format: `<manufacturer>: <model>`
- Add a method mach() that returns the aircraft’s speed in Mach units. `Machspeed * 0.00081`
- Add a method updateSpeed(newSpeed) that updates the speed to new speed.

The given code below will be the program that test all the method

Code:
```python
from Fighter import Fighter

f22 = Fighter("F-22A", 2414, "Lockheed Martin/Boeing")
f22.description()
print(f"{f22.mach():.2f}")
f22.updateSpeed(2500)
print(f"{f22.mach():.2f}")

su35 = Fighter("SU-35S", 2778, "United Aircraft Corporation")
su35.description()
```

Output:
```
Lockheed Martin/Boeing: F-22A
1.96
2.02
United Aircraft Corporation: SU-35S
```


## Task 15 - Car factory, but actually i love tank

The Tiger II was the successor to the Tiger I, combining the latter's thick armour with the armour sloping used on the Panther medium tank. It was the costliest German tank to produce at the time. The tank weighed almost 70 tonnes and was protected by 100 to 185 mm (3.9 to 7.3 in) of armour to the front. It was armed with the long barrelled (71 calibres) 8.8 cm KwK 43 anti-tank cannon. The chassis was also the basis for the Jagdtiger turretless Jagdpanzer anti-tank vehicle.

In this task, you will design two classes that work together — Engine and Car.

**Class 1: Engine**

Attributes:
- engine_type (str): type of the engine (e.g. "V8", "Electric", "Hybrid")
- horsepower (int): power of the engine
- running (bool): engine state, initially set to False

Methods:
- start(): sets running to True and prints "Engine started." if engine is already start, print `Engine is already running!`
- stop(): sets running to False and prints "Engine stopped." if engine is already stop, print `Engine is already running!`
- \_\_str\_\_(): returns string `Engine type: <engine_type>, Horsepower: <horsepower>`

**Class 2: Car**

Attributes:
- brand (str): brand name (e.g. "Toyota", "Ford")
- model (str): car model
- engine (Engine): an Engine object

Methods:
- startCar(): starts the engine
- stopCar(): stops the engine
- carInfo(): prints both car and engine details. (e.g. `Toyota Supra with Engine type: V8, Horsepower: 335`)

Write a program to use both class to create car named **Tiger II** from **Henschel & Son** using **V12** engine with **690** horsepower. You must print the car info, start the engine twice, stop the engine twice then start the engine again.

Output:
```
Tiger II Supra with Engine type: V12, Horsepower: 690
Engine started.
Engine is already running!
Engine stopped.
Engine is already stopped!
Engine started.
```


