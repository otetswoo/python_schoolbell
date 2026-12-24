#!/usr/bin/env bash
# Shared helpers for Linux package builds (DEB, RPM source, AppImage).
# This file is sourced by build scripts; it is not invoked directly.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
BUILD_ROOT="$PROJECT_ROOT/build"
DIST_DIR="$PROJECT_ROOT/dist"

APP_ID="school-bell"
APP_NAME="School Bell"
APP_NAME_RU="Школьные звонки"
APP_MAINTAINER="otetswoo"
APP_SUMMARY="School bell automation with schedule, break music, anthem and announcements"
APP_SUMMARY_RU="Автоматизация школьных звонков: расписание, музыка на переменах, гимн и объявления"
APP_URL="https://github.com/otetswoo/python_schoolbell"

mkdir -p "$BUILD_ROOT" "$DIST_DIR"

die() {
    echo "ERROR: $*" >&2
    exit 1
}

require_command() {
    command -v "$1" >/dev/null 2>&1 || die "Не найден инструмент '$1'. Установите его и повторите сборку."
}

read_version() {
    local version
    version="$(sed -n 's/^VERSION[[:space:]]*=[[:space:]]*"\([^"]*\)".*/\1/p' \
        "$PROJECT_ROOT/src/config.py" | head -n 1)"
    [ -n "$version" ] || die "Не удалось прочитать VERSION из src/config.py"
    printf '%s\n' "$version"
}

# Copies only read-only application resources. Never copies preferences,
# logs, music, tests, build artifacts or the local git metadata.
copy_app_files() {
    local dest="$1"
    mkdir -p "$dest"
    tar -C "$PROJECT_ROOT" \
        --exclude='__pycache__' \
        --exclude='*.pyc' \
        --exclude='*.pyo' \
        -cf - \
        school_bell.py src sounds schedule.yml README.md LICENSE \
        | tar -C "$dest" -xf -
}

render_icon() {
    local source="$1"
    local dest="$2"
    local size="$3"
    mkdir -p "$(dirname "$dest")"
    [ -f "$source" ] || die "Не найден исходный значок: $source"

    # Необязательное приведение к квадрату нужного размера, если доступен ImageMagick.
    if command -v magick >/dev/null 2>&1; then
        magick "$source" -resize "${size}x${size}" -background none -gravity center \
            -extent "${size}x${size}" "$dest"
    elif command -v convert >/dev/null 2>&1; then
        convert "$source" -resize "${size}x${size}" -background none -gravity center \
            -extent "${size}x${size}" "$dest" 2>/dev/null
    else
        cp "$source" "$dest"
    fi
}

install_square_icon() {
    local dest="$1"
    render_icon "$PROJECT_ROOT/src/school_bell.png" "$dest" 256
}

install_icon_sizes() {
    local icons_root="$1"
    local source="$PROJECT_ROOT/src/school_bell.png"
    [ -f "$source" ] || die "Не найден исходный значок: $source"
    for size in 16 24 32 48 64 128 256; do
        render_icon "$source" "$icons_root/${size}x${size}/apps/$APP_ID.png" "$size"
    done
}

write_desktop_entry() {
    local dest="$1"
    mkdir -p "$(dirname "$dest")"
    cat > "$dest" <<EOF
[Desktop Entry]
Type=Application
Name=$APP_NAME
Name[ru]=$APP_NAME_RU
Comment=$APP_SUMMARY
Comment[ru]=$APP_SUMMARY_RU
Exec=$APP_ID
Icon=$APP_ID
Terminal=false
Categories=Education;
Keywords=school;bell;schedule;automation;
Keywords[ru]=школа;звонок;расписание;автоматизация;
StartupWMClass=$APP_ID
StartupNotify=true
EOF
}

write_launcher() {
    local dest="$1"
    local app_dir="$2"
    mkdir -p "$(dirname "$dest")"
    cat > "$dest" <<EOF
#!/bin/sh
exec python3 "$app_dir/school_bell.py" "\$@"
EOF
    chmod 755 "$dest"
}

print_build_header() {
    local format="$1"
    echo "=========================================="
    echo " School Bell — $format build"
    echo " Version: $VERSION"
    echo " Project: $PROJECT_ROOT"
    echo "=========================================="
}
