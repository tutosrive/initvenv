---
layout: page
title: How to Use
permalink: /view/howto
---

1. Install from pypi in a global environment (preferably)
```bash
pipx install initvenv
```
2. Navigate to the directory where you want to create the virtual environment
3. (optional) Add requirements file (`requirements.txt`)
4. Execute the startup command (creates the virtual environment
, for your convenience, I added several aliases, for example to create, you can use any of the following —`.`(dot), `create`, `new`—)

```bash
# By default the complete workflow will be executed (create -> install -> activate)
initvenv create [NAME] [OPTIONS]
```
5. If you just want to install the requirements.
```bash
# By default it will only install the requirements of the requirements.txt file
initvenv install [FILE] [OPTIONS]
```
6. If you already have an environment, and you just want to activate it (same, it has alias, —`act`, `activate`—)
```bash
initvenv activate
```

---

### Future Features

In future versions I plan to add support for various daily use and powerful package handlers, in this first version only supports pip, however, you can check the [TODO](https://github.com/tutosrive/initvenv/blob/main/TODO.md) file and see the plans I have for the package.

So, soon the versions to use initvenv with [`uv`](https://github.com/astral-sh/uv/), [`virtualenv`](https://github.com/pypa/virtualenv), [`poetry`](https://github.com/python-poetry/poetry) and hatch will be available.