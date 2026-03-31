# name= "ferry"
# surnme= "christian"

# # assignment2
# age = 25
# print(type(age))
# food = "i love pizza and i am " + str(age) + " years old. my name is " + name + " " + surnme
# print(food)

# # Assignment 4
# # I am ferry christian and i am 25 years old. i love pizza
# last_name = float(input("Enter your last name: "))
# first_name = float(input("Enter your first name: "))
# sum=first_name + last_name  
# print (sum )
# Assignment`
# Full Calculator - with %
# first_number = int(input("Enter first number: "))
# operator = input("Enter operator: ")
# second_number = int(input("Enter second number: "))
# if operator == "*":
#     print(first_number * second_number)
# elif operator == "+":
#     print(first_number + second_number)
# elif operator == "-":
#     print(first_number - second_number)
# elif operator == "/":
#     print(first_number / second_number)
# elif operator == "%" :
#     print(first_number % second_number)

    # elif
# inputa = int(input("Enter a number: "))
# inputb = int(input("Enter a number: "))
# if inputb > inputa :
#     print ("b pass a")
# elif inputa > inputb:
#     print ("a pass b")
# else:
#     print ("a and b are equal")
#         # Logical Operators (I did and and or, not is left)
# if inputa > inputb and inputa > inputc:
#     print ("a is the largest")
# elif inputb > inputa and inputb > inputc:
#     print ("b is the largest")
# else:
#     print ("c is the largest")

    # Conditional State,emt
has_keycard=bool(input("Do you have a keycard?: "))   ;
knows_password=bool(input("Do you know the password?: "));
is_admin=bool(input("Talk true, u be admin?: "));


if (has_keycard and knows_password or is_admin):
    print("Access Granted");
else:
    print("Access Denied");
    # Online SHopping
cart_items = int(input("Enter the number of items in your cart: "))
if cart_items > 0:
    print("product available you have " + str(cart_items) + " items in your cart")
else:
    print("add product to your fucking cart");
    # traffic Light
red = False ;
yellow = False;
greem = False
if red:
    print("Stop");
elif yellow:
    print("Slow Down");
elif green:
    print("Go");
# Exam Eligibility
attendance_number= int(input("enter attendance number"));
paid_fees = bool(input("have you paid your fees?"));

if (attendance_number > 75 and paid_fees == True):
    print("You are eligible for the exam")
else:
    print("You are not eligible for the exam");

# Weather check
is_sunny = bool(input("how Weather for ur area"))
is_windy = bool(input("how is the Wind?"))
if (is_sunny):
    print ("its sunny, go outside only if you can handle it")
    if (is_sunny or is_windy):
        print("its sunny and windy, go outside but be careful")
if (is_windy):
    print("Rain fit fall, Carry Umbrella")
if not (is_sunny and is_windy):
    print("Weather soft, go outside; but be careful")
else:
    print(" just stay inside")
# Pass

if not (is_sunny and is_windy):
    pass

# match
day = Beans
match day:
    case "Beans":
        print("Beans is a type of food")
    case "Rice":
        print(" Beans is the answer, You Choose Rice")
    case "Yam":
        print("Beans is the answer, You Choose Yam")
    case _:
        print("Beans is the Answer, You Choose Rice, Yam")