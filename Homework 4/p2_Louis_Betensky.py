import itertools as it
import functools as ft

mod = 2 ** 32
a = 22695477
c = 1

def rnd_gen(x0 : int, n : int):
    '''
    produces first n values in a random list of numbers
    similarly to the iterator class, i starts at 0 so infinite generation happens if the n is lower, as asked in the assignment
    '''
    i = 0

    while i != n:
        value = ((a * x0) + c) % mod
        yield value
        x0 = value
        i += 1

#problem 2a
#originally just had it check for the condition to be met and if it didn't make a brand new tuple, but this ended up giving a lot of repeat values so re-edited it to make the results look more random while still fitting the instruction
def gen_rndtup(m : int):
    '''
    creates infinite sequence of tuples where the two values are genned by rnd_gen(1, -1)
    takes the a custom modulus that is applied after a number is generated
    yields tuple of two values generated via rnd_gen(1, -1), incrementing the second value with next if it is less then the first
    '''
    gen = iter(rnd_gen(1, -1)) 

    #Currently checks a first trial number, then if b is too small, rerolls just b.  Might reroll both but am not sure if this is worth the gamble on the time it can take
    for x in gen:
        val1 = x % m
        val2 = next(gen) % m
        while not ((0 <= val1) and (val1 <= val2) and (val2 < m)):
            val2 = next(gen) % m
        yield (val1, val2)
        
#problem 2b
def first_8_gen(gener) -> list:
    '''
    Generates the first 8 tuples from gen_rndtup that add up to at least 6
    takes the generator as input so others can be used but meant for gen_rndtup()
    '''
    return list(it.islice(it.filterfalse(lambda x: x[0] + x[1] < 6, gener), 8))

gen = gen_rndtup(10)
print("\nProblem 2b Results: " + str(first_8_gen(gen)))

#problem 2c
def seperate_calls(qty: int) -> list:
    tup_list = []
    #Gen expressions, moding by 101 since the assignment says <= 100 as upper bound
    a = (a % 101 for a in rnd_gen(1, -1))
    b = (b % 101 for b in rnd_gen(2, -1))
    
    #as we are now using two seperate generators and not just taking the next values of one, I am not using the next(b) only shortcut I did before
    #Instead just checking the next values of both generators, having them match pace.
    ctr = 0
    for i in zip(a, b):
        if i[0] > i[1]:
            continue
        elif ctr == qty:
            break
        else:
            tup_list.append(i)
            ctr += 1

            
    return tup_list

print("\nProblem 2c Results: " + str(seperate_calls(8)))

#problem 2d
'''
Just realized we didn't need any thing to be a function besides part a so
simply wrote a single line to achieve the assignment
This does as the assignment says, displaying the first 10 nums between 0 and 100 that are dividable by 13
we first generate the number, then use a lambda expression to mod it by 100, keeping it under 100, using the map function
next we use the filter function with that result to throw out any values not divisible by 13
then we simply use the islice function to only recieve the first 10
'''
nums = it.islice(filter(lambda x: x % 13 == 0, map(lambda x: x % 100, rnd_gen(1, -1))), 10) 
print("\nProblem 2d results: " + str(list(nums)))

#problem 2e
tups = list(it.islice(filter(lambda x: x[0] + x[1] >= 5, gen_rndtup(10)), 10))
#result = ft.reduce(lambda x, y: (x[0] + y[0], x[1] + y[1]), tups) Originally did both on one line, then reread the assignment and saw I forgot map()
resulta = ft.reduce(lambda x, y: x + y, map(lambda x: x[0], tups))
resultb = ft.reduce(lambda x, y: x + y, map(lambda x: x[1], tups))
result = (resulta, resultb)
print("\nProblem 2e results: ")
print("Seperate Tuples are: " + str(tups))
print("Together they are: " + str(result))

print("\nLouis Betensky")