'''Q4. Find the second-largest distinct element
Write a recursive function that finds the second-largest distinct number in a list.'''
def first_dist(l, m=None):
    if len(l) == 0:
        return m
    else:
        if m is None or m <= l[0]:
            m = l[0]
        return first_dist(l[1:], m)


def second_dist(l, m=None):
    if len(l) == 0:
        return m

    m1 = first_dist(l)

    if l[0] != m1:
        if m is None or l[0] > m:
            m = l[0]

    return second_dist(l[1:], m)


numbers = [10, 5, 20, 20, 8, 15]
print(second_dist(numbers))

