<h1 align="center">InitVenv <sub><sub><small><small>pypi version</small></small></sub></sub></h1>

<div align="center">
  <a href="https://github.com/tutosrive/Init-Venv/"><img src="https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@dd775fc24cf6c63171b85694bd0b7d567f055676/tutosrive/InitVenv/icon.ico" width="200"></a>
</div>

<a href="https://github.com/tutosrive"><img alt="Static Badge" src="https://img.shields.io/badge/author-tutosrive-black?style=plastic"></a>
[![PyPI Downloads](https://static.pepy.tech/personalized-badge/initvenv?period=total&units=NONE&left_color=BLACK&right_color=GREEN&left_text=downloads)](https://pepy.tech/projects/initvenv)
<img alt="PyPI - Downloads" src="https://img.shields.io/pypi/dm/initvenv?label=pypi-dm">
<img alt="PyPI - License" src="https://img.shields.io/pypi/l/initvenv">
<img alt="SourceForge Downloads" src="https://img.shields.io/sourceforge/dt/init-venv?label=sourceforge.net">
<img alt="PyPI - Version" src="https://img.shields.io/pypi/v/initvenv">
<img alt="PyPI - Python Version" src="https://img.shields.io/pypi/pyversions/initvenv">
<img alt="PyPI - Format" src="https://img.shields.io/pypi/format/initvenv">
<img alt="PyPI - Status" src="https://img.shields.io/pypi/status/initvenv">
<img alt="GitHub Issues or Pull Requests" src="https://img.shields.io/github/issues/tutosrive/init-venv">
<img alt="GitHub Issues or Pull Requests" src="https://img.shields.io/github/issues-pr/tutosrive/init-venv">
<img alt="GitHub top language" src="https://img.shields.io/github/languages/top/tutosrive/initvenv">

> [!NOTE]
> `initvenv` is currently tested only on **Linux**. However, cross-platform code is already implemented for **Linux**, **macOS (Darwin)**, and **Windows**, so it should work on all three systems. If you run into any bugs or unexpected behavior on macOS or Windows, please open an issue with the details so it can be addressed.

> [!IMPORTANT]
> Installing `initvenv` with `pipx` is recommended so it is available globally without reinstalling it in every virtual environment.

> [!NOTE]
> Current release and planned features: [v0.3.0](https://github.com/tutosrive/initvenv/blob/main/TODO.md#planned-to-v030)

```shell
pipx install initvenv
```

## [Init Venv Home (Website)](https://initvenv.pages.dev/)

`initvenv` lets you create a virtual environment, install dependencies from a file, and activate it with a single command: `initvenv create` (or any of its aliases—`new`, `venv`, `c`, or `.`—added for convenience).

### What you can do with `initvenv`

> [!NOTE]
> Check the [TODO](https://github.com/tutosrive/initvenv/blob/main/TODO.md) and [CHANGELOG](https://github.com/tutosrive/initvenv/blob/main/CHANGELOG.md) files for the full list of current and upcoming features.

1. Create virtual environments (`v0.3.0` supports `pip`; additional backends are planned).
2. Install dependencies from a requirements file (installing individual packages is planned).
3. Activate the virtual environment.

#### Usage

Every command includes built-in help documentation. Run `initvenv --help`, `initvenv install --help`, or any subcommand with `--help` to explore available options.

1. **`initvenv create [PATH]`**: Creates a `.venv` folder by default and runs the full `create -> install -> activate` workflow for convenience. You can also run each step individually when needed.
2. **`initvenv install [REQUIREMENTS_FILE]`**: Installs dependencies from `requirements.txt` in the current directory by default, or from a custom file path you pass in.
3. **`initvenv activate`**: Uses the virtual environment path, `pip`, and `python` executables saved by previous commands.
4. **Coming soon**: Support for managing environments with `uv`, `virtualenv`, `hatch`, and `poetry`. See the [TODO](https://github.com/tutosrive/initvenv/blob/main/TODO.md) for progress.

## Why `initvenv`?

Typing three separate commands every time you start a project gets tedious fast—and juggling multiple environment managers means memorizing different syntax for each. For example, installing dependencies differs between `uv` (`uv add <package>` or `uv pip install -r requirements.txt`) and `pip` (`pip install <package>` or `pip install -r requirements.txt`).

With `initvenv`, you only need one consistent interface—`initvenv install [REQUIREMENTS_FILE]` (and individual packages in a future release)—regardless of which backend handles the work underneath.

In future versions, you will be able to install optional extras:

- `initvenv[uv]`: Integration with [`uv`](https://github.com/astral-sh/uv)
- `initvenv[poetry]`: Integration with [`poetry`](https://github.com/python-poetry/poetry)
- `initvenv[virtualenv]`: Integration with [`virtualenv`](https://github.com/pypa/virtualenv)
- `initvenv[hatch]`: Integration with [`hatch`](https://github.com/pypa/hatch)

---

## Contributing

Pull requests are welcome! Please note that this project only accepts **human-written contributions**—no AI-generated code. If you would like to add a feature or fix a bug, fork the repository, write your changes by hand, and open a PR.

## License

This project is licensed under **GPL-3.0**. Because `initvenv` is a local CLI tool rather than a library imported into your application code, GPL-3.0 helps ensure the project and its forks remain open source.

## Contributors

<table align="center">
  <tr>
    <td align="center"><a href="https://github.com/tutosrive/"><img src="https://avatars.githubusercontent.com/tutosrive?v=4?s=100" width="50px;" alt="Tutos Rive Profile Github Logo"/><br /><sub><b>tutosrive</b></sub></a><br /><a href="https://github.com/tutosrive/Init-Venv/commits?author=tutosrive" title="Code">💻</a></td>
  </tr>
</table>

---

visit [initvenv](https://initvenv.pages.dev/) for docs.

⭐ If you find this tool useful, please consider giving it a star!