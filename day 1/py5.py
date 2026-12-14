login_name = input("Login name: ").strip()
port = int(input("Port number: "))
app_details = {"login_name": login_name, "port": port}

if login_name not in ("root", "admin"):
	print("You're not admin")
else:
	print(f"App initialized on port {app_details['port']}")



login_name = input('Enter a login name:')
if(login_name == 'root' or login_name == 'admin'):
  port = input('Enter a port number:')
  if int(port) > 5000 and int(port) < 6000:
    app = "CRM"
  else:
    app = "demoApp"
  print(f'App name is:{app} running port number:{port}')
else:
  print('Sorry your not admin')