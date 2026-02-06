# package.py
# -*- coding: utf-8 -*-
name = "gyp"
version = "0.1"
authors = ["M83"]
description = "Generate project build files with GYP (Generate Your Projects)"
requires = []

variants = [
    ["python-3.9"],
    ["python-3.10"],
    ["python-3.11"],
    ["python-3.12"],
    ["python-3.13"],
]

build_requires = []

build_command = "python {root}/rezbuild.py {install}"

def commands():
    import os
    env.PATH.prepend("{root}/bin")
    py_ver = os.environ.get("REZ_PYTHON_MAJOR_VERSION", "3")
    py_minor = os.environ.get("REZ_PYTHON_MINOR_VERSION", "13")
    env.PYTHONPATH.prepend(f"{{root}}/lib/python{py_ver}.{py_minor}/site-packages")

# Python 에 소스로 직접 설치 하는 방법.
# rez-env python-3.13
# git clone https://chromium.googlesource.com/external/gyp.git ~/src/gyp
# cd ~/src/gyp
# python3 setup.py install
