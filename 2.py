a = 10 
b = 10

if(a is b):
    print("line 1 - a and b have same identity")
else:
    print("line 1 - and b are not same")

if(id(a) == id(b)):
    print("line 2 - a and b have same identity")
    print("id - A",id(a))
    print("id - B",id(b))
else:
    print("line 2 - a and b are not same")

b = 30
if(a is b):
    print("line 3 - a and b have same identity")
    print("id - A",id(a))
    print("id - B",id(b))
else:
    print("line 3 - a and b are not same")
    print("id - A",id(a))
    print("id - B",id(b))

if(a is not b):
    print("line 4 -a and b are not same" )
else:
    print("line 4 -a and b are  same" )