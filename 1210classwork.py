class trapezoid:
    def __init__(self):
        self.top=0
        self.bottom=0
        self.height=0
    def area(self):
        return (self.top+self.bottom)*self.height/2

num1 =int(input("請輸入上底的數字:"))
print("你輸入的上底的數字為: ",num1)
num2 =int(input("請輸入下底的數字:"))
print("你輸入的下底的數字為: ",num2)
num3 =int(input("請輸入高的數字:"))
print("你輸入的高的數字為: ",num3)

tra = trapezoid()
tra.top = num1
tra.bottom = num2
tra.height = num3

print(f"trapezoid area = {tra.area()}")