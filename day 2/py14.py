infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']

infras = [infra1, infra2, infra3]
print(infras)

print(infras[0])
print(infras[0][0])
print(infras[0][1])
print(infras[0][2])
print(infras[0][-1])
print("-"*22)
infras[1][3]='16Gb-RAM'
print("updating ram for infra2",infras[1])
print("updated ram is ",infras)
print("-"*22)
infras[2].append('500 Bb SSD')
print("updated storage is ", infras)
print("-"*22)
infras.append(['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD'])
print("updated infras is ", infras)

print("-"*22)
infras_new = []
for i in infras:
    infras_new.append(tuple(i))
    print(infras_new)


infras_new.append(('DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD'))
print("-"*22)
print(infras_new)

print("-"*22)
infras_tuple = (tuple(infra1), tuple(infra2), tuple(infra3))
print("infras_tuple is ", infras_tuple)

