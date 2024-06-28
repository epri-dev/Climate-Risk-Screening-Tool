from auth import get_access_token
from helpers import call_endpoint, EndpointException
import auth


def import_historical_files(file_name):
    call_endpoint("POST", "register_file", {"file_name": file_name})
    print("Registered " + file_name)
    call_endpoint("POST", "import_historical", {"file_name": file_name})
    print("Imported " + file_name)


def import_projected_files(file_name, load_folder_names):
    call_endpoint("POST", "register_file", {"file_name": file_name})
    print("Registered " + file_name)
    call_endpoint("POST", "import_projected", {"file_name": file_name})
    print("Imported " + file_name)
    call_endpoint(
        "POST",
        "import_load_data",
        {"file_name": file_name, "folder_name": load_folder_names},
    )
    print("Load Imported " + file_name)


def main():
    username = "admin"
    password = "Deft303@"
    station_location_file = "station_location_texas.csv"
    historical_file_names = ["TEXAS_27st_1951_2021_historical.nc"]

    # projected_file_names = ["Texas_2035_Projected_Data.nc"]
    projected_file_names = [
        "TEXAS_GFDL_ssp126_27st_1951_2021_projected_2035.nc",
        "TEXAS_GFDL_ssp370_27st_1951_2021_projected_2035.nc",
        "TEXAS_MPI_ssp126_27st_1951_2021_projected_2035.nc",
        "TEXAS_MPI_ssp370_27st_1951_2021_projected_2035.nc",
        "TEXAS_MRI_ssp126_27st_1951_2021_projected_2035.nc",
        "TEXAS_MRI_ssp370_27st_1951_2021_projected_2035.nc",
        "TEXAS_IPSL_ssp126_27st_1951_2021_projected_2035.nc",
        "TEXAS_IPSL_ssp370_27st_1951_2021_projected_2035.nc",
        "TEXAS_UKESM_ssp126_27st_1951_2021_projected_2035.nc",
        "TEXAS_UKESM_ssp370_27st_1951_2021_projected_2035.nc",
    ]
    load_folder_name = "2035_TEXAS"

    try:
        auth.access_token = get_access_token(username, password)

        # Comment if station locations are imported
        call_endpoint(
            "POST", "import_station_locations", {"file_name": station_location_file}
        )

        # Comment if historical files are already imported
        print("importing historical weather...")
        for file_name in historical_file_names:
            import_historical_files(file_name)

        print("importing projected weather...")
        for projected_file_name in projected_file_names:
            import_projected_files(projected_file_name, load_folder_name)

    except EndpointException as e:
        print(str(e))
    except Exception as e:
        print(str(e))
        raise e


if __name__ == "__main__":
    main()
