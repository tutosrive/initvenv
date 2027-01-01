---
layout: home
permalink: /
title: InitVenv - CLI tool
---

<div class="align-center">
  <a href="https://github.com/Dev2Forge/Init-Venv/"><img src="https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@dd775fc24cf6c63171b85694bd0b7d567f055676/dev2forge/InitVenv/icon.ico" width="200"></a>
</div>

---

{% comment %} Badges {% endcomment %}
<article class="align-center badges-article">
  <a href="https://github.com/tutosrive"><img alt="Static Badge" src="https://img.shields.io/badge/author-tutosrive-black?style=plastic"></a>
  <a href="https://pepy.tech/projects/initvenv"><img alt="Pypi Downloads" src="https://static.pepy.tech/personalized-badge/initvenv?period=total&units=NONE&left_color=BLACK&right_color=GREEN&left_text=downloads"></a>
  <img alt="PyPI - Downloads" src="https://img.shields.io/pypi/dm/initvenv?label=pypi-dm">
</article>

## Table of Contents

- [Table of Contents](#table-of-contents)
- [Features](#features)
- [Requirements](#requirements)

**Init Venv** is a cross-platform automation tool that streamlines Python development workflow by automatically creating Python virtual environments, installing project dependencies from `requirements.txt`, and activating the environment with a single command execution. Currently supports **Windows**, **Linux** and **macOS**.

So, soon the versions to use initvenv with [`uv`](https://github.com/astral-sh/uv/), [`virtualenv`](https://github.com/pypa/virtualenv), [`poetry`](https://github.com/python-poetry/poetry) and hatch will be available.

## Features

- **One-command setup**: Create Python virtual environment, install requirements, and activate with a single command
- **Cross-platform support**: Works on Windows, MacOs and Linux systems
- **Automatic detection**: Finds and installs requirements from `requirements.txt` automatically
- **Path flexibility**: Supports both absolute and relative paths
- **Zero configuration**: Just run and go

## Requirements

- Python installed and added to system PATH
- **Windows**, **MacOs** or **Linux** operating system
