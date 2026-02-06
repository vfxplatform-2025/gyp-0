#!/usr/bin/env bash
set -e

#------------------------------------------------------------------------------  
# 1) 버전 관리  
VERSION=0.1  

#------------------------------------------------------------------------------  
# 2) 경로 설정  
# 이 스크립트(get_source.sh)가 있는 디렉터리를 기준으로  
# source/gyp-<VERSION> 아래에 클론합니다.  
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"  
SRC_ROOT="${SCRIPT_DIR}/source"  
SRC_DIR="${SRC_ROOT}/gyp-${VERSION}"  

#------------------------------------------------------------------------------  
# 3) 원격 저장소 URL  
GIT_URL="https://chromium.googlesource.com/external/gyp.git"  

#------------------------------------------------------------------------------  
# 4) 준비: source 폴더 생성  
mkdir -p "${SRC_ROOT}"  

#------------------------------------------------------------------------------  
# 5) 기존 소스가 남아 있으면 삭제  
if [ -d "${SRC_DIR}" ]; then  
    echo "🔄 Cleaning existing source directory: ${SRC_DIR}"  
    rm -rf "${SRC_DIR}"  
fi  

#------------------------------------------------------------------------------  
# 6) 클론  
echo "🔽 Cloning gyp v${VERSION} from ${GIT_URL} → ${SRC_DIR}"  
git clone --depth 1 "${GIT_URL}" "${SRC_DIR}"  

echo "✅ gyp source ready at ${SRC_DIR}"  

