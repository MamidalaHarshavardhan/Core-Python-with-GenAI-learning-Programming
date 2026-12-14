devices = [{'id':'R1','name':'routerA','config':'/etc/f1'},
           {'id':'R2','name':'routerB','config':'/etc/f2'},
           {'id':'R3','name':'routerC','config':'/etc/f3'}]

print((type(devices)))

print(f"the congig of devive name router B: {devices[1]['config']}")


for device in devices:
    for key, value in device.items():
       if key=='config':
           print(value)