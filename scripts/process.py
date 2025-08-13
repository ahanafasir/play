import subprocess

scripts = [
    "login.py",
    "switch_currency.py",
    "switch_tabs.py",
    "logout.py"
]

for script in scripts:
    print(f"Running {script}...")
    result = subprocess.run(["python", script], capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(f"Error occurred in {script}:")
        print(result.stderr)
        break  # Stop if any script fails

print("All scripts executed in order.")
