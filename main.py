import string
def main(password: string):
        # 1. Print `small letter found` if it has small letter
        # 2. Print `Capital letter found` if it has Capital letter
        # 3. Print `Number found` if it has Number
        # 4. Print `password is smaller` if it is lesser then 5 char
        # 5. Print `password is huge` if it is greater then 20 char
    for i in password:    
        if i in string.ascii_uppercase:
            print("Capital letter found")
        elif i in string.ascii_lowercase:
            print("Small letter found")    
        elif i.isdigit():
            print("Number found")
    if len(password)<5:
            print("Password is small")    
    elif len(password)>20:
            print("Password is large")
        
p = input("Enter your password:")
main(p)

