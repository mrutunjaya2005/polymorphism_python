# CHAINING IN PYTHON INHERITANCE IN TWO WAYS
# 1--->CONSTRUCTOR CHAINING
# SYNTAX
'''class Parent:
    def __init__(self):
        SB
class Child(Parent):
    def __init__(self):
           super().function(args)///Parent.function(self,args)
            SB
ob = Child()
'''
# USE OF SUPER KEYWORD
'''class A:
    def __init__(self,name,age):
        self.name,self.age = name,age
class B(A):
    def __init__(self,name,age,place):
        super().__init__(name,age)
        self.place = place
ob = B('Virat',38,'Delhi')
print(ob.name,ob.age,ob.place)
'''
# USE OF PARENT CLASS
'''class A:
    def __init__(self,name,age):
        self.name,self.age = name,age
class B(A):
    def __init__(self,name,age,place):
        A.__init__(self,name,age)
        self.place = place
ob = B('Virat',39,'London')
print(ob.name,ob.age,ob.place)
'''

# 2--->METHOD CHAINING
# SYNTAX
'''
class Parent:
    def func(self,args):
       //SB
class Child(Parent):
    def func2(self,args):
        super().func(args)///Parent.func2(self,args)
        //SB
ob = Child()
'''
# USING PARENT CLASS
'''class A:
    def disp(self,name,age):
        self.name,self.age=name,age
class B(A):
    def disp2(self,name,age,place):
       A.disp(self,name,age)
       self.place=place
ob = B()
ob.disp2('Abhishek','22','Cuttack')
print(ob.name,ob.age,ob.place)
'''

# USES OF SUPER KEY WORD
'''class A:
    def disp(self,name,age):
        self.name,self.age=name,age
class B(A):
    def disp2(self,name,age,place):
        super().disp(name,age)
        self.place=place
ob = B()
ob.disp2('Dhoni','45','Csk')
print(ob.name,ob.age,ob.place)
'''

'''class Employee:
    def __init__(self,name,age,id):
        self.name,self.age,self.id = name,age,id
class Programmer(Employee):
    def __init__(self,name,age,id,lang):
        super().__init__(name,age,id)
        # self.name = name
        # self.age = age
        # self.id = id
        self.lang = lang
ob = Programmer('Dhoni',"45","101",'Python')
print(ob.name,ob.age,ob.id,ob.lang)
'''
