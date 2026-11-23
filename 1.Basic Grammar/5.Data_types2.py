"""
제목: 자료형(Data types2)

내용(content)
- 리스트와 튜플 (list, tuple)

    > 리스트란?(list)
    > 리스트 항목 추가/수정 (append, extend, remove, pop, del, etc)
    > 리스트 항목 삭제 (remove, pop, del, etc)
    > 튜플이란? 리스트 와의 차이 (tuple vs list)
    
- 딕셔너리 (dictionary)
    > 딕셔너리란? key 와 value란?(dictionary)
    > 딕셔너리 항목 추가/수정 
    > 딕셔너리 항목 삭제 (del, pop,etc)
- 세트(set)
    > 세트란? (set)
    > 한집합(union)과 교집합(intersection), 차집합(difference)
  
  
  
  
  
  
작성자: ApexCode-cyberBitFlow  
    
"""

#===================================================
# 리스트와 튜플 (list, tuple)
#===================================================

# 리스트란?(list)
'''
프로그래밍에서 리스트란 여러 값을 한 번에 관리할 수 있도록  해주는 자료구조를 가리킵니다. 
이 때, 리스트 안에 들어간 값을 '항목(element)' 이라고 부르며,
각 항목에는 자기 위치를 나타내는 숫자인 '인덱스(index)' 번호가 있습니다.
파이썬에서는 리스트를 작성할 때 [] 괄호를 사용하며, 
각 항목은 사이사이에 쉼표 , 기호를 넣어 구분해줍니다. 

(In programming, a list is a data structure 
that allows you to manage multiple values 
at once. Each value stored inside a list is
called an element, and every element is assigned a 
numerical position known as an index. In Python, lists are 
defined using square brackets [], with individual elements 
separated by commas ,.)
'''


# 문자열 항목을 지닌 리스트의 예시
names = ["James", "Kevin", "Mark"]

print(names[1])   #names리스트의 인덱스 1의 항목인 "Kevin"





# 리스트 항목 추가/수정 (append, extend, remove, pop, del, etc)
'''
리스트에 항목을 추가할때는 + 연산이나 * 연산을 사용하거나 
append() 또는 insert() 함수를 사용합니다
'''
a = [5, 8, 3]
b = a + [7]      # + 연산을 사용하는 추가


c = a * 3       # * 연산을 사용하는 추가
print(c)



a.append(10)  # append() 함수는 <리스트>.append (<추가할 값>) 순서로 작성
print(a)      # append() 함수는 리스트의 맨 끝에 추가합니다

a.insert(0,99)# insert()함수는 <라스트>.append(<인덱스>, <추가할 값>) 순서로 작성
print(a)      # 원하는 위치에 값을 추가합니다. 

'''
리스트에서 특정 항목 값을 다른 값으로 수정할 때는
인덱스 번호를 사용해 새로운 값을 할당(저장)해 줍니다.
'''


k = ["Billy", "Luke", "Sam"]
k[2] = "Samuel"
print(k)

# > 리스트 항목 삭제
'''
인덱스 번호를 사용해 항목을 삭제 할때는 del 명령어를 사용합니다.
'''

names = ["Sally", "Vikky", "Winnie"]
del names[1]
print(names)

'''
항목 값을 찾아서 삭제할 때는 remove() 함수를 사용합니다.
단, 같은 항목이 여러 개 있으면 remove()는 먄 처음 나오는 값 하나만 삭제하며,
삭제할 항목 값이 리스트에 없다면 오류가 발생합니다.
'''

names = ["Sally", "Vikky", "Winnie"]
names.remove("Sally")     #remove() 함수는 <리스트>.remove(<삭제할 값>) 순서로 작성 
print(names)





'''
항목 값을 리스트에서 빼서 다른 변수에 할당(저장)할 때는 pop()함수를 사용합니다
이 때, 괄호 안에 인덱스 번호가 있다면 해당 인덱스 번호의 항목 값을 빼오고
인덱스 번호가 없다면 리스트 맨 끝의 항목 값을 빼옵니다. 
'''

names = ["Sally", "Vikky", "Winnie"]
s = names.pop()   # pop() 함수는 <리스트>.pop(<인덱스>) 순서로 작성
print(names, s)   # pop() 으로 빼낸 항목 값은 다른 변수에 할당(저장)할 수 있습니다.




# > 튜플이란?

'''
튜플(tuple)은 리스트와 동일하개 여러 값을 한 번에 관리항 수 있도록 해주는
저료구조의 일종입니다. 리스트와는 달리 () 괄호를 사용합니다. 
쉼표 , 기호로 항목을 구분하여 각 항목애는 인덱스 번호가 있습니다. 

튜플은 리스트와 마찬가지로 + 또는 * 연산은 가능하지만, 
튜플 안의 항목 값을 수정하거나 삭제하는 것은 불가능 합니다.
'''

names = ("Tim", "Charles", "Bob")
print(names[0])

'''
파이썬에서 하나의 변수에 여러 값을 저장 하려고 하면
그 모든 항목을 하나의 튜플 형태를 묶어 저장하게 됩니다. 
'''
p = 4,0,2
print (p)



#============================
#2. 딕셔너리 (dictionary)
#============================

