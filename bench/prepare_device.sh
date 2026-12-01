#!/usr/bin/env bash
# Formats a USB pendrive partition with the file system under test and mounts it.
# DESTRUCTIVE: erases everything on the given partition.
#
# Usage: sudo bench/prepare_device.sh <partition> <ext4|btrfs> [mountpoint]
#   e.g. sudo bench/prepare_device.sh /dev/sdb1 ext4
set -euo pipefail

readonly DEFAULT_MOUNTPOINT=/mnt/iozone

die() {
  echo "erro: $*" >&2
  exit 1
}

usage() {
  echo "uso: sudo $0 <particao> <ext4|btrfs> [ponto_de_montagem]" >&2
  exit 2
}

require_usb_partition() {
  local partition=$1
  [[ -b $partition ]] || die "$partition não é um dispositivo de bloco"
  [[ $(lsblk -dno TYPE "$partition") == part ]] || die "$partition não é uma partição (ex.: /dev/sdb1)"

  local disk transport
  disk=/dev/$(lsblk -no PKNAME "$partition")
  transport=$(lsblk -dno TRAN "$disk")
  # Why: the only internal disk holds the OS; a typo here must never reach mkfs.
  [[ $transport == usb ]] || die "recusado: $disk não é USB (transporte: ${transport:-desconhecido})"
  if lsblk -no MOUNTPOINTS "$disk" | grep -qxE '/|/boot(/efi)?|/home'; then
    die "recusado: $disk contém um ponto de montagem do sistema"
  fi
}

confirm_erase() {
  local partition=$1
  lsblk -o NAME,MODEL,SIZE,FSTYPE,LABEL,MOUNTPOINTS "/dev/$(lsblk -no PKNAME "$partition")"
  echo
  read -rp "TODOS os dados de $partition serão apagados. Digite '$partition' para confirmar: " answer
  [[ $answer == "$partition" ]] || die "confirmação não confere; nada foi alterado"
}

format_partition() {
  local partition=$1 fs=$2
  case $fs in
    ext4) mkfs.ext4 -F -L IOZONE_EXT4 "$partition" ;;
    btrfs)
      command -v mkfs.btrfs >/dev/null || die "mkfs.btrfs ausente: sudo apt install btrfs-progs"
      mkfs.btrfs -f -L IOZONE_BTRFS "$partition"
      ;;
  esac
}

main() {
  [[ $# -ge 2 ]] || usage
  local partition=$1 fs=$2 mountpoint=${3:-$DEFAULT_MOUNTPOINT}
  [[ $fs == ext4 || $fs == btrfs ]] || die "sistema de arquivos não suportado: $fs (use ext4 ou btrfs)"
  [[ $EUID -eq 0 ]] || die "execute com sudo"

  require_usb_partition "$partition"
  confirm_erase "$partition"

  if findmnt -rno TARGET -S "$partition" >/dev/null; then
    umount --all-targets "$partition"
  fi
  format_partition "$partition" "$fs"

  mkdir -p "$mountpoint"
  mount "$partition" "$mountpoint"
  chown "${SUDO_USER:-root}:" "$mountpoint"
  echo "$partition formatada em $fs e montada em $mountpoint"
}

main "$@"
