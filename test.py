# test_diff_scanning.py

import subprocess
import os

# GITLEAKS TESTS
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuvwxyz"

# SEMGREP TESTS
def run_command(user_input):
    subprocess.call("ping " + user_input, shell=True)

DB_PASSWORD = "SuperSecretPassword123"

def calculate(expression):
    return eval(expression)

def generate_token():
    return str(os.urandom(4))

def get_user(cursor, username):
    query = (
        "SELECT * FROM users WHERE username = '"
        + username
        + "'"
    )
    cursor.execute(query)

def read_file(filename):
    with open("/tmp/" + filename, "r") as f:
        return f.read()

print("Differential scanning test file")