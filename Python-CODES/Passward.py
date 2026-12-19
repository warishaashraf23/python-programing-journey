import random
import string
letters=string.ascii_letters
digits=string.digits
punctuation=string.punctuation
all_characters=letters+digits+punctuation
length=int (input("Give length of passward"))
passward=" "
for i in range (length):
    passward+=random.choice(all_characters)
print("YOUR PASSWARD IS ",passward)
