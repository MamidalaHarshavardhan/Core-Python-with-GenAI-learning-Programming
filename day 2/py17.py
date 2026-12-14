host=[{'os_name':'Linux','vm.cfg':'/etc/vm.cfg','id_address':'127.0.0.1','portnumber':'8080'},
         {'os_name':'Windows','vm.cfg':'C:\\vm.cfg','id_address':'192.168.1.1','portnumber':'9090'},
         {'os_name':'macOS','vm.cfg':'/etc/vm.cfg','id_address':'10.0.0.1','portnumber':'7070'}]
print(host)

host.append({'os_name':'android','vm.cfg':'1/1/etc/vm.cfg','id_address':'127.1.1.1','portnumber':'1010'})
print("---- After appending android host ----")
host = {"os_name":["Linux","Windows","macOS","android"],
        "vm.cfg":["/etc/vm.cfg","C:\\vm.cfg","/etc/vm.cfg","1/1/etc/vm.cfg"],
        "id_address":["127.0.0.1","192.168.1.1","10.0.0.1","127.1.1.1"],
        "portnumber":["8080","9090","7070","1010"]}
print(host)

host_new={}
host_new['VM1']={'os_name':'Linux','vm.cfg':'/etc/vm.cfg','id_address':'127.0.0.1','portnumber':'8080'}
host_new['VM2']={'os_name':'Windows','vm.cfg':'C:\\vm.cfg','id_address':'192.168.1.1','portnumber':'9090'}
host_new['VM3']={'os_name':'macOS','vm.cfg':'/etc/vm.cfg','id_address':'10.0.0.1','portnumber':'7070'}
import pprint
pprint.pprint(host_new)


d={}
d['K1']=[{'K1':['url1','url2','url3','url4'],'K2':{'K1':['D1','D2']}}]
d['K2']=100
d['K3']={'K1':{'K1':{'K1':['bash','ksh']}}}

pprint.pprint(d['K3'])
print(d['K1'][0]['K1'])


