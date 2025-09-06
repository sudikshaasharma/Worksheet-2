# Q1
L = [11, 12, 13, 14]
# (i)
L.append(50); L.append(60); print("After append:", L)
# (ii)
L.remove(11); L.remove(13); print("After removal:", L)
# (iii)
print("Ascending:", sorted(L))
# (iv)
print("Descending:", sorted(L, reverse=True))
# (v)
print("Is 3 present:", 3 in L)
# (vi)
print("Length:", len(L))
# (vii)
print("Sum:", sum(L))
# (viii) 
odd_sum = 0
for i in L:
    if i % 2 != 0:
        odd_sum += i
print("Odd sum:", odd_sum)
# (ix) 
even_sum = 0
for i in L:
    if i % 2 == 0:
        even_sum += i
print("Even sum:", even_sum)
# (x) 
prime_sum = 0
for n in L:
    if n > 1:
        isprime = True
        for j in range(2, int(n**0.5) + 1):
            if n % j == 0:
                isprime = False
                break
        if isprime:
            prime_sum += n
print("Prime sum:", prime_sum)
# (xi)
prod = 1
for i in L:
    prod *= i
print("Product:", prod)


# Q2 
L = [11, 12, 13, 14]
s = 0
for i in L:
    s += i
print("Sum :", s)

# Q3 
p = 1
for i in L:
    p *= i
print("Product :", p)

# Q4 
arr = [[5, 5, 5], [5, 5, 5], [5, 5, 5]]
print(" array :", arr)


# Q5 
D = {1: 5.6, 2: 7.8, 3: 6.6, 4: 8.7, 5: 7.7}
D[8] = 8.8
del D[2]
print("Is 2 present:", 2 in D)
print("Length:", len(D))
val_sum = 0
for v in D.values():
    val_sum += v
print("Sum of values:", val_sum)
D[3] = 7.1
D.clear()
print("After clear:", D)


# Q6 
S1 = {10, 20, 30, 40, 50, 60}
S2 = {40, 50, 60, 70, 80, 90}
S1.add(55); S1.add(66)
S1.remove(10); S1.remove(30)
print("Is 40 in S1:", 40 in S1)
print("Union:", S1 | S2)
print("Intersection:", S1 & S2)
print("Difference:", S1 - S2)

# Q8 
import random, string
for _ in range(5):  # reduced to 5 for testing, can change to 100
    length = random.randint(6, 8)
    s = ""
    for i in range(length):
        s += random.choice(string.ascii_letters)
    print(s)


# Q9 
primes = []
for n in range(600, 801):
    isprime = True
    if n < 2:
        isprime = False
    else:
        for j in range(2, int(n**0.5) + 1):
            if n % j == 0:
                isprime = False
                break
    if isprime:
        primes.append(n)
print("Primes between 600-800:", primes)


# Q10 
nums = []
for i in range(100, 1001):
    if i % 7 == 0 and i % 9 == 0:
        nums.append(i)
print("Divisible by 7 and 9:", nums)


# Q11 
exam_st_date = (11, 12, 2025)
print("Exam start from: %i / %i / %i" % exam_st_date)


# Q12 
nums = [11, 12, 13, 14, 15]
for i in nums:
    divisors = []
    for j in nums:
        if j % i == 0:
            divisors.append(j)
    print(i, "=>", divisors)


# Q13 
positions = [(2, 3), (4, 5), (6, 7), (7, 8)]
even_x = []
for pos in positions:
    if pos[0] % 2 == 0:
        even_x.append(pos)
print("Even x positions:", even_x)


# Q14 
sensor_data = {1: 2.3, 2: 4.5, 3: 1.8, 4: 3.6}
above3 = []
for k, v in sensor_data.items():
    if v > 3.0:
        above3.append(k)
print("Sensors above 3.0:", above3)


# Q15 
received = {"MOVE", "TURN_LEFT", "TURN_RIGHT", "STOP"}
executed = {"MOVE", "TURN_LEFT", "STOP"}
print("Not executed:", received - executed)
