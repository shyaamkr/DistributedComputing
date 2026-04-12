# DistributedComputing
Discuss about evolution of Distributed Computed and different type of machine setup. Data Replication and Availability is also discusseed. 

Pre-requisite: 

Step 1:
Setting up Google Account and project. 
	gcloud auth login
		Login to google account and setup project 
	gcloud config set project <<project>>
	gcloud config set compute/region <<region>>
  gcloud config set compute/zone <<region>>


Step 2: 
Copy below scripts to the directory:
etl_controller1.py
FiletoStage-1.ksh
FiletoStage-2.ksh
gcp_stage2_startup.sh
gcp_stage3_startup.sh

Step 3: 

7. In kali Linux 
	open 1 terminal / bash and execute the etl_controller1.py script. 
	This is the monitoring script that will evaluate the machine performance and issue command to invoke shell scripts 

        command to execute: 

        python3 etl_controller1.py


8. Logs will be generated under etl_logs.log file within the same directory where this script is executed. 
