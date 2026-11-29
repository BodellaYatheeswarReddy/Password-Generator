import random
import string
len=8
val=string.ascii_letters+string.digits+string.punctuation
password=""
for i in range(len):
    password+=random.choice(val)
print("Your random password is : ",password)
