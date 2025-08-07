import time
import pyotp 

key = pyotp.random_base32() 

counter = 0

hotp = pyotp.HOTP(key)

print(hotp.at(0))
print(hotp.at(1))
print(hotp.at(2))
print(hotp.at(3))
print(hotp.at(4))

for _ in range(5):
    print(hotp.verify(input("Enter HOTP code: "), counter))
    counter += 1
    