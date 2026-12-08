"""Command-line reporting tool for Dependency-Track VDR and policy violations."""

import argparse
import configparser
import os
import sys

import dependencytrack


CONFIG_FILE = "config.ini"


def dt_api_read_config():
    """Read configuration data from a file.

    :return: configuration data
    :rtype: dict
    """
    if not os.path.isfile(CONFIG_FILE):
        print(
            "Creating config.ini with default content. "
            "Please edit the file to add values."
        )
        with open(CONFIG_FILE, "w", encoding="utf-8") as config_file:
            config_file.write("[Dependency_Track_Server_Host]\n")
            config_file.write(
                "host_name = <replace with server hosting Dependency Track>\n"
            )
            config_file.write(
                "api_key = <replace with the Administrator Team API Key value>\n"
            )
            config_file.write(
                "host_port = <replace with the Dependency Track frontend port>\n"
            )
            config_file.write(
                "api_port = <replace with the Dependency Track API port>\n"
            )
        sys.exit(1)

    config = configparser.ConfigParser()
    config.read(CONFIG_FILE)

    return {
        "host_name": config.get("Dependency_Track_Server_Host", "host_name"),
        "api_key": config.get("Dependency_Track_Server_Host", "api_key"),
        "host_port": config.get("Dependency_Track_Server_Host", "host_port"),
        "api_port": config.get("Dependency_Track_Server_Host", "api_port"),
    }


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="<product name> <product version>")
    parser.add_argument("product_name", type=str)
    parser.add_argument("product_version", type=str)
    return parser.parse_args()


def find_project_uuid(response, product_version):
    """Find a project UUID in a Dependency-Track search response.

    :param response: project search response
    :type response: list
    :param product_version: requested product version
    :type product_version: str
    :return: matching project UUID
    :rtype: str
    """
    if not response:
        print("Nothing found for this search")
        sys.exit(-3)

    for response_dict in response:
        found_version = str(response_dict["version"])
        if str(product_version) == found_version:
            product_uuid = response_dict["uuid"]
            print(
                "Found version",
                response_dict["version"],
                "match to uuid",
                product_uuid,
            )
            return product_uuid

    print("No matching version found for this search")
    sys.exit(-4)


def main():
    """Run the Dependency-Track reporting command-line tool."""
    config_data = dt_api_read_config()
    dt_api_host_name = config_data["host_name"]
    dt_api_key = config_data["api_key"]
    dt_api_port = config_data["api_port"]

    args = parse_arguments()

    print(args.product_name)
    print(args.product_version)

    # Be certain that the following URL does not end with a forward slash.
    dependency_track_url = f"http://{dt_api_host_name}:{dt_api_port}"

    try:
        dt_client = dependencytrack.DependencyTrack(dependency_track_url, dt_api_key)
    except dependencytrack.DependencyTrackApiError:
        print("Cannot connect to server.")
        sys.exit(-1)

    try:
        response = dt_client.search_project(args.product_name)
    except dependencytrack.DependencyTrackApiError:
        print("Cannot find project doing a search on the name provided.")
        sys.exit(-2)

    product_uuid = find_project_uuid(response, args.product_version)

    dt_client.get_project_vdr(product_uuid, args.product_name, args.product_version)
    dt_client.get_product_policy_violations(
        product_uuid,
        args.product_name,
        args.product_version,
    )


if __name__ == "__main__":
    main()