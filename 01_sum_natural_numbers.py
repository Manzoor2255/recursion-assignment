#sum of natural numbers using recursion
def sum_natural(n):
    if n <= 1:
        return n
    return n + sum_natural(n - 1)

x=int(input("Enter a number upto which you want to find the sum: "))
print(f"The sum of natural numbers upto {x} is : {sum_natural(x)}")

#Boundary test
print(f"Boundary test (n = 1): {sum_natural(1)}")