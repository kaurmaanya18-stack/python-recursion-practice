'''Q2. Count a particular digit
Write a recursive function that counts how many times a given digit appears in a number.
'''
def count_dig(n,d):
    if 0<=n<10:
        if d==n:
            return 1
        else:
            return 0
    else:
        if n%10==d:
            return 1+count_dig(n//10,d)
        else:
            return 0+count_dig(n//10,d)