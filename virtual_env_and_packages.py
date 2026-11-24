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



# PIPENV

# Dependancy Resolution:
# makes sures that different packages requiring one common version
# get their desired package version

# provides Pipfile for listing packages
# pipenv shell makes a new virtual env

# pipenv lock -> used locally before deploying to production, creating the piplock file
# pipenv sync used to get the exact configuration in piplock istead of resolving new version form pipfile

# dev dependencies are there for local testing 

# when some dependacy resolution fails, we get an error and we can view this 
# dependency graph using pipenv graph

# Extra Features of Pipenv
# like security audit, running a script command, editing a package and uninstall

# Distributing your own package:
# setup.py holds all the essential packages our code needs

# can easily go from using requirements.txt to using pipenv

# STRUCTURE OF venv:
# /bin -> contains executable, /include ->  for C header files (req by some packages)
# /lib -> contains site-packages
# {name}-{version}.dist-info/directory -> records installed packages
# pyvenv.cfg -> configuration of current packages

# We can give option to python to look for system wide installed packages in --system-site-packages 
# 

# WORKING UNDER THE HOOD:

# to make it lightweight, the Python environemnt does not copy the entire Python env but only the necessary one'set
# and also uses the standard-library packacges form the python installation used to create the venv

# sys.base_prefix ius path to base Python installation
# sys.prefix is path to virtual env folder
# sys.path contains paths to all the packages installed in the venv

# Delete a package using the python -m venv venv/ clear command

# Multiple Isolated envs can be created

# --without-pip to not add pip while creating venv

# Link (SymLink->allowed by Linus and Window if priveleges) vs Copy (used by MacOS)

# ALTERNATIVES:
# virtualenv -> flexibile with python 2, faster and up-to-date pip
# conda -> works with pip, one center place for packages, can install C/C++ and CUDA packages too

# DO NOT PUSH venv TO PROD