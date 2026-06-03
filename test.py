import subprocess

AWS_SECRET_ACCESS_KEY = "MY_SUPER_SECRET_KEY"

def run_command(user_input):
    subprocess.call("ping " + user_input, shell=True)