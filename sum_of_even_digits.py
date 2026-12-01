'''1. Sum of even digits
Write a recursive function that returns the sum of all even digits in a number.
Example: 48271 → 14'''
def sum_of_dig_ev(n):
    if n==0:
        return 0
    else:
        if (n%10)%2==0:
            return n%10+sum_of_dig_ev(n//10)
        else:
            return 0+sum_of_dig_ev(n//10)
        