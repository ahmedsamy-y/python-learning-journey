num=int(input("Enter your date of birth: "))
if 2026-num<0:
    print("You are not born yet")
elif 2026-num==0:
    print("You are just born")
elif 2026-num<18:
    print(str(2026-num) + " You are a minor")
elif 2026-num>=18:
    print(str(2026-num) + " You are an adult")
else:
    print(str(2026-num) + " You are an adult")