attend = float(input("plz put attendance: "))
if attend < 75:
    cause = input("was it a medical cause (y/n)?: ")
    if cause.lower() == 'y':
        print("Niceuuuuu you can sit the exam your attendance is:" " ", attend,"by the way")
    else:
        print("HA you cant sit the exam")
else:
    print("Niceuuuuu you can sit the exam your attendance is:" " ", attend,"by the way")