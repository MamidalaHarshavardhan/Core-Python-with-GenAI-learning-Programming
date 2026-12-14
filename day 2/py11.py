list=[]
print(f'Initial list: {list}')
print(f'len of list before input: {len(list)}')
i=0
while i<5:  
    input_name = input('Enter device names: ')
    if input_name not in list:
        list.append(input_name)
        i += 1
        print(f'count: {i}')
    else:
        print(f'{input_name} is already in the list')
        continue
print('Finished inputting device names.')
print(f'print list: {list}')
print(f'len of list: {len(list)}')
for device in list:
    print(device)