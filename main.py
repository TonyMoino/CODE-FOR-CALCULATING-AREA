  #Avoiding inputs of negative integers(Float)
# Length
while True:
    length = float(input("Enter the length of the Rectangle: "))
    if length > 0:
        break
    print ("length must be positive number")
# width
while True:
    width = float(input("Enter the width of the Rectangle: "))
    if width > 0:
        break
    print ("width must be positive number")

# Calculate Area of the Rectangle ;l
area = length * width

print ("Area of the Rectangle: ", area)



