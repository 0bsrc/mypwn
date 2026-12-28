# Arch linux External Package problem

On `Arch Linux` packages are managed by `pacman`.
If i try to install an external package with pip Arch would prevent that and return a externally-managed-environment error, in order to avoid pip and pacman packages conflicting.

For this reason i had to create a python virtual environment and then install the packages with `pip install -e` there.

**1. Create a central virtual environment ONCE**
```console
python -m venv ~/.venvs/pwn
```

**2. Activate it**
```console
source ~/.venvs/pwn/bin/activate
```

**3. Install the project**
```console
cd ~/mypwn
pip install -e .
```

**NOTE**
Normally, `pip` would install the .py files from the package inside `~/.venvs/pwn/lib/python3.x/site-packages/` and wouldn't update them (after edits from the creator) unless I run `pip install .`
In `pip install -e` the `-e` stands for --editable, meaning that pip creates a sort of pointer to those files, ensuring the content is updated. After running `python program_that_use_that_package` python it will access `site-packages/` and will access the code through that pointer.
