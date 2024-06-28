# Project initialization
## Start the containers
- ./up.sh
## Drop existing db:
- open new terminal window and cd into the app root folder 
- cd into db_scripts directory
- then run: ./drop_db.sh 
## Then import core db: 
- cd into db_scripts directory
- then run: ./import_clean_db.sh

# Setting up files
## General information
In demo folder there is input folder. This folder contains following folders:
- load_profiles 
- locations
- nc_files
- power_systems
- risk_models
Files put into first 3 folders need to be synced. power_systems and risk_model files
are sent directly to an endpoint and they don't need to be synced. 

## Running both demo and server on local machine
### Using automated sync
Copy your files to respective folders in demo/input folder.
Set these flags in config.yml:
- sync_files_enabled: "yes"
- sync_type: "local"
And these in sysconfig.yml (file names are just an example). These values assume demo folder is in the app root folder (where deft.yml file is on the same level):
- src_predictive_target: "../nc_files/Texas_2035_Projected_Data.nc"
- src_historical_target: "../nc_files/Texas_Historical_Data.nc"
- weather_station_file_target: "../power_system_csv_files/station_location_texas.csv"
- load_folder_name_target: "../load_profiles/2035_TEXAS"
On each run this method will copy the files from input folder to the root respective folder. 
If files are big and you don't mind maintaining files in input and root (as opposed to only in input folder) folder you can use manual option.
### Manually
Set this flag in config.yml:
- sync_files_enabled: "no"
Copy load_profiles, locations and nc_files to root respective folders (where deft.yml is located) 

## Running demo on local and server on remote machine
Set these flags in config.yml:
- sync_files_enabled: "yes"
- sync_type: "remote_share"
In deft.yml on server add volume to backend service called share, for example:
backend:
    ...
    volumes:
      - ./share:/mnt/share
Add folders nc_files, locations and load_profiles to the share and copy files to the share.

## Running demo from container on local or remote machine
You can do "docker exec -it deft_backend_1 bash" to enter container and tun demo from there.
This is if you for example don't want to setup python virtual environment and dependencies on your local machine.
For this case everythins is the same as in "Running both demo and server on local machine" except that relative path will be one folder more back as demo is now now in root folder but in root/backend/. SysConfig file has by default this config, like so:
- src_predictive_target: "../../nc_files/Texas_2035_Projected_Data.nc"
- src_historical_target: "../../nc_files/Texas_Historical_Data.nc"
- weather_station_file_target: "../../power_system_csv_files/station_location_texas.csv"
- load_folder_name_target: "../../load_profiles/2035_TEXAS"
If you want to avoid copying of files same as in the first case you can choose to do it manually and the process is the same as in the first case

# Issues
## Backend cannot start (Waiting for postgres, or pip cannot reach server):
`docker stop $(docker ps -aq) && sudo systemctl restart NetworkManager docker`


