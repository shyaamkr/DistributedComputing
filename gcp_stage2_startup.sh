#!/bin/bash 
set -e

LOG_FILE="/tmp/etl_run.log"
INVOCATION_ID="${INVOCATION_ID:-stage2-unknown}"

cat > /tmp/StageToDim-1.ksh <<'EOF'
#!/bin/bash
LOG_FILE="$1"
INVOCATION_ID="$2"
SCRIPT_NAME="StageToDim-1.ksh"
DESC="Landing table to dimension table process = dim 1"
START_TS=$(date '+Y-%m-%d %H:%M:%S')
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | START=${START_TS} | DESC=${DESC} " >> "$LOG_FILE"
sleep 60
END_TS=$(date '+Y-%m-%d %H:%M:%S')
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | END=${END_ST} " >> "$LOG_FILE"
EOF

cat > /tmp/StageToDim-2.ksh <<'EOF'
#!/bin/bash
LOG_FILE="$1"
INVOCATION_ID="$2"
SCRIPT_NAME="StageToDim-2.ksh"
DESC="Landing table to dimension table process = dim 2"
START_TS=$(date '+Y-%m-%d %H:%M:%S')
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | START=${START_TS} | DESC=${DESC} " >> "$LOG_FILE"
sleep 60
END_TS=$(date '+Y-%m-%d %H:%M:%S')
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | END=${END_ST} " >> "$LOG_FILE"
EOF

cat > /tmp/StageToDim-3.ksh <<'EOF'
#!/bin/bash
LOG_FILE="$1"
INVOCATION_ID="$2"
SCRIPT_NAME="StageToDim-3.ksh"
DESC="Landing table to dimension table process = dim 3"
START_TS=$(date '+Y-%m-%d %H:%M:%S')
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | START=${START_TS} | DESC=${DESC} " >> "$LOG_FILE"
sleep 60
END_TS=$(date '+Y-%m-%d %H:%M:%S')
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | END=${END_ST} " >> "$LOG_FILE"
EOF

chmod +x /tmp/StageToDim-*.ksh

/tmp/StageToDim-1.ksh "$LOG_FILE" "$INVOCATION_ID" &
PID1=$!

/tmp/StageToDim-2.ksh "$LOG_FILE" "$INVOCATION_ID" &
PID2=$!

/tmp/StageToDim-3.ksh "$LOG_FILE" "$INVOCATION_ID" &
PID3=$!

wait $PID1 $PID2 $PID3

