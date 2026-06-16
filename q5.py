# Write a function that, given a word, returns True if it matches the pattern: starts with
# c, then a vowel (a,e,i,o,u), then any single consonant, using appropriate character
# sets and ranges. For example cat, cit, cot, cut should match; caa should not (because
# third char must be consonant).

import re
def check(s):
    pat=r'^c[aeiou][^aeiou]'
    if re.match(pat,s):
        return True
    else:
        return False
s='cit'
print(check(s))
