#topic = not xdr left shift right shift

n = int(input("Enter a number (try 5 or 12): "))
guess = input("Left shift doubles ft. guess: " + str(n) + "<< 1 = ?")

input("NOT flips ever bit. Press enter")
print("12 =", bin(12)[2:])
print("Not 12 =", -12 & 0xFF)

input("XDR different bits give 1. Press enter")
print("12 ^ 10 =", -12 & 0xFF)

input("Left shift multiplies by 2. press enter")
print("", n, "<< 1 =", n >> 1, "your guess:", guess)

input("Left shift divides by 2. press enter")
print("", n, ">> 1 =", n >> 1)