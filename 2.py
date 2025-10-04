def func(d):
    d={k for k in d.keys()}
    return d & {'b','c','d'}

dict1={'a':1,'b':2,'c':3}
print(func(dict1))