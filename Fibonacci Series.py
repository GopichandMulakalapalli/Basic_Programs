# Write a Program to Print Fibonacci Series
# Fibonacci Series : It’s a unique sequence where the next number is the sum of previous two numbers.
a=0
b=1
print(a)
print(b)
for i in range(2,10):
    nextterm=a+b
    print(nextterm)
    a=b
    b=nextterm
# sum of Fibinacci Series: print(nextterm)


