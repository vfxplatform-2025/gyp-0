# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True)

def clean_install_dir(path):
    if os.path.isdir(path):
        print(f"🧹 Removing install directory: {path}")
        shutil.rmtree(path)

def build(source_path, build_path, install_path, targets):
    # 1) 버전
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "0.1")

    # 2) 소스 디렉토리 (get_source.sh 로 준비됨)
    src_dir = os.path.join(source_path, "source", f"gyp-{version}")

    # 3) 설치 루트 강제 지정 (variant 경로 포함)
    install_root = install_path
    if "install" in targets:
        variant_subpath = os.environ.get("REZ_BUILD_VARIANT_SUBPATH", "")
        install_root = f"/core/Linux/APPZ/packages/gyp/{version}/{variant_subpath}"
        clean_install_dir(install_root)

    # 4) Python site-packages 경로 생성
    py_major = os.environ.get("REZ_PYTHON_MAJOR_VERSION", "3")
    py_minor = os.environ.get("REZ_PYTHON_MINOR_VERSION", "13")
    py_ver = f"{py_major}.{py_minor}"
    site_packages = os.path.join(install_root, "lib", f"python{py_ver}", "site-packages")
    os.makedirs(site_packages, exist_ok=True)

    # 5) gyp 모듈(pylib/gyp) 복사
    src_pylib = os.path.join(src_dir, "pylib", "gyp")
    print(f"📄 Copying gyp module → {site_packages}/gyp")
    shutil.copytree(src_pylib, os.path.join(site_packages, "gyp"))

    # 6) 실행 스크립트 설치 (bin/gyp)
    bin_dir = os.path.join(install_root, "bin")
    os.makedirs(bin_dir, exist_ok=True)
    wrapper = os.path.join(bin_dir, "gyp")
    with open(wrapper, "w") as f:
        f.write(
            "#!/usr/bin/env python3\n"
            "import sys\n"
            "from gyp.gyp_main import main\n"
            "sys.exit(main())\n"
        )
    os.chmod(wrapper, 0o755)
    print(f"📄 Installed wrapper → {wrapper}")

    # 7) package.py 및 variant.json 복사
    if "install" in targets:
        server_base = f"/core/Linux/APPZ/packages/gyp/{version}"
        os.makedirs(server_base, exist_ok=True)

        # package.py 복사 (버전 루트에)
        pkg_py_src = os.path.join(source_path, "package.py")
        if os.path.isfile(pkg_py_src):
            dst = os.path.join(server_base, "package.py")
            print(f"Copying package.py -> {dst}")
            shutil.copy(pkg_py_src, dst)

        # variant.json 복사 (variant 폴더에)
        variant_json_src = os.path.join(build_path, "variant.json")
        if os.path.isfile(variant_json_src):
            dst = os.path.join(install_root, "variant.json")
            print(f"Copying variant.json -> {dst}")
            shutil.copy(variant_json_src, dst)

    print(f"gyp {version} (Python {py_ver}) install completed into {install_root}")

if __name__ == "__main__":
    build(
        source_path  = os.environ.get("REZ_BUILD_SOURCE_PATH", ""),
        build_path   = os.environ.get("REZ_BUILD_PATH", ""),
        install_path = os.environ.get("REZ_BUILD_INSTALL_PATH", ""),
        targets      = sys.argv[1:]
    )

