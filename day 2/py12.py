records = ('101,raj,sales,pune,1000','102,tom,HR,bglore,2000',
           '103,leo,prod,mumbai,3000','104,shan,sales,hyd,4000',
           '105,bibu,prod,chennai,5000')

total = 0
for record in records:
    emp_id,emp_name,dept,loc,sal = record.split(',')
    print("emp name",emp_name.title())
    print("emp loc",loc.upper())
    total = total + int(sal)
print('-'*32)
print("sum of emp cost",total)
print('-'*32)