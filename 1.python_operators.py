'''Arithmetic Operator
------------'''
a=7
b=3
print("a+b:",a+b)#a+b: 10
print("a-b:",a-b)#a-b: 4
print("a*b:",a*b)#a*b: 21
print("a/b:",a/b)#a/b: 2.3333333333333335
print("a//b:",a//b)#a//b: 2
print("a%b:",a%b)#a%b: 1
print("a**b:",a**b)#a**b: 343

'''Comparison Operator
-------------'''
c=70
d=80
print("c<d:",c<d)#c<d: True
print("c>d:",c>d)#c>d: False
print("c<=d:",c<=d)#c<=d: True
print("c>=d:",c>=d)#c>=d: False
print("c==d:",c==d)#c==d: False
print("c!=d:",c!=d)#c!=d: True

'''Assignment Operator
-------------'''
e=70
e+=30
print("e+=30",e)#100
e-=30
print("e-=30",e)#70
e*=30
print("e*=30",e)#2100
e/=30
print("e/=30",e)#70.0
e//=30
print("e//=30",e)#2.0
e%=30
print("e%=30",e)#2.0
e**=30
print("e**=30",e)#1073741824.0


'''Logical Operator
-------------'''
x=100
y=50
print("x%20==0 and y%20==0:",x%20==0 and y%20==0)#False
print("x%20==0 or y%20==0:",x%20==0 or y%20==0)#True
print("not x%20==0:",not x%20==0)#False
print("not y%20==0:",not y%20==0)#True

'''Membership Operator
-------------'''
s="python"
print("'y' in s:",'y' in s)#True
print("'o' not in s:",'o' not in s)#False
l=[1,2,3,4]
print("1 in l:",1 in l)#True
print("6 not in l:",6 not in l)#True
print("4 not in l:",4 not in l)#False
t=(7,8,9)
print("9 in t:",9 in t)#True
print("9 not in t:",9 not in t)#False
set={10,11,12}
print("10 in set:",10 in set)#True
print("11 not in set:",11 not in set)#False
d={'a':1,'b':2}
print("'a' in d:",'a' in d)#True
print("'b' not in d:",'b' not in d)#False

'''Identity Operator
-------------'''
a=[1,2,3,4]
b=[1,2,3,4]
print("a is b:",a is b)#False
c=a
print("a is c:",a is c)#True
print("id(a):",id(a))# 2332427633984
print("id(b):",id(b))#2332427734848
print("id(c):",id(c))#2332427633984
print("a is not b:",a is not b)#True
print("a is not c:",a is not c)#False

'''Bitwise Operator
-------------'''
print('7&3:',7&3)#3
print('7|3:',7|3)#7
print('~7:',~7)#-8
print('7^3:',7^3)#4
print('7<<3:',7<<3)#56
print('7>>3:',7>>3)#0

