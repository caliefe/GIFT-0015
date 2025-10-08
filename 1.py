import random
with open('C:/Users/zhouz/Desktop/name_list.txt', 'r') as file:
    names = file.readlines()
names = [name.strip() for name in names]

random_name = random.choice(names)

print(f"Randomly selected username: {random_name}")
