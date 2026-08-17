import paramiko

host = "bandit.labs.overthewire.org"
username = "bandit0"
password = "bandit0"

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

client.connect(
    hostname=host,
    username=username,
    password=password,
    port=2220
)

stdin, stdout, stderr = client.exec_command("cat readme")

print("OUTPUT:")
print(stdout.read().decode())

print("ERRORS:")
print(stderr.read().decode())

client.close()