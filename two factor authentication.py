import time
import pyotp

key= pyotp.random_base32()

totp = pyotp.TOTP(key)

print(totp.now())

time.sleep(30)

print(totp.now())

input_code = input("Inserisci 2FA codice: ")

print(totp.verify(input_code))
