---
layout: page
title: Linux Installation Guide
permalink: /view/linux-install
---

<nav id="toc">
  <h3>Table of Contents</h3>
  <ul>
    <li><a href="#why-binary-installation-for-linux">Why Binary Installation for Linux?</a></li>
    <li><a href="#installation-steps">Installation Steps</a></li>
    <ul>
      <li><a href="#1-download-the-binary">1. Download the Binary</a></li>
      <li><a href="#2-extract-and-prepare">2. Extract and Prepare</a></li>
      <li><a href="#3-make-it-executable">3. Make it Executable</a></li>
      <li><a href="#4-create-symbolic-link-recommended">4. Create Symbolic Link (Recommended)</a></li>
    </ul>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#alternative-manual-path-setup">Alternative: Manual PATH Setup</a></li>
  </ul>
</nav>

## Why Binary Installation for Linux?

Init-Venv is designed to be installed **at the system root level** to provide a global command (`initvenv`) that can be used from anywhere on your system. This is the core philosophy of the tool - having a single, universally accessible command to create Python virtual environments.

On Linux systems, Python's PEP 668 restrictions prevent installing packages globally with pip by default. This creates a logical paradox if you try to install Init-Venv via PyPI:

- Init-Venv is meant to **create** virtual environments
- Installing via pip on modern Linux systems requires you to be **inside** a virtual environment
- This defeats the purpose: you'd have a venv manager inside a venv!

**Therefore, on Linux, the binary installation is the recommended approach.** This allows Init-Venv to exist at the system level and fulfill its intended purpose as a global tool.

---

## Installation Steps

### 1. Download the Binary

Download the latest Linux binary from one of these sources:

- **SourceForge**: [https://sourceforge.net/projects/init-venv/files/](https://sourceforge.net/projects/init-venv/files/)
- **GitHub Releases**: [https://github.com/Dev2Forge/Init-Venv/releases](https://github.com/Dev2Forge/Init-Venv/releases)

Choose the appropriate architecture for your system:
- `InitVenv-linux-x64` for 64-bit Intel/AMD systems
- `InitVenv-linux-arm64` for ARM64 systems (e.g., Raspberry Pi 4/5)

### 2. Extract and Prepare

Once downloaded, extract the binary if it's in an archive, or move it directly to a suitable location:

```bash
# Create a directory for local binaries (if it doesn't exist)
mkdir -p ~/.local/bin

# Move the downloaded binary
mv ~/Downloads/InitVenv-linux-x64 ~/.local/bin/initvenv
```

### 3. Make it Executable

Give the binary executable permissions:

```bash
chmod +x ~/.local/bin/initvenv
```

### 4. Create Symbolic Link (Recommended)

To make the `initvenv` command available system-wide, create a symbolic link in a directory that's already in your system PATH, such as `/usr/local/bin`:

```bash
sudo ln -s ~/.local/bin/initvenv /usr/local/bin/initvenv
```

Alternatively, if you don't have sudo access or prefer not to use it:

```bash
# Ensure ~/.local/bin is in your PATH (only add if not already present)
if ! grep -q '$HOME/.local/bin' ~/.bashrc; then
  echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
fi
source ~/.bashrc
```

For Zsh users:

```bash
# Ensure ~/.local/bin is in your PATH (only add if not already present)
if ! grep -q '$HOME/.local/bin' ~/.zshrc; then
  echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
fi
source ~/.zshrc
```

**Verify the installation:**

```bash
which initvenv
# Should output: /usr/local/bin/initvenv or ~/.local/bin/initvenv

initvenv --version
```

---

## Usage

Once installed, you can use Init-Venv from any directory with a single command:

```bash
# Create a venv in the current directory
initvenv .

# Create a venv at a specific path
initvenv /path/to/your/project

# Create a venv at a relative path
initvenv ./my-project
```

The command will:
1. Create a Python virtual environment (`.venv`) in the specified directory
2. Activate the virtual environment
3. Install packages from `requirements.txt` (if present)
4. Keep the terminal ready for continued work

**Important**: Make sure your `requirements.txt` file exists **before** running `initvenv`, as dependencies are only installed during the initial setup.

---

## Alternative: Manual PATH Setup

If you prefer not to use a symbolic link, you can add the binary location directly to your PATH. 

**Note**: Check if the path is already in your configuration file before adding to avoid duplicates:

```bash
# Check if already in PATH
grep '$HOME/.local/bin' ~/.bashrc  # for Bash
grep '$HOME/.local/bin' ~/.zshrc   # for Zsh

# If not present, add it manually by editing the file
# Add this line to ~/.bashrc or ~/.zshrc:
export PATH="$HOME/.local/bin:$PATH"
```

Then reload your shell configuration:

```bash
source ~/.bashrc  # or source ~/.zshrc
```

---

<div class="giscus"></div>
