---
layout: page
title: Download
permalink: /view/download
---

<div class="center">
    <button class="itch-download-btn" type="button" id="download_button">Download Now!</button>
</div>

<div class="center" style="margin-top: 20px;">
    <a href="https://sourceforge.net/projects/init-venv/files/latest/download" rel="nofollow">
        <img alt="Download Init-Venv" src="https://a.fsdn.com/con/app/sf-download-button" width="276" height="48" srcset="https://a.fsdn.com/con/app/sf-download-button?button_size=2x 2x">
    </a>
</div>

<nav id="toc">
  <h3>Table of Contents</h3>
  <ul>
    <li><a href="#original-version-c-native-version">Original Version (C# native version)</a></li>
    <ul>
      <li><a href="#blue-screen-solution-windows-run-prevention">Blue Screen Solution (Windows Run Prevention)</a></li>
    </ul>
    <li><a href="#sourceforge-download">SourceForge Download</a></li>
    <li><a href="#pip-install">pip install</a></li>
  </ul>
</nav>

## Original Version (C# native version)
1. Download from [itch.io](https://tutosrive.itch.io/initvenv)
2. Run the installer
3. The installer will:
   - Copy `InitVenv-{architecture}.exe` and `InitVenv.bat` to your chosen directory
   - Add the installation directory to system PATH

### Blue Screen Solution (Windows Run Prevention)
- <img src="https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@main/dev2forge/InitVenv/probl1.png" alt="probl1" loading="lazy">
- <img src="https://cdn.jsdelivr.net/gh/tutosrive/images-projects-srm-trg@main/dev2forge/InitVenv/probl2.png" alt="probl2" loading="lazy">

---

## SourceForge Download

You can also download Init-Venv from SourceForge, which provides binaries for multiple platforms including Windows and Linux:

<div class="center">
    <a href="https://sourceforge.net/projects/init-venv/files/latest/download" rel="nofollow">
        <img alt="Download Init-Venv" src="https://a.fsdn.com/con/app/sf-download-button" width="276" height="48" srcset="https://a.fsdn.com/con/app/sf-download-button?button_size=2x 2x">
    </a>
</div>

Visit the [Init-Venv SourceForge project page](https://sourceforge.net/projects/init-venv/) for all available downloads.

For Linux installation instructions using the binary, see our [Linux Installation Guide](/initvenv/view/linux-install).

---

## pip install

> Important: If you want the command to be available globally, you must install .__. in the global Python installation — that is, outside of virtual environments.

1. open a CMD and write
   ```shell
    pip install initvenv
   ```
2. Once installed, you can use it (As I said before, this version only allows calls from the console, not from Windows File Explorer)

<script type="text/javascript" src="https://static.itch.io/api.js"></script>
<script type="text/javascript">
  Itch.attachBuyButton(document.getElementById("download_button"), {
    // replace the following with the correct information about your game
    user: "tutosrive",
    game: "initvenv"
  });
</script>

---

<div class="giscus"></div>
