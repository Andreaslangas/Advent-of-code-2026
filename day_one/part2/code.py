id_dict = {}

try:
    with open("input.txt", "r") as f:
        line = f.readline()
        while line != "":
            if line not in id_dict:
                id_dict[line] = 1 
            else:
                id_dict[line] += 1
            line = f.readline()

except FileNotFoundError:
    print("Wrong input file")

keys = []
for i in range(3):
    keys.append(min(id_dict, key = id_dict.get))
    id_dict[min(id_dict, key = id_dict.get)] = 9999

ans = 1

print(keys)
for i in keys:
    ans = ans * int(i)

print(ans)

    