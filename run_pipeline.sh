#!/usr/bin/env bash
# Orkestrator ekstraksi paper dan pemeriksaan duplikasi (macOS/Linux).
#
# Contoh:
#   ./run_pipeline.sh --setup
#   ./run_pipeline.sh
#   ./run_pipeline.sh --force --keep-refs
#   ./run_pipeline.sh --only paperBAB2
#   ./run_pipeline.sh --skip-duplicates

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR="$PROJECT_ROOT/.venv"
PYTHON="$VENV_DIR/bin/python"

SETUP=0
SKIP_DUPLICATES=0
EXTRACT_ARGS=()

while [[ $# -gt 0 ]]; do
    case "$1" in
        --setup) SETUP=1 ;;
        --force) EXTRACT_ARGS+=(--force) ;;
        --keep-refs) EXTRACT_ARGS+=(--keep-refs) ;;
        --skip-duplicates) SKIP_DUPLICATES=1 ;;
        --only)
            EXTRACT_ARGS+=(--only)
            shift
            while [[ $# -gt 0 && "$1" != --* ]]; do EXTRACT_ARGS+=("$1"); shift; done
            continue
            ;;
        *) echo "Opsi tidak dikenal: $1"; exit 2 ;;
    esac
    shift
done

if [[ ! -x "$PYTHON" ]]; then
    if [[ $SETUP -eq 0 ]]; then
        echo "Virtual environment belum ada."
        echo "Jalankan terlebih dahulu: ./run_pipeline.sh --setup"
        exit 2
    fi
    echo "[1/3] Membuat virtual environment..."
    python3 -m venv "$VENV_DIR"
fi

if [[ $SETUP -eq 1 ]]; then
    echo "[2/3] Memasang dependency dari requirements.txt..."
    "$PYTHON" -m pip install --upgrade pip
    "$PYTHON" -m pip install -r "$PROJECT_ROOT/requirements.txt"
fi

echo "[3/3] Menjalankan ekstraksi paper..."
"$PYTHON" "$PROJECT_ROOT/extract.py" ${EXTRACT_ARGS[@]+"${EXTRACT_ARGS[@]}"}

if [[ $SKIP_DUPLICATES -eq 0 ]]; then
    echo "Menjalankan pemeriksaan duplikasi..."
    set +e
    "$PYTHON" "$PROJECT_ROOT/check_duplicates.py" --root "$PROJECT_ROOT"
    status=$?
    set -e
    if [[ $status -eq 1 ]]; then
        echo "Pipeline selesai, tetapi ditemukan duplikat paper."
        exit 1
    elif [[ $status -ne 0 ]]; then
        echo "Pemeriksaan duplikasi gagal."
        exit $status
    fi
fi

echo "Pipeline selesai."
