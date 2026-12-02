from datagetter import get_day

data: str = get_day(2)

l = "roygbvroygbv";

last_letter, distance_traveled = "", 0
cur_ind = 0;

while cur_ind < len(data):
    letter = data[cur_ind]

    if cur_ind == 0:
        distance_traveled += l.find(letter)
        last_letter = letter
        cur_ind += 1
        continue

    cut_l = l[l.find(last_letter)+1:]
    distance_traveled += cut_l.find(letter) + 1
    last_letter = letter
    cur_ind += 1

print(distance_traveled)