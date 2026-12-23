#!/usr/bin/env bash
set -euo pipefail

# Быстрая установка русского переводчика интерфейса Antigravity Android
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOME_DIR="${HOME:-/data/user/0/com.agy/files}"
PREFIX_DIR="${PREFIX:-${HOME_DIR}/usr}"
STORE_DIR="${HOME_DIR}/.gemini/ru-i18n"

echo "==> Установка antigravity-android-patch-ru..."

mkdir -p "${STORE_DIR}" "${PREFIX_DIR}/bin"

cp -f "${SCRIPT_DIR}/src/build_ru_i18n.py" "${STORE_DIR}/build_ru_i18n.py"
cp -f "${SCRIPT_DIR}/dist/ru_i18n.js" "${STORE_DIR}/ru_i18n.js"
cp -f "${SCRIPT_DIR}/tools/pack_apk.py" "${STORE_DIR}/pack_apk.py"
cp -f "${SCRIPT_DIR}/tools/sign_apk.py" "${STORE_DIR}/sign_apk.py"
cp -f "${SCRIPT_DIR}/bin/agy-ru" "${PREFIX_DIR}/bin/agy-ru"

chmod +x "${PREFIX_DIR}/bin/agy-ru" "${STORE_DIR}/build_ru_i18n.py" "${STORE_DIR}/pack_apk.py" "${STORE_DIR}/sign_apk.py"

if command -v agy-fix-paths >/dev/null 2>&1; then
  agy-fix-paths >/dev/null 2>&1 || true
fi

bash "${PREFIX_DIR}/bin/agy-ru" install
bash "${PREFIX_DIR}/bin/agy-ru" test

echo ""
echo "Готово! Полностью закройте Antigravity из недавних приложений и откройте снова."
echo "Переключатель языка: Настройки -> Внешний вид -> Язык интерфейса (Русский / English)."
