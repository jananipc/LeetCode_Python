# Problem: Valid IPv4 Address
# Given a string, determine if it is a valid IPv4 address.
# A valid IPv4 address consists of four decimal numbers, each ranging from 0 to 255, 
# separated by single dots (".").

# Implementation 1
def isvalidipv4(x: str) -> bool:
    res = x.split('.')
    checkflg = False
    for i in res:
        if int(i)>=0 and int(i)<=255:
            checkflg = True
        else:
            return False
    return (checkflg)

print(isvalidipv4('21.13.45.65'))

# Implementation 2
def isvalidipv4_v2(x: str) -> bool:
    y = x.split('.')
    for i in range(len(y)):
        if int(y[i])>=0 and int(y[i])<=255:
            valid = True
        else:
            valid = False
            break
    if valid == True:
        print ('It is valid ipv4')
    else:
        print ('It is not valid ipv4')
    return()

isvalidipv4_v2('-297.13.45.65')
