# Isolated env for python project with its own dependancies

# Running pip as module using python -m pip ensures thatr it uses the correct python 
# used by the project instead of using the PATH python version (even though it uses the project's python
# version when venv is active)


# pip show -> metadata for the package

# pip config -> tells the available package indexes using the available URLs under different scopes
# pip install --index-url (for custom package)

# pip freeze outputs the currently installed python versions used in the project

# pip --editable allows your installed package source code changes to be instantly applied

# request >= x.y.z, <3.0 => do not go into version 3

# requirements_dev.txt -> for development environment: 
# We can add the -r requirements.txt line in the requirements_dev.txt file so when that install runs
# the requirment modules are also installed

# after running the pytest we can freeze the requirement in requirement_lock.txt file

# Uninstalling packages can be tricky as one package may require other installed packages to function
# => shown by the pip show command fields: Requires and Required-by
# then we can safely uninstall using pip uninstall command