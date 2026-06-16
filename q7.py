# Given the text:
# "Random <tag>first</tag> some text <tag>second</tag> end"
# (a) Write a regex using a quantifier that will match from the first <tag> to the final
# </tag> (show what is matched).
# (b) Then write a regex using a quantifier so you capture each tag pair separately (show
# both matches).

import re
# Sample text
text = "Random <tag>first</tag> some text <tag>second</tag> end"
# Greedy pattern
pattern_a = r"<tag>.*</tag>"   # Greedy
# Non-greedy pattern
pattern_b = r"<tag>.*?</tag>"  # Non-greedy
# Find matches
matches_a = re.findall(pattern_a, text)
matches_b = re.findall(pattern_b, text)
# Print results
print("Match (a) - Greedy:", matches_a)
print("Match (b) - Non-Greedy:", matches_b)