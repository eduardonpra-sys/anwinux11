#!/bin/bash
# AnWinux 11 - gera a ISO (Debian 12 i386) para o EEE PC 1002HA
# Rode num Debian 12 / Ubuntu com internet:  sudo ./build.sh
set -e
[ "$EUID" -eq 0 ] || { echo "Execute com sudo: sudo ./build.sh"; exit 1; }
cd "$(dirname "$0")"

apt-get install -y live-build debootstrap xorriso squashfs-tools python3
python3 tools/gen_assets.py

lb clean || true
lb config \
  --distribution bookworm \
  --architectures i386 \
  --linux-flavours 686 \
  --binary-images iso-hybrid \
  --archive-areas "main contrib non-free non-free-firmware" \
  --apt-recommends false \
  --iso-application "AnWinux" \
  --iso-volume "AnWinux 11" \
  --iso-publisher "AnWinux Project" \
  --debian-installer live \
  --bootappend-live "boot=live components quiet splash hostname=anwinux username=player locales=pt_BR.UTF-8 keyboard-layouts=br timezone=America/Sao_Paulo"

chmod +x config/hooks/live/*.hook.chroot config/includes.chroot/usr/local/bin/*
lb build 2>&1 | tee build.log
ls -lh *.iso
