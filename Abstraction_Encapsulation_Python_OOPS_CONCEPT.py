# ABSTRACTION AND ENCAPSULATION

# ENCAPSULATION
# 3 TYPE OF SPECIFIER IN PYTHON
# 1--PUBLIC ACCESS SPECIFIER
# 2--PROTECTED SPECIFIER
# 3--PRIVATE SPECIFIER

# 1---PUBLIC ACCESS SPECIFIER
'''class My:
    a = 20
    def display(self):
        print(self.a)
ob = My()
ob.display()
print(ob.a)
'''

# 2---PROTECTED SPECIFIER
# NOTE---IN PYTHON PROTECTED WILL NOT WORK IS SAME LIKE PUBLIC SPECIFIER
# TO MAKE AN PROPERTY/METHOD TO BE PROTECTED
# _PROPERTYNAME
'''class My:
    _a = 10
    def display(self):
        print(self._a)
ob = My()
ob.display()
print(ob._a)
'''

# 3---PRIVATE SPECIFIER
# TO MAKE AN PROPERTY/METHOD TO BE PRIVATE
# __propertyName
'''class My:
    __a = 10
    def display(self):
        print(self.__a)
ob = My()
ob.display()
print(ob.__a) # ERROR
'''

# WAYS TO ACCESS PRIVATE MEMBER OUTSIDE CLASS
# 1---METHOD WAY
# 2---NAME MANGLING
'''class My:
    __a = 10
    def display(self):
        print(self.__a) # METHOD WAYS
ob = My()
ob.display()
print(ob._My__a) # NAME MANGLING
'''
# ABSTRACTION IN PYTHON
from abc import ABC,abstractmethod
'''class BankApp(ABC):

    def database(self):
        print('Connect To Database')
    @abstractmethod
    def security(self):
        pass
class MobileApp(BankApp):
    def mobile_login(self):
        print('Mobile Login')
    def security(self):
        print('Mobile security')
mob = MobileApp()
mob.mobile_login()
mob.database()
mob.security()
'''

'''class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass

# ob = Vehicle() ERROR USING ABSTRACT CLASS WE CAN NOT CREATE OBJECT
class Car(Vehicle):
    def stop(self):
        print('car stop the key is off')
    def start(self):
        print('car with proper key')
class Truck(Vehicle):
    def stop(self):
        print('Truck stop the key is off')
    def start(self):
        print('Truck start with proper key')
ob = Car()
ob.start()
# ob.stop()

ob1 = Truck()
ob1.start()
# ob1.stop()
'''
# ABSTRACTION IS USED TO PROVIDE PROPER STRUCTURE TO OUR CODE
# COMPONENT OF ABSTRACTION
# 1---ABSTRACT CLASS
# 2---ABSTRACT METHOD
# 3---CONCREATE CLASS
# 4---CONCREATE METHOD
# NOTE POINT TO CREATE ABSTRACT CLASS FIRST WE HAVE TO CALL A MODULE abc from this module we have to import class ABC and abstract method decorator @abstractmethod