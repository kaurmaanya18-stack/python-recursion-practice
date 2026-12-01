'''Q3. Find the digital root using recursion
Given a positive integer, repeatedly add its digits until only one digit remains.'''
def dig_rt(n):
    a=str(n)
    s=0
    for i in a:
        s+=int(i)
    if len(str(s))==1:
        return s
    else:
        return dig_rt(s)