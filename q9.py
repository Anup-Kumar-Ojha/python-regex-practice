# Write a small function that uses re.search to locate the first substring that is an
# uppercase letter followed somewhere after it by a digit (the digit does not need to be
# immediately adjacent). Return the matched substring of the uppercase letter (i.e.,
# group(0) or appropriate capture) and position. Use a concise pattern that uses .* and
# capture the uppercase letter as a group.
# Example: "a B blah 9" → match uppercase B, and its index.

import re
def key_fun(s):
    pat=r'([A-Z]).*\d'
    m=re.search(pat,s)
    print(m.group(1),'.....found at ',m.span())
s='a B blah 9'
print(key_fun(s))