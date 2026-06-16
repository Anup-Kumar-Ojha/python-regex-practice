# Write a regex that matches any string that begins with one or more lowercase letters (a–z),
# followed by one or more digits (0–9), and nothing else (^...$). Provide a short Python
# snippet to test several example strings and list which pass.
# Examples: abc123 → pass, a1b2 → fail, ABC123 → fail (uppercase not allowed by pattern).

import re
pat=r'^[a-z]+[\d]+$'
s='ABC123'
if re.fullmatch(pat,s):
    print('Pass')
else:
    print('Fail')