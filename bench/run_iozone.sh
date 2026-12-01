#!/usr/bin/env bash
# Runs the IOZone test matrix N times on a mounted file system and stores the
# Excel-style reports in results/<fs>/run-<i>.txt.
#
# Usage: bench/run_iozone.sh <mountpoint> <ext4|btrfs> [repetitions]
# Env overrides: MIN_FILE MAX_FILE MIN_RECORD MAX_RECORD, QUICK=1 for a smoke test.
set -euo pipefail

readonly REPO_ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
readonly DEFAULT_REPETITIONS=3
MIN_FILE=${MIN_FILE:-64m}
MAX_FILE=${MAX_FILE:-1g}
MIN_RECORD=${MIN_RECORD:-64k}
MAX_RECORD=${MAX_RECORD:-16m}

die() {
  echo "erro: $*" >&2
  exit 1
}

usage() {
  echo "uso: $0 <ponto_de_montagem> <ext4|btrfs> [repeticoes]" >&2
  exit 2
}

require_mounted_fs() {
  local mountpoint=$1 expected_fs=$2 actual_fs
  # Why -M: a plain directory on / would silently benchmark the system NVMe instead.
  actual_fs=$(findmnt -no FSTYPE -M "$mountpoint") || die "$mountpoint não é um ponto de montagem"
  [[ $actual_fs == "$expected_fs" ]] || die "$mountpoint está em $actual_fs, não em $expected_fs"
}

require_free_space() {
  local mountpoint=$1 needed available
  needed=$(numfmt --from=iec "${MAX_FILE^^}")
  available=$(df --output=avail -B1 "$mountpoint" | tail -1)
  ((available > needed * 2)) || die "espaço livre insuficiente em $mountpoint para arquivos de $MAX_FILE"
}

build_iozone_args() {
  local -n args_out=$1
  local test_file=$2
  # -I: O_DIRECT, bypasses the page cache so reads measure the device, not RAM.
  # -e: include fsync in timings so both file systems pay for durability.
  args_out=(-I -e -R -i 0 -i 1 -i 2 -f "$test_file")
  if [[ ${QUICK:-0} == 1 ]]; then
    args_out+=(-s 64m -r 1m)
  else
    args_out+=(-a -n "$MIN_FILE" -g "$MAX_FILE" -y "$MIN_RECORD" -q "$MAX_RECORD")
  fi
}

write_metadata() {
  local mountpoint=$1 out_file=$2 source
  local -a iozone_args
  build_iozone_args iozone_args "$mountpoint/iozone.tmp"
  source=$(findmnt -no SOURCE -M "$mountpoint")
  {
    echo "data: $(date --iso-8601=seconds)"
    echo "kernel: $(uname -r)"
    echo "iozone: $(iozone -v | grep -m1 -o 'Version.*')"
    echo "montagem: $(findmnt -no SOURCE,FSTYPE,OPTIONS -M "$mountpoint")"
    echo "dispositivo: $(lsblk -dno MODEL,SIZE,TRAN "/dev/$(lsblk -no PKNAME "$source")")"
    echo "parametros: iozone ${iozone_args[*]}"
  } >"$out_file"
}

main() {
  [[ $# -ge 2 ]] || usage
  local mountpoint=$1 fs=$2 repetitions=${3:-$DEFAULT_REPETITIONS}
  command -v iozone >/dev/null || die "iozone ausente: sudo apt install iozone3"
  require_mounted_fs "$mountpoint" "$fs"
  require_free_space "$mountpoint"

  local results_dir=$REPO_ROOT/results/$fs
  [[ ${QUICK:-0} == 1 ]] && results_dir=$REPO_ROOT/results/smoke-$fs
  if compgen -G "$results_dir/run-*.txt" >/dev/null; then
    die "$results_dir já tem resultados; mova-os antes de rodar de novo"
  fi
  mkdir -p "$results_dir"
  write_metadata "$mountpoint" "$results_dir/metadata.txt"

  local test_file=$mountpoint/iozone.tmp run
  local -a args
  build_iozone_args args "$test_file"
  for ((run = 1; run <= repetitions; run++)); do
    echo "[$(date +%T)] $fs: execução $run de $repetitions" >&2
    iozone "${args[@]}" >"$results_dir/run-$run.txt"
    rm -f "$test_file"
    sync
  done
  echo "resultados em $results_dir" >&2
}

main "$@"
