"""
제목(title) : 자료형 (Data Types)

내용(contents)
- 숫자 자료형 (int, float)
- 문자열 자료형 (str)
- 인덱스 (index)
- 불 자료형 (bool)

"""

# =====================
# 1. 숫자 자료형 (int, float)
# =====================

num = 47          #정수 integer (int)
dec = 12.57       #부동소수점수 floating point (float)

# =====================
# 2. 숫자 자료 연산 (str)
# =====================

print ("4 + 6 = ", 4 + 6)    # 덧셈 (addition)
print ("4 - 6 = ", 4 - 6)    # 뻴셈 (subtraction)
print ("4 * 6 = ", 4 * 6)    # 곱셈 (multiplication)
print (" 4 / 6 = ", 4 / 6)   # 나눗셈 (division)

print ("10 ** 3 =", 10 ** 3) # 거듭제곱(exponentiation operation) (10 의 3 제곱; 10 * 10 * 10) 
print ("8 % 3 = ", 8 % 3 )   # 모듈러 연산(modulo operation)(나눗셈의 나머지(the remainder of the division)) 
print (" 7 // 3 = ", 7 // 3) # 몫 연산(floor division; 나눗셈의 몫(the quotient of the division)) 
print ()


# =====================
# 3. 문자열 자료형 (string data type)
# =====================

name = 'Eric'
work = "TheRgorith"

# =====================
# 4. 문자열 자료 연산 (string operation)
# =====================

print("'hi' + 'me' = ", 'hi' + 'me')              # 문자열 합치기    (adding string)
print (" ' hello' * 2 = ", "hello" * 2)           # 문자열 반복하기   (repeating string)


# =====================
# 5. 인덱스
# =====================

word = "portfolio"

print(word[0])         # word 문자열의 첫 번째(인덱스 0) 글자 불러오기 (bring the first number of word(index0))
print(word[3])         # word 문자열의 네 번째 글자 불러오기         (bring the fourth number of word)
print(word[-1])        # word 문자열의 뒤에서 첫 번째 글자 불러오기    (bring the first number from left of word)

print( word[0:4])      # word의 인덱스 0 글자부터 인덱스 4 글자까지 가져오기 (bring the index 0 of word to index 4 of word)
                       # (단, 인덱스4 글자는 포함돼지 않음)(but index 4 of the word is not included)
print( word[:4])       # word의 처음부터 인덱스 4 글자 까지 가져오기 (from the first letter of word, bring the letter until index 4)
print( word[4:])       # word의 인덱스 4 글자부터 마지막까지 가져오기 (from the index 4 of the word, bring until the end of the word)

# =====================
# 6.불 자료형
# =====================
response = True # "네" 를 나타내는 불 값(the bool that shows yes)
response = False# "아니오" 를 나타내는 불 값 (the bool that shows no)




# =====================
# 7.비교 연산자(<, > 등)
# =====================

print (3 < 7)       # 3은 7 보다 작나요? (Is 3 smaller than 7?)
print(8 <= 4)       # 8은 4보다 작거나 4와 같나요?(Is 8 smaller than 4 or equal to 4?)
print (6 > 10)      # 6은 10 보다 큰가요?(Is 6 bigger than 10?)
print (9 >= 1)      # 9는 1보다 크거나 같나요?(Is 9 bigger than 1 or equal to 1?)
print( 5 == 5.0)    # 5는 5.0과 같나요?(Is 5 same as 5.0?)
print(4.9 != 4.999) # 4.9는 4.999와 같지 않나요?(Is 4.9 different from 4.999?)

num = 6
print(3 < num < 10) #num의 값이 3 초과, 10 미만인가요?(is num's number bigger than 3 and smaller than 10?)
print()

# =====================
# 8.논리 연산자 (and, or, not)
# =====================

traffic_color = "GREEN"
is_crossing = False
print( traffic_color == "GREEN " and is_crossing == False)
# 설명(explanation): 
# 신호등이 초록불이고, 사람이 길을 건너고 있지 않다면
# 자동차는 앞으로 갈 수 있습니다.(if the traffic light is green and if nobody is crossing the road, the car could go forward.)
# 다만, 두 조건 중 하나라도 False가 되면
# 자동차는 앞으로 갈 수 없습니다.(If at least one of the condition is False, the car can't go forward)
traffic_color = "RED"
is_crossing = False
print(traffic_color == "GREEN" and is_crossing == False)
#and(논리곱) 연산자는 주어진 두 조건이 모두 True인 경우에만
#전체 결과값이 나오게 되는 연산자 입니다.(and operator is a operator that makes the whole answer comes out when both condition is true.)

james = "coffee"
print( james == "cofee" or james == "cola")
# 설명(explanation):
# James가 마시고 싶은 음료수가 커피 또는 콜라인지 물어봅니다.
# 둘중 하나라도 True라면, 전체 질문의 답이 True가 됩니다.(Or operator asks if the drink that James wants to drink is coffee "or" cola.
# The answer of the question becomes true if at least one of the question is true.)
Kevin = "juice"
print( Kevin == "cofee" or Kevin == "iced tea")
# or (논리합) 연산자는 주어진 두 조건 중 하나라도 True라면
# 전체 결과값이 True가 되며, 둘다 False인 경우에만 False가 됩니다.(When we use or operator, if only one of the answers of the condition is true,
# the whole answer become true and it becomes False only when both conditions are False.)

print( not True)
# not(논리부정) 연산자는 주어진 조건의
# 결과에 반대되는 결과값을 줍니다.(not operator gives us the answer oposit of the condition)


# =====================
# 9. 특수 연산자(in)
# =====================

print ("y" in "python")
# "Y" 라는 문자열 값이 "python" 이라는 문자열의
# 일부인지를 확인하는 조건문입니다.
# in 연산자는 왼쪽에 주어진 값이 오른쪽 값의
# 일부라면 (오른쪽 값에 포함되어 있다면) True가 됩니다(in is a operator that checks if the left side's string or alphabet is included in the right side.)
print ("ko" in "welcome")

 









