# Recursion and Lambda Function
l = [1,2,3,4,5]
squares = (lambda x:x*x,l)
print(squares)

addition = lambda x,y:x+y
print(addition(10,20))

# filter
nums = [1,2,3,4,5,6,7,8]
even = filter(lambda x: x%2==0,nums)
print(even)
print(list(even))

# map
multiplication_by_2 = map(lambda x: x*2,nums)
print(list(multiplication_by_2))

m = (lambda x: x*2,nums)  # without map
print(list(m))

# reduce
from functools import reduce
addition = reduce(lambda x,y: x+y, nums)
# conditional statement using lambda
nums = [1,2,3,4]
even_odd = map(lambda x :'even' if x%2==0 else 'odd' , nums) # we can take both if else in same line
print(list(even_odd))