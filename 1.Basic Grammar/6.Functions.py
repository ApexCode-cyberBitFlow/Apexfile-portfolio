"""
제목(title): 함수(functions)

내용(contents)


- 함수란? (What is a function?)

- 파이썬에서 함수 정의 (Defining functions in Python)

- 함수 호출 (Calling functions)

- 매개변수란? (What is a parameter?)

- return문이란? (What is a return statement?)


작성자: ApexCode-cyberBitFlow
"""

#============================================
# 1. 함수란? / What is a function?
#============================================
'''
프로그래밍에서 함수란 특정 기능(코드)을 따로 분리해둔 것을 가리킵니다.

자판기를 생각해 봅시다. 자판기는 돈을 넣고 버튼을 누르면 자판기가 계산을 
하고 구매한 물건을 선택해 아래로 내려주면 나오는 곳에서 그 물건을 가져갈 수 있습니다.

함수 역시 이와 같습니다. 함수도 데이터(돈)를 함수에 입력하면 정해진 작업(계산 및 선택)을 
하고 그 결과물(물건)을 우리에게 돌려줍니다.
'''
'''
In programming, a function refers to a block of code separated out to perform a specific task.

Think of a vending machine. When you put in money and press a button, the machine processes the payment, 
selects the item you bought, and drops it down so you can take it from the dispenser.

A function works the exact same way. When you input data (money) into a function, it performs a set task 
(processing and selection) and returns the result (the item) back to you.
'''

# ============================
# 2. 파이썬에서 함수 정의 / Defining functions in Python
# ============================
'''
함수를 만드는 것을 "함수 정의"라고 합니다.
파이썬에서 함수를 정의할 때는
def <함수 이름>(<매개변수>):
    <함수 내용>
형식으로 작성합니다.
'''
'''
Creating a function is called "function definition."
In Python, you define a function using the following format:
def <function_name>(<parameters>):
    <function_body>
'''
def multiply(a, b) :
    c = a * b
    return c


# ============================
# 3. 파이썬에서 함수 호출 / Calling functions in Python
# ============================
'''
정의된 함수를 호출(사용)할 때는 함수 이름과 괄호를 작성하고 괄호 안에 매개변수의 값으로 사용될 값을 입력합니다.
단, 괄호 안의 값은 함수 정의에서 작성한 매개변수의 개수와 일치해야 합니다.
'''
'''
To call (use) a defined function, write the function name followed by parentheses, and enter the values to be used for the parameters inside the parentheses.
However, the number of values inside the parentheses must match the number of parameters specified in the function definition.
'''
k = 3
p = 7
ret = multiply(k, p) # multiply() 함수 호출 / Call the multiply() function
print(ret)


#===========================
# 4. 매개변수란? / What is a parameter?
#===========================
'''
매개변수(parameter)란 함수 밖에서 들어오는 값을 받아서 함수 안에서 처리할 수 있도록 해주는 변수를 가리킵니다.
매개변수는 일반적인 변수와는 다르게 매개변수를 괄호 안에 선언(작성)할 때는 값을 별도로 입력하지 않습니다.
매개변수는 함수를 호출할 때 그 값을 입력받으며 매개변수를 통해 함수 안으로 들어오는 값을 인자(전달 인자, argument)라고 합니다.
'''
'''
A parameter is a variable that receives values passed from outside the function so they can be processed inside it.
Unlike regular variables, you do not assign a separate value to parameters when declaring (writing) them inside the parentheses.
Parameters receive their values when the function is called, and the actual values passed into the function through parameters are called arguments.
'''
def multiply(a, b) : # a와 b는 매개변수(parameter)입니다. / a and b are parameters.
    c = a * b
    return c

k = 6
p = 8
ret = multiply(k, p) # k(6)와 p(8)라는 인자가 multiply() 함수 안으로 들어가게 됩니다.
# The arguments k(6) and p(8) are passed into the multiply() function.


#===========================
# 5. return문이란? / What is a return statement?
#===========================
'''
함수에서 return문이란 return 명령어로 시작하는 한 줄의 코드를 가리킵니다.
return 명령어는 함수 안의 값을 함수 밖으로 내보내는 역할을 하며, 
동시에 함수가 끝나는 지점을 나타내는 역할을 합니다.
'''
'''
In a function, a return statement refers to a line of code that starts with the return keyword.
The return keyword sends a value from inside the function back out, 
and at the same time, marks the point where the function ends.
'''

def multiply(a, b) :
    c = a * b
    return c 
    d = a + b 
# return문 아래에 작성된 코드는 실행되지 않습니다. 
# Code written below the return statement will not be executed.

'''
return 명령어는 한 번에 하나의 값만을 함수 밖으로 내보낼 수 있습니다. 
만약 여러 개의 값을 함수 밖으로 내보내고 싶다면
튜플(tuple) 자료형을 사용하면 됩니다.
'''
'''
The return keyword can only send one value out of a function at a time. 
If you want to return multiple values from a function, 
you can use the tuple data type.
'''

def sample(a, b, c) :
    return a * 3, b * 7, c * 10

ret = sample(4, 9, 2)
print(ret)
