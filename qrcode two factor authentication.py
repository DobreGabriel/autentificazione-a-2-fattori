import time
import pyotp 

key = pyotp.random_base32() 

uri = pyotp.totp.TOTP(key).provisioning_uri(name="Dobre123", issuer_name="MyApp")

print(uri)
qrcode.make(uri).save("qrcode.png")