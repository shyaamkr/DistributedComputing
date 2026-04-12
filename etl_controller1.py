import subprocess
import uuid
from datetime import datetime
from pathlib import Path
import time

# --- Configuration ---
PROJECT_ID = "vcc-assignment-3-489912"
ZONE = "asia-south1"
MACHINE_TYPE = "e2-micro"
IMAGE_FAMILY = "debian-12"
IMAGE_PROJECT = "debian-cloud"

BASE_DIR = Path("/home/vm1-kali-admin/vcc-final-project1/vcc-etl-finalproject")
LOG_FILE = BASE_DIR / "etl_run.log"

# --- Helper Functions ---

def ts() -> str:
    """Returns current timestamp."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def append_log(line: str) -> None:
    """Appends a single line to the local log file."""
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{ts()} | {line}\n")

def run_cmd(cmd: list[str]) -> None:
    """Logs the command and executes it using subprocess."""
    append_log(f"EXECUTING_CMD: {' '.join(cmd)}")
    # check=True will raise an exception if the command fails
    subprocess.run(cmd, check=True)

# --- Pipeline Stages ---

def run_local_stage1() -> None:
    """Executes the local .ksh scripts in parallel."""
    invocation_id = f"Stage1-{uuid.uuid4().hex[:8]}"
    
    print(f"Starting local Stage 1 scripts in: {BASE_DIR}")
    
    # Check if files exist before running to avoid obscure bash errors
    s1 = BASE_DIR / "FiletoStage-1.ksh"
    s2 = BASE_DIR / "FiletoStage-2.ksh"
    
    if not s1.exists() or not s2.exists():
        raise FileNotFoundError(f"Missing script files in {BASE_DIR}")

    p1 = subprocess.Popen(
        ["bash", str(s1), str(LOG_FILE), invocation_id]
    )
    p2 = subprocess.Popen(
        ["bash", str(s2), str(LOG_FILE), invocation_id]
    )

    rc1 = p1.wait()
    rc2 = p2.wait()

    if rc1 != 0 or rc2 != 0:
        append_log(f"ERROR: Stage 1 failed with return codes {rc1}, {rc2}")
        raise RuntimeError("Stage 1 failed")
    
    append_log(f"SUCCESS: Stage 1 local scripts completed.")

def create_vm(instance_name: str, startup_script: Path, invocation_id: str) -> None:
    """Creates a GCP VM instance with metadata."""
    run_cmd([
        "gcloud", "compute", "instances", "create", instance_name,
        "--project", PROJECT_ID,
        "--zone", ZONE,
        "--machine-type", MACHINE_TYPE,
        "--image-family", IMAGE_FAMILY,
        "--image-project", IMAGE_PROJECT,
        "--metadata-from-file", f"startup-script={startup_script}",
        "--metadata", f"INVOCATION_ID={invocation_id}", # Fixed 'medatata' typo
    ])

def wait_for_vm_startup(seconds: int = 120) -> None:
    """Wait for the VM to initialize and run the startup script."""
    print(f"Waiting {seconds}s for VM and startup script...")
    time.sleep(seconds)

def fetch_remote_log(instance_name: str, local_target: Path) -> None:
    """Copies the log file from the remote VM to local."""
    subprocess.run([
        "gcloud", "compute", "scp",
        f"{instance_name}:/tmp/etl_run.log",
        str(local_target),
        "--zone", ZONE,
        "--project", PROJECT_ID
    ], check=False)

def merge_remote_log(temp_file: Path) -> None:
    """Appends content of remote log to the master log."""
    if temp_file.exists():
        with open(temp_file, "r", encoding="utf-8") as src, open(LOG_FILE, "a", encoding="utf-8") as dst:
            dst.write("\n--- REMOTE LOG START ---\n")
            dst.write(src.read())
            dst.write("\n--- REMOTE LOG END ---\n")
        temp_file.unlink() # Delete temp file after merging

def delete_vm(instance_name: str, invocation_id: str) -> None:
    """Deletes the GCP VM instance."""
    run_cmd([
        "gcloud", "compute", "instances", "delete", instance_name,
        "--project", PROJECT_ID,
        "--zone", ZONE,
        "--quiet",
    ])
    append_log(f"INVOCATION_ID={invocation_id} | INSTANCE={instance_name} | TERMINATED")

def run_stage_on_gcp(stage_name: str, startup_script: str) -> None:
    """Orchestrates the lifecycle of a GCP-based ETL stage."""
    # Fixed uuid64() to uuid4()
    invocation_id = f"{stage_name}-{uuid.uuid4().hex[:8]}"
    instance_name = f"{stage_name}-{uuid.uuid4().hex[:6]}"
    remote_log_path = BASE_DIR / f"{instance_name}.log"
    
    print(f"Starting {stage_name} on GCP...")
    create_vm(instance_name, BASE_DIR / startup_script, invocation_id)
    wait_for_vm_startup()
    fetch_remote_log(instance_name, remote_log_path)
    merge_remote_log(remote_log_path)
    delete_vm(instance_name, invocation_id)
    
def main() -> None:
    # Ensure directory and log file exist
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    LOG_FILE.touch(exist_ok=True)
    
    append_log(f"PIPELINE_START")
    
    try:
        run_local_stage1()
        run_stage_on_gcp("stage2", "gcp_stage2_startup.sh")
        run_stage_on_gcp("stage3", "gcp_stage3_startup.sh")
        append_log(f"PIPELINE_SUCCESS")
    except Exception as e:
        append_log(f"PIPELINE_FAILED | Error: {str(e)}")
        print(f"Pipeline failed: {e}")
    finally:
        append_log(f"PIPELINE_END")
    

if __name__ == "__main__":
    main()