shell = input().strip()
profiles = {
	"bash": "/etc/bashrc",
	"ksh": "/etc/kshrc",
	"csh": "/etc/cshrc",
	"/bin/nologin": "/etc/profile"
}

if shell in profiles:
	profile = profiles[shell]
else:
	shell = "/bin/nologin"
	profile = "/etc/profile"

print(f"Shell: {shell}")
print(f"Profile: {profile}")


#----------------------------

shell=input('enter shell name: ').strip()
if shell == "bash":
	profile = "/etc/bashrc"
elif shell == "ksh":
	profile = "/etc/kshrc"
elif shell == "csh":
	profile = "/etc/cshrc"
else:
	shell = "/bin/nologin"
	profile = "/etc/profile"

print(f"Shell: {shell}")
print(f"Profile: {profile}")
