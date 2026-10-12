"""
제목(title) : 제어문(control statement)

내용(contents) :
- if, else
- 파이썬의 들여쓰기 (indentation in Python)
- elif
- while
- for i in range()

"""

# =============================
# 1. if, else
# =============================

'''
조건이 주어졌을 때 그 결과에 따라서 다른 프로그램 코드를 실행할 수 있도록 해주는 명령어입니다. 
조건의 결과가 True인 경우에는 if 아래에 있는 프로그램 코드를 실행합니다. 
결과가 False인 경우에는 else로 내려가 그 아래의 프로그램 코드를 실행합니다. 
이때, 실행되는 코드의 앞에는 반드시 들여쓰기를 해야 합니다.

This command allows you to execute different program codes based on the answer to a given condition.
If the answer to the condition is True, the code beneath the if statement is executed. 
If the answer is False, it moves down to else and executes the code beneath it. 
At this time, the code being executed must have an indentation in front of it.
'''

num = 8
if num > 5:
    print("Greater than 5")
else :
    print("Less than 5")
    
# 변수 num의 숫자에 따라 num > 5 조건의 결과가 바뀌게 됩니다.
# 그리고 그 결과에 따라 화면에 "Greater than 5" 또는
# "Less than 5" 둘 중 하나가 출력됩니다.
# The response to the condition num > 5 changes depending on the value of the variable num.
# And depending on that response, either "Greater than 5" or 
# "Less than 5" will be printed on the screen.


# =============================
# 2. 파이썬의 들여쓰기 (indentation of Python)
# =============================
'''
파이썬에서는 하나의 묶음으로 실행되는 코드(코드 블록)를 구분할 때 들여쓰기를 사용합니다. 
따라서 if나 else 문 아래에서 동일한 코드 블록에 속하는 줄들은 반드시 동일한 크기로 들여쓰기를 해야 합니다.
In Python, indentation is used to separate code blocks (groups of code executed together). 
Therefore, lines belonging to the same code block under an if or else 
statement must use the exact same level of indentation.
'''

money = 5000

if money >= 2600 :
    print ("Buy a drink")
    print("change:", money-2600)
#print("change:", money-2600)
# 위의 print() 코드는 현재 들여쓰기가 되어 있지 않습니다.
# 즉, if문에 포함되지 않고 혼자 실행되는 단독 코드라는 뜻입니다.
# 이 상태에서 주석을 풀고 코드를 실행하면, 
# if문과 else문 사이의 흐름이 끊어지면서 SyntaxError(구문 오류)가 발생하게 됩니다.
#print("change:", money-2600)
# The print() code above does not have any indentation.
# This means it runs independently and is not part of the if statement.
# If you uncomment this line, 
# it breaks the connection between the if and else statements, 
# which triggers a syntax error.
else:
    print("Cannot buy drink")


# =============================
# 3.elif
# =============================

'''
if와 else를 사용할 때는 조건의 결과가 True 또는 False로만 나뉘기 때문에, 
프로그램이 선택할 수 있는 경로가 두 가지뿐입니다. 
그래서 선택지를 늘리려면 if나 else 내부에 또 다른 if/else를 중첩해서 사용해야 했습니다. 
하지만 이 방식은 들여쓰기가 깊어져서 코드가 읽기 어려워집니다.
"When using if and else, the program only has two pathways
because the condition evaluates to either True or False. 
To add more choices, I had to nest another if/else block inside the existing ones. 
However, this increases the indentation, making the code much harder to read."
'''

'''

'''
menu = "2a"

if menu == "1" :
    print("BigMac Combo Meals")
elif menu == "2a" :
    print("Double Quarter {onder with Cheese")
elif menu == "2b":
    print("DOuble Quarter Pounder with Cheese and Bacon")
else:
    print("Fillet-O-Fish")
    
    
# =============================
# 3.While 반복문(repetitive statement)
# =============================

'''
반복문이란 특정 조건에 따라 동일한 코드를 반복해서 실행하는 명령어를 말합니다.
그중 while 반복문은 주어진 조건이 참(True)인 동안 하위 코드를 계속해서 반복하는 명령어입니다.
Loops are instructions that repeatedly execute the same block 
of code based on a specific condition. 
Among them, the while loop is a statement that keeps running 
its underlying code as long as the given condition remains True.
'''
n = 4
k = 1
while k <= n :
    print(k)
    k = k + 1
    
'''
빈복하는 도중에 반복문을 강제로 멈추고자 할 때는
break 명령어를 사용해줍니다
If you want to force a loop to stop while it is running, 
you can use the break statement.
'''

#예시: 1부터 시작해서 모든 정수를 더해나갑니다.
#   이때 숫자의 합이 n보다 커지면 반복을 멈추고,
#   그때까지의 합을 화면에 출력하는 코드를 작성해 봅시다.
# Example: Start from 1 and keep adding all subsequent integers.
#   If the sum becomes greater than n, stop the loop 
#   and write a code to print the total sum on the screen.

n = 7
k = 1
b = 0

while b <= n:
    b = b + k
    k = k + 1
    
print (b)

n = 7
k = 1
s = 0

while k <= n :
    s = s + k
    k = k + 1
    
    
    if s >= n :
        break
print (s)


#================
#4.for 반복문 (for loop)
#================
'''
반복문이란 조건에 따라 동일한 프로그램 코드를
계속해서 실행하는 명령어를 가르킵니다.
그중 for 반복문은 반복문 안에 항목이
이는 값(문자열, range()등)이 주어쪘을 때, 그 값을 하나 씩
가져오면서 반복하는 반복문입니다.
qhile 밤복문과의 가장 큰 차이점 은 반복하는 횟수가 
정해져있다는 점입니다 .
'''
#for 반복문과 문자열 값을 사용하는 예시
word = "welcome"
for c in word :
    print(c*3)
    
#for 반복문과 range()를 사용하는 예시
for i in range(5) :
    print(i)



#======================
# 5-1. range()
#======================

'''
파이싼의 range() 함수는 수열(나란히 놓인 숫자)을 작성하는 함수입니다.
솰호 안데 입력하는 값에 따라서 그 결과가 다르게 출력됩니다.
'''

n = 7
for j in range(n) :
    print(k, end=" ")
    print()
#range() 괄호 안에 숫자가 하나만 이쓴 경우에는 
#ㅐ 부터 시작해서 n-1까지의 정수를 하나 씩 출력합니다.
# (n은 수열에 포함되지 않습니다) 

a = 3
b = 9
for j in range(a, b) :
    print (k, end= "")
print()
#range() 괄호 안에 숫자가 두개 있는 경우에는
#a부터 시작해서 b-1까지의 정수를 하나씩 출력합니다.
#(b은 수열에 포함되지 않습니다)

a = 3
b = 9
c = 2
for m in range(a, b, c):
    print(m, end="")
#range() 괼호 안에 숫자가 세 개 ㅇ;ㅆ는 경우에는
# ㅁ 부터 시작해서 b-1까지의 정수들 중 c씩 커지는 숫자만 가져옵니다. 
# (b은 수열에 포함되지 않습니다)
