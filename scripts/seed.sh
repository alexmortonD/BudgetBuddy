#!/usr/bin/env bash
set -euo pipefail
DATA_DIR=${1:-data}
mkdir -p "$DATA_DIR"
cat > "$DATA_DIR/entries.csv" <<EOF
2025-05-01,coffee,12.50,iced latte
2025-05-02,groceries,34.10,veggies
2025-05-03,transport,2.75,metro
EOF
echo "seeded $DATA_DIR/entries.csv"

