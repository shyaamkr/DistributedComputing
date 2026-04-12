#!/bin/bash
# Fixed the curly brace syntax and the log file path typo
LOG_FILE="${1:-./etl_run.log}"
INVOCATION_ID="${2:-local-unknown}"
SCRIPT_NAME="FileToStage-2.ksh"
DESC="File to Landing table process - feed 2"

START_TS=$(date '+%Y-%m-%d %H:%M:%S')
# Fixed: changed $LOGFILE to $LOG_FILE
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | START=${START_TS} | DESC=${DESC}" >> "$LOG_FILE"

sleep 120

END_TS=$(date '+%Y-%m-%d %H:%M:%S')
echo "INVOCATION_ID=${INVOCATION_ID} | SCRIPT=${SCRIPT_NAME} | END=${END_TS}" >> "$LOG_FILE"
