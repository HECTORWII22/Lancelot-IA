#!/data/data/com.termux/files/usr/bin/bash
set -u

section() { printf '\n===== %s =====\n' "$1"; }

section "LANCELOT 2.0 DEVICE DIAGNOSTICS"
section "DEVICE"
printf 'Manufacturer: '; getprop ro.product.manufacturer 2>/dev/null || true
printf 'Model: '; getprop ro.product.model 2>/dev/null || true
printf 'Android: '; getprop ro.build.version.release 2>/dev/null || true
printf 'SDK: '; getprop ro.build.version.sdk 2>/dev/null || true

section "CPU"
printf 'Architecture: '; uname -m
printf 'ABI list: '; getprop ro.product.cpu.abilist 2>/dev/null || true
printf 'CPU cores: '; grep -c '^processor' /proc/cpuinfo 2>/dev/null || true
grep -m 1 -E 'Hardware| model name' /proc/cpuinfo 2>/dev/null || true

section "MEMORY"
grep -E 'MemTotal|MemAvailable|SwapTotal|SwapFree' /proc/meminfo 2>/dev/null || true

section "STORAGE"
df -h "$HOME" 2>/dev/null || true

section "TERMUX"
printf 'PREFIX=%s\n' "${PREFIX:-unknown}"
printf 'HOME=%s\n' "$HOME"
printf '\nDiagnostics only: no packages installed, no files modified.\n'
