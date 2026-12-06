import primelist

left = int(input())
right = int(input())
for n in primelist.prime_list(left, right):
    print(n)
