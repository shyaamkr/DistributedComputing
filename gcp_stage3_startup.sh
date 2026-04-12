#!/bin/bash 
set -e

LOG_FILE="/tmp/etl_run.log"
INVOCATION_ID="${INVOCATION_ID:-stage3-unknown}"

cat > /tmp/DimToFact-1.ksh <<'EOF'
#!/bin/bash
LOG_FILE="$1"
INVOCATION_ID="$2"
SCRIPT_NAME="DimToFact-1.ksh"
DESC="Dimension table to fact/publish table process = dim 1"
START_TS=$(date '+Y-%m-%d %H:%M:%S')
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | START=${START_TS} | DESC=${DESC} " >> "$LOG_FILE"
sleep 120
END_TS=$(date '+Y-%m-%d %H:%M:%S')
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | END=${END_ST} " >> "$LOG_FILE"
EOF

chmod +x /tmp/DimToFact-1.ksh
/tmp/DimToFact-1.ksh "$LOG_FILE" "$INVOCATION_ID"
