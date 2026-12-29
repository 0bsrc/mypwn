# mypwn
pwntools clone

**Implemented**
- Process class and features for triggering and managing child processes
- Packing features - p32, p64, u32, u64

# Project Structure

```text
mypwn/
├─pyproject.toml -> Build instructions for pip 
└─mypwn/
  ├── __init__.py     -> When importing python searches for __init__.py and runs it first 
  ├── packaging.py    -> Module 1
  └── process.py      -> Module 2
```

`Module` -> A python `.py` file containing declarations and definitions\
`Package` -> Contains multiple modules\
`__init__.py` -> This is an initialization file that is run everytime a package is imported. It, also, basically tells python that the folder is a package.\If you import some defitions/declarations from there they will be available without needing to specify the module they come from. 


