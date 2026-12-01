with open('day1_id.txt', 'r') as f:
    d = f.read().strip().splitlines()

id_dict = {}

# add each id to a dictionary and count the number of times it appears
for i in d:
    if i not in id_dict:
        id_dict.update({i: 1})
    else:
        id_dict[i] += 1


# sort dictionary by frequency of id in descending order
sorted_dict_desc = dict(sorted(id_dict.items(), key=lambda item: item[1], reverse=True))


#get top three most common ids and multiply them together
top_three = dict(list(sorted_dict_desc.items())[:3])
print(top_three)
final = 0
for key, value in top_three.items():
    if final == 0:
        final = int(key)
    else:
        final = final * int(key)

print(final)

# get bottom three least common ids and multiply them together
bottom_three = dict(list(sorted_dict_desc.items())[-3:])
final_bottom = 0
for key, value in bottom_three.items():
    if final_bottom == 0:
        final_bottom = int(key)
    else:
        final_bottom = final_bottom * int(key)

print(final_bottom)