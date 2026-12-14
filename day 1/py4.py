
app_name = "demoapp"
port = input("Enter port number: ")
if int(port)>5999 or int(port)<5001:
		print("Port number is between 5001 and 5999.")
print(f"App name: {app_name}")
print(f"Port number: {port}")