#> 딕셔너리란? key 와 value란?(What is dictionary? what is key and value?)
'''
딕셔너리란 리스트나 튜플과 비슷하게 하나의 변수에 여러 값을 저장할 수 있는 자료구조입니다.
딕셔너리는 리스트/튜플과 달리,저장된 항목에 순서가 없기 때문에 인덱스 번호가 없고,
그 대신 key 를 활용하여 항목을 value값을 저장할 수 있습니다.
(즉, key값이 인덱스 번호의 역할을 하게 됩니다.)
딕셔너리는 {} 괄호를 사용하며, 각 항목은 key:value 형테로 이루어져 있습니다.
(A dictionary is a data structure that stores multiple 
values in a single variable. Unlike lists and tuples,
which rely on numbered positions, dictionaries pair each 
value with a unique key that acts like a custom label. 
You define a dictionary using curly braces {} with items written 
in a key: value format.)
'''

conv = {"cola": 1000, "cider": 1200, "water": 800}
print(conv["cola"])  # key 값 "cola"에 해당하는 value 값 1000을 불러옵니다. 
# ( bring the value 1000 that corresponds to the key )

#> 딕셔너리 항목 추가/수정
'''
딕셔너리 값에 새로운 key:value 항목을 추가하려면
기존에 없던 key값에 새로운 value값을 저장하여 
추가할 수 있습니다
(To add a new key:value pair to a dictionary,
you can assign a value to a key that doesn't already exist.)
'''

conv = {"cola": 1000, "cider": 1200, "water": 800}
conv["coffee"] = 1500  # 새로운 key값 "coffee"에 value값 1500을 저장하여 항목을 추가합니다.(To add a new key:value pair, 
print(conv)#we assign the value 1500 to the new key "coffee".)



'''
key값이 이미 존재하는 경우에는 기존 key값에 새로운 value값을 저장하여
기존 value값을 수정할 수 있습니다.
(If the key already exists, you can update its value 
by assigning a new value to that key.)
'''

conv = {"cola": 1000, "cider": 1200, "water": 800}
conv["cola"] = 2000  # 기존 key값 "cola"에 새로운 value값 2000을 저장하여 기존 value값 1000을 수정합니다.
print(conv)


'''
딕셔너리에서 value는 어떤 형태의 자료를 사용하더라도 문제가 없습니다만,
key값의 경우, 리스트는 key로 사용할 수가 없습니다. 
(리스트는 수정이 가능합나다. 집 열쇠가 모양이 바뀔수가 있다면 열쇠 역할을 할수있을까요? 없겠죠? 
key값은 수정이 불가능해야합니다. 따라서 리스트는 key값으로 사용할 수 없습니다.)
(dictionaries can store values of any data type, but keys must be immutable.
This means that lists cannot be used as keys, since they can be modified after creation.
If house keys could change shape, they wouldn't be able to function as keys. 
Therefore, lists cannot be used as keys.   )
'''





# > 딕셔너리 항목 삭제 (del, pop,etc)
'''
딕셔너리 값애서 key:value 항목을 삭제할 때는 del 명령어외
함께 삭제하고하는 항목의 key값을 입력합니다. 
(To delete a key:value pair from a dictionary, 
you can use the del command followed by the key 
of the item you want to remove.)
'''

conv = {"cola": 1000, "cider": 1200, "water": 800}
del conv["cider"]  # del 명령어를 사용하여 key값 "cider"에 해당하는 key:value 항목을 삭제합니다.
print(conv)




#============================
# 3. 세트
#============================

# > 세트란?
'''
파이썬의 세트(set)는 중복되는 항목을 허용하지 않는 집합 자료 구조입니다.
1)세트는 특성 상 중복되는 값을 허용하지 않기 때문에
  여러 개의 같은 값을 입력하더라도 하나만 저장이 됩니다.
2)세트 안의 항목에는 순서가 없으므로 인덱스 번호를 사용해 
  특정 항목을 읽어오는 것이 불가능합니다. 
(A set in Python is a collection data structure that does not allow duplicate items.
1) Because sets do not allow duplicate values by nature, only one 
  is stored even if you enter the same value multiple times.
2) Items in a set are unordered, so you cannot access a specific 
item using an index number.
)
'''
my_numbers = set()      # 비어있는 세트 만들기
my_numbers.add(5)       # 세트에 추가하기
print(my_numbers)
my_numbers.add(5)
my_numbers.add(5)
print(my_numbers)

my_numbers.update([1,2,3,4,5])
print (my_numbers)
my_numbers.discard(4)
print(my_numbers)


# > 합집합(union), 교집합(intersection), 차집합(difference)
'''
합집합(union)이란, 두 개의 세트에 있는 모든 항목을 하나로 합치는 연산
'''

a = set([1,2,3])
b = set([3,4,5])
print(a|b)           # {1,2,3,4,5}

'''
교집합(intersection)이란, 두 개의 세트에서 겹치는 항목을 찾는 연산
'''

a= set([1,2,3])
b= set([3,4,5])
print(a & b)        # {3}

'''
차집합(difference)이란, 하나의 세트에는 있으나, 다른 세트에는 없는 항목을 찾는 연산
'''

a = set([1,2,3])
b = set([3,4,5])
print(a - b)        # {1,2}                  
