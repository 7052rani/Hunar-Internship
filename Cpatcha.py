  #  Create Captcha 

from random import choice
UpperCase="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LowerCase="abcdefghhijklmnopqrstuvwxyz"
Digit="0123456789"
captcha=""
for i in range(2):
    captcha+=choice(UpperCase)+choice(LowerCase)+choice(Digit)
print("Your Captcha generated successfully :",captcha)