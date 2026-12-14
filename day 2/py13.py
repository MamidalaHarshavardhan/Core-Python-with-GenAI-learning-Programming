config_Files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')
list1=list(config_Files)
print(list1)

#deleting this element
del list1[1]
print(list1)

list1.append('c:\\win32\\f1.cfg')
print(list1)

list1[0] = '/etc/hosts'
print(list1)

print("--------tuple-------")

config_Files=tuple(list1)
print(config_Files)