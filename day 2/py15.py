devices = {}
print(f'Initial dictionary: {devices}')
print(f'len of dictionary before input: {len(devices)}')
i = 0
while i < 5:
	key = input('Enter device name (key): ').strip()
	if not key:
		print('Key cannot be empty. Please try again.')
	elif key in devices.keys():
		print(f'{key} is already in the dictionary')
	else:
		value = input('Enter device value: ').strip()
		devices[key] = value
		i += 1
		print(f'count: {i}')
print('Finished inputting device names.')
print(f'print dictionary: {devices}')
print(f'len of dictionary: {len(devices)}')
for device in devices:
	print(device)
