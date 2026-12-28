# Running packages files

When a .py file is ran python uses __name__ to find the module that is running as an entry point. 

When you run `__init__.py` with `python __init__.py` __name__ is replaced with `__main__`. Basically it's treated as not part of a package, but as a loose script.

so when you do `from . (my package) import something` it doesnt work

