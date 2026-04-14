class A:
    def __init__(self,a):
        self.a=a
    #the function for overloading the operator'<' 
    def __lt__(self, other):
        if self.a < other.a:
            return f"{self.a} is less than {other.a}"
        else:
            return f"{self.a} is not less than {other.a}"
    #the __eq__ operatoris used to overload the '==' operator
    def __eq__(self, other):
        if self.a == other.a:
            return f"{self.a} is equal to {other.a}"
        else:
            return f"{self.a} is not equal to {other.a}"
ob1=A(2)
ob2=A(3)
print("The value of ob1 is ",ob1.a)
print("The value of ob2 is ",ob2.a)
print(ob1<ob2)
print(ob1==ob2)
ob3=A(4)
ob4=A(4)
print("The value of ob3 is ",ob3.a)
print("The value of ob4 is ",ob4.a)
print(ob3<ob4)
print(ob3==ob4)
