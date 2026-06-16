# Write a Python function filter_emails(lst) that takes a list of strings and returns only
# those strings that look like a simple email according to this simplified rule:
#  username: starts with a letter or digit, may contain letters, digits, dot (.) or
# underscore (_) afterwards
#  exactly one @
#  domain: letters only (a–z or A–Z) followed by a dot and a 2–4 letter TLD (e.g.
# edu, com, in)
# Input:
# ["student123@gmail.com", "teacher.name@soa.edu", "abc.xyz@abc.in",
# "xyz#12@abc.com", "bad@1n.com"]
# Output:
# ["student123@gmail.com", "teacher.name@soa.edu", "abc.xyz@abc.in"]

import re
def filter_emails(lst):
    pat=r'[A-Za-z0-9][A-Za-z0-9._]*@[A-Za-z]+\.[A-Za-z]{2,4}'
    res=[]
    for i in lst:
        if re.match(pat,i):
            res.append(i)
    return res
l=["student123@gmail.com", "teacher.name@soa.edu", "abc.xyz@abc.in", "xyz#12@abc.com", "bad@1n.com"]
print(filter_emails(l))