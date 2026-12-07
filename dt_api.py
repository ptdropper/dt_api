import argparse
import configparser
import os

import dependencytrack


# Use the Dependency Track Administrator Team and enable the following capabilities

#    POLICY_MANAGEMENT
#    POLICY_VIOLATION_ANALYSIS
#    VIEW_POLICY_VIOLATION


def dt_api_read_config():
    """Read configuration data from a file

    :return: a list of configuration data
    :rtype: list()
    :raises DependencyTrackApiError: if the REST call failed
    """
    path = 'config.ini'
    isExist = os.path.isfile(path)
    if isExist == False:
        print('Creating config.ini with default content, please edit the file to add values.')
        f = open(path, "w")
        f.write("[Dependency_Track_Server_Host]\n")
        f.write("host_name = <replace with server hosting Dependency Track >\n")
        f.write("api_key   = <replace with the Administrator Team API Key value >\n")
        f.write("host_port = <replace with the Dependency Track frontend port number (the fronted) >\n")
        f.write("api_port  = <replace with the Dependency Track API port number (the apiserver) > \n")
        f.close()
        exit(1)
    # Create a ConfigParser object
    config = configparser.ConfigParser()
    config.read(path)

    # Access values from the configuration file
    host_name = config.get('Dependency_Track_Server_Host', 'host_name')
    api_key   = config.get('Dependency_Track_Server_Host', 'api_key')
    host_port = config.get('Dependency_Track_Server_Host', 'host_port')
    api_port  = config.get('Dependency_Track_Server_Host', 'api_port')

    # Return a dictionary with the retrieved values
    config_values = {
        'host_name': host_name,
        'api_key'  : api_key,
        'host_port': host_port,
        'api_port' : api_port,
    }
    return config_values


# user input is needed for the following
# 1. the server name/ip address provided by config.ini
# 2. the Dependency Track project name
# 3. the project version

config_data = dt_api_read_config()
dt_api_host_name = config_data['host_name']
dt_api_host_port = config_data['host_port']
dt_api_key = config_data['api_key']
dt_api_port = config_data['api_port']

parser = argparse.ArgumentParser(description="<product name> <product version>")
parser.add_argument("product_name", type=str)
parser.add_argument("product_version", type=str)
args = parser.parse_args()

print(args.product_name)
print(args.product_version)

# Be certain that the following url does not end with a forward slash "/'
url = "http://" + str(dt_api_host_name) + ":" + str(dt_api_port)  # ":8085"

try:
    # creates the required connection to Dependency track
    dt = dependencytrack.DependencyTrack(url, dt_api_key)
except dependencytrack.DependencyTrackApiError:
    print("Cannot connect to server.")
    exit(-1)

try:
    response = dt.search_project(args.product_name)
except dependencytrack.DependencyTrackApiError:
    print("Cannot find project doing a search on the name provided.")
    exit(-2)

prod_uuid = 0

if len(response) == 0:
    print("Nothing found for this search ")
    exit(-3)

for response_dict in response:
    prod_version = str(args.product_version)
    found_version = str(response_dict["version"])
    if prod_version == found_version:
        prod_uuid = response_dict["uuid"]
        print("Found version ", response_dict["version"], "match to uuid", prod_uuid)
        break

dt.get_project_vdr(prod_uuid, args.product_name, args.product_version)
dt.get_product_policy_violations(prod_uuid, args.product_name, args.product_version)

def main():
    ...

if __name__ == "__main__":
    main()