# Write extract_date_parts(s) that uses a regex with three groups to parse a date of
# form DD-MM-YYYY (digits). If found, return a tuple: (whole_match, day, month,
# year, span_of_whole_match, lastindex). Use re.search and the match object's
# methods (group(0), group(1), group(2), group(3), span(), lastindex) to build
# the tuple.

import re
def extract_date_parts(s):
    pat = r'([0-3][0-9])-([0-1][0-9])-([0-9]{4})'
    m = re.search(pat, s)
    return (m.group(0), m.group(1), m.group(2), m.group(3), m.span(), m.lastindex)

s = '"Backup 05-11-2025 complete"'
print(extract_date_parts(s))
