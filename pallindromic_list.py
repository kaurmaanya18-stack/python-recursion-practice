def pallindromic_list(l,k=0):
    if len(l)==0 or len(l)==1:
        return True
    else:
        if l[0]==l[-1]:
            return True and pallindromic_list(l[1:-1])
        else:
            return False and pallindromic_list(l[1:-1])
