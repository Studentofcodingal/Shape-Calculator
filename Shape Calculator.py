def squareperi(x):
    perimeter=4*x
    print("Perimeter of square is", perimeter)
def rectangleperi(l,b):
    perimeter = 2*(l+b)
    return perimeter
x = int(input("Enter side of square : "))
l = int(input("Enter length of rectangle : "))
b = int(input("Enter breadth of rectangle : "))
print(rectangleperi(l,b))