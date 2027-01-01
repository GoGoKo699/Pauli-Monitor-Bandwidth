"""Exhaust every hidden and visible binary error space on up to two qubits."""
from itertools import product

def spaces(n):
    seen={frozenset([0])}
    queue=list(seen)
    for s in queue:
        for x in range(4**n):
            h=s.union(x^y for y in s)
            if h not in seen:
                seen.add(h)
                queue.append(h)
    return seen

def dim(s):
    assert len(s)&(len(s)-1)==0
    return len(s).bit_length()-1

def radical(n,s):
    def commute(x,y):
        return (((x>>n)&y)^((y>>n)&x)).bit_count()%2==0
    return {x for x in s if all(commute(x,y) for y in s)}

def clean(n,s):
    return n-(dim(s)+dim(radical(n,s)))//2

total=0
for n in (1,2):
    all_spaces=spaces(n)
    for s,t in product(all_spaces,repeat=2):
        if not t<=s:
            continue
        b=clean(n,s)
        r=radical(n,s)
        for m in range(dim(s)-dim(t)+1):
            reachable=max(clean(n,h) for h in all_spaces if t<=h<=s and dim(s)-dim(h)<=m)
            bound=min(clean(n,t),b+m,b+(dim(r)-dim(t&r)+m)//2)
            assert reachable==bound, (n,s,t,m,reachable,bound)
            total+=1
print('Nested spaces and budgets checked:',total)
print('OK')
