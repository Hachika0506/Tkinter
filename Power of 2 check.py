input("n & {n + 1} clears the righteous set bit,Press Enter")
print(" 17 & 11 =",17 & 11,"binary:",bin(17 & 11)[2:])
print(" 8 & 7 =",8 & 7)
      
n = int(input("Enter a number(try 4 or 6):"))
guess = input("Is " + str(n) + " a power of 2? (y/n):")
input("Power of 2: n & {n - 1} == 0 means only one bit is ON.Press Enter")
if n > 0 and (n & (n - 1)) == 0:
    print(" ",n, "binary:",bin(n)[2:],"power of 2: yes your guess:",guess)
else:
    print(" ",n, "binary:",bin(n)[2:],"power of 2: no your guess:",guess)   
    