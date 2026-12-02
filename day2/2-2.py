from collections import defaultdict
from datagetter import get_day

data: str = get_day(2)
data = data
l = "roygbv";

# change data into a hashmap that shows how many uses you have of each letter
uses = defaultdict(int)
for letter in data: uses[letter] += 1

curr_letter, dist_traveled = "r", 0
for _ in range(0, len(data)):
    curr_letter_ind = l.find(curr_letter)
    traveling = 0

    for i in range(0, 6): # check best to worst letter possibilities
        if uses[l[curr_letter_ind-i]] > 0:
            uses[l[curr_letter_ind-i]] -= 1
            traveling = 6-i
            break

    curr_letter = l[(curr_letter_ind+traveling) % 6]
    dist_traveled += traveling

print(dist_traveled)