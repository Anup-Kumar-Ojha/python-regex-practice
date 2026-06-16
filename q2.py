# Write a Python function verify_passwd(s) that validates a password using regular
# expressions based on the following rules:
# 1. The password must be at least 8 characters long.
# 2. It may contain letters, digits, or the special characters: @ # $ % ^ & * !
# 3. It must contain at least one digit.
# 4. It must contain at least one letter (uppercase or lowercase).
# 5. It must contain at least one special character from the above set.
# Use four separate regex patterns and combine them using logical and, similar to the
# example shown below.
# After defining the function, test it using the following inputs and print whether each
# password is valid (True) or invalid (False):

import re
def verify_password(s):
    pat1=r'[0-9]+[A-Za-z]+[@#$%^&*!]+[A-Za-z0-9@#$%^&*!]*'
    pat2=r'[A-Za-z]+[0-9]+[@#$%^&*!]+[A-Za-z0-9@#$%^&*!]*'
    pat3=r'[@#$%^&*!]+[A-Za-z]+[0-9]+[A-Za-z0-9@#$%^&*!]*'
    pat_common=r'.{8,}'
    if (re.match(pat1,s) or re.match(pat2,s) or re.match(pat3,s)) and re.match(pat_common,s):
        print('Valid Password')
    else:
        print('Invalid Password')
s='A1234$abc@'
verify_password(s)