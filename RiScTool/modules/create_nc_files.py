import time
from auth import get_access_token
from helpers import call_endpoint, EndpointException
import auth


def main():
    username = "admin"
    password = "Deft303@"
    src_predictive = "Texas_2035_Projected_Data.nc"
    src_historical = "Texas_Historical_Data.nc"
    file_year = list(range(1951, 2022)) # start_year, end_year+1
    stations = list(range(26))
    scenarios = [["ssp126"],["ssp370"]]  # "SSP126", "SSP370"
    models = [["GFDL"],["IPSL"],["MPI"],["MRI"],["UKESM"]]  # "GFDL", "IPSL", "MPI", "MRI", "UKESM"

    try:
        auth.access_token = get_access_token(username, password)
        for scenario in scenarios:   
            for model in models:
                start = time.time()
                export_hist = "TEXAS_27st_" + str(file_year[0]) + "_" + str(file_year[len(file_year)-1]) + "_historical.nc"
                export_proj = "TEXAS_" + str(model[0]) + "_" + str(scenario[0]) + "_27st_" + str(file_year[0]) + "_" + str(file_year[len(file_year)-1]) + "_projected_2035.nc"
                call_endpoint("POST", 'export_nc_files',
                              {
                                  "historical_file_name": src_historical,
                                  "historical_exported_file_name": export_hist,
                                  "projected_file_name": src_predictive,
                                  "projected_exported_file_name": export_proj,
                                  "models": model,
                                  "scenarios": scenario,
                                  "stations": stations,
                                  "years": file_year
                              })
            print(export_hist + " | " + export_proj + " took " + str(time.time() - start) + " seconds")
    except EndpointException as e:
        print(str(e))
    except Exception as e:
        print(str(e))
        raise e


if __name__ == "__main__":
    main()

