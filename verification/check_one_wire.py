for n in range(2,100):
    c=n//2
    for d in (c,n-1-c):
        busy=set()
        for s in range(1,d+1):
            for i in range(1,s+1):
                t=d-s+i
                assert 1<=t<=d and (i,t) not in busy
                busy.add((i,t))
            assert t==d
    assert max(c,n-1-c)==n//2
print('Both directed schedules pass for lengths 2 through 99')
