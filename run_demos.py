#!/usr/bin/env python3
import os
import subprocess
import shlex
import sys

def run_command(command):
    try:
        subprocess.run(shlex.split(command), check=True)
    except subprocess.CalledProcessError:
        print(f"Error running command: {command}")
        input("Press Enter to continue...")

def main():
    while True:
        print("\n=== Quantum Computing Mastery Runner ===")
        options = []
        
        # Detect available run options
        if os.path.exists("Makefile"):
            options.append(("Run Make", "make"))
            options.append(("Run Tests", "make test"))
        
        if os.path.exists("package.json"):
            options.append(("Install Dependencies", "npm install"))
            options.append(("Run Start", "npm start"))
            options.append(("Run Test", "npm test"))
            
        if os.path.exists("requirements.txt"):
            options.append(("Install Python Deps", "pip3 install -r requirements.txt"))
            
        # Look for python scripts
        py_files = [f for f in os.listdir('.') if f.endswith('.py') and f != 'run_demos.py']
        for py in py_files:
            options.append((f"Run {py}", f"python3 {py}"))
            
        # Look for shell scripts
        sh_files = [f for f in os.listdir('.') if f.endswith('.sh')]
        for sh in sh_files:
            options.append((f"Run {sh}", f"bash {sh}"))

        options.append(("List Files", "ls -F"))
        options.append(("Exit", "exit"))

        for i, (desc, cmd) in enumerate(options):
            print(f"{i+1}. {desc}")

        try:
            choice = input("\nSelect an option: ").strip()
        except EOFError:
            print("\nNo interactive input detected. Exiting runner.")
            break

        if choice.lower() in {"q", "quit", "exit", "0"}:
            break

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(options):
                desc, cmd = options[idx]
                if cmd == "exit":
                    break
                print(f"\nRunning: {cmd}...")
                run_command(cmd)
            else:
                print("Invalid selection")
        except ValueError:
            print("Please enter a number")

if __name__ == "__main__":
    main()
