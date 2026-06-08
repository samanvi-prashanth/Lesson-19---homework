def square(num) :
    list = []
    even = []
    odd = []
    for i in num :
        i **= 2
        list.append(i)
    for l in list :
        if l % 2 == 0 :
            even.append(l)
        else :
            odd.append(l)
    print("The squared numbers are",list)
    print("The even squared numbers are",even)
    print("The odd squared numbers are",odd)
square([2,3,5,6])