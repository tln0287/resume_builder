#!/usr/bin/env python
import os
import sys
import subprocess


def run_command(command):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(command, shell=True, check=True,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command}")
        print(f"Error: {e.stderr}")
        sys.exit(1)


def main():
    print("Setting up Django Resume Builder...")

    # Create virtual environment if it doesn't exist
    if not os.path.exists('venv'):
        print("Creating virtual environment...")
        run_command('python -m venv venv')

    # Install requirements
    print("Installing requirements...")
    if os.name == 'nt':  # Windows
        pip_cmd = 'venv\\Scripts\\pip.exe'
    else:  # Unix/Linux/Mac
        pip_cmd = 'venv/bin/pip'

    run_command(f'{pip_cmd} install -r requirements.txt')

    # Run migrations
    print("Running migrations...")
    if os.name == 'nt':  # Windows
        python_cmd = 'venv\\Scripts\\python.exe'
    else:  # Unix/Linux/Mac
        python_cmd = 'venv/bin/python'

    run_command(f'{python_cmd} manage.py migrate')

    # Create superuser
    print("Creating superuser...")
    run_command(f'{python_cmd} manage.py createsuperuser --username=admin --email=admin@example.com --noinput')

    print("Setup completed successfully!")
    print("\nTo start the development server, run:")
    if os.name == 'nt':  # Windows
        print("venv\\Scripts\\python.exe manage.py runserver")
    else:  # Unix/Linux/Mac
        print("venv/bin/python manage.py runserver")

    print("\nYou can login with username: admin and password: admin (change this after login)")


if __name__ == '__main__':
    main()