# Write a Python function find_repeated_letters(s) that finds all occurrences
# where the same letter appears twice or more in a row (like aa, bbb, zzzz).
# Use:
#  a capturing group for the letter: (.)
#  a quantifier referencing the same letter: \1+
#  re.finditer() to retrieve all match objects
#  For each match object, print:
# o the repeated sequence (group(0))
# o the repeated character (group(1))
# o the span (span())

import re
def find_repeated_letters(s):
    pat=r'([a-z])\1+'
    for m in re.finditer(pat,s):
        print('repeated sequence:',m.group(0))
        print('repeated character:',m.group(1))
        print('Span:',m.span())
s='ax cdlllbzx kri'
print(find_repeated_letters(s))