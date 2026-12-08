"""Dependency-Track project endpoint helpers."""

# Copyright 2020 Alvin Chen sonoma001@gmail.com
# SPDX-License-Identifier: GPL-2.0+

import io
import json
import logging

from exceptions import DependencyTrackApiError

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class Projects:
    """Class dedicated to project-related Dependency-Track endpoints."""

    def __init__(self):
        self.session = None
        self.paginated_param_payload = None
        self.api = None

    def list_projects(self):
        """List all projects accessible to the authenticated user.

        API Endpoint: GET /project

        :return: a list of projects
        :rtype: list
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + "/project",
            params=self.paginated_param_payload,
        )

        if response.status_code == 200:
            return response.json()

        description = "Unable to get a list of projects"
        raise DependencyTrackApiError(description, response)

    def get_project_property(self, uuid):
        """Get details of project properties.

        API Endpoint: GET /project/{uuid}/property

        :param uuid: the UUID of the project to be analyzed
        :type uuid: str
        :return: the requested project properties
        :rtype: list
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/project/{uuid}/property",
            params=self.paginated_param_payload,
        )
        if response.status_code == 200:
            return response.json()

        description = f"Error while getting property for project {uuid}"
        raise DependencyTrackApiError(description, response)

    def get_project_dependency(self, uuid):
        """Get details of project dependencies.

        API Endpoint: GET /dependency/project/{uuid}

        :param uuid: the UUID of the project to be analyzed
        :type uuid: str
        :return: the requested project dependencies
        :rtype: dict
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/dependency/project/{uuid}",
            params=self.paginated_param_payload,
        )
        if response.status_code == 200:
            return response.json()

        description = f"Error while getting dependency for project {uuid}"
        raise DependencyTrackApiError(description, response)

    def get_project(self, uuid):
        """Get details of a project.

        API Endpoint: GET /project/{uuid}

        :param uuid: the UUID of the project to be analyzed
        :type uuid: str
        :return: the requested project
        :rtype: dict
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/project/{uuid}/",
            params=self.paginated_param_payload,
        )
        if response.status_code == 200:
            return response.json()

        description = f"Error while getting project {uuid}"
        raise DependencyTrackApiError(description, response)

    def get_project_vdr(self, uuid, name, version):
        """Get the VDR file for a project.

        API Endpoint: GET /v1/bom/cyclonedx/project/{project_uuid}

        :param uuid: the UUID of the project to be analyzed
        :param name: the name of the project for which a VDR is requested
        :param version: the version of the project for which a VDR is requested
        :return: None
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/bom/cyclonedx/project/{uuid}?variant=vdr",
            params=self.paginated_param_payload,
        )

        if response.status_code != 200:
            description = f"Error while getting project {uuid}"
            raise DependencyTrackApiError(description, response)

        output_path = f"{name}_{version}_VDR.json"
        with io.open(output_path, "w", encoding="utf-8") as output_file_handle:
            print(response.text, file=output_file_handle)

    def get_product_policy_violations(self, uuid, name, version):
        """Get policy violations for a specific product version.

        Requires the Administrator team to have the following Dependency-Track
        permissions:

        - POLICY_MANAGEMENT
        - POLICY_VIOLATION_ANALYSIS
        - VIEW_POLICY_VIOLATION

        API Endpoint: GET /v1/violation/project/{uuid}

        :param uuid: the UUID of the project to be analyzed
        :param name: the name of the project
        :param version: the version of the project
        :return: None
        :raises DependencyTrackApiError: if the REST call failed
        """
        response_api = self.session.get(self.api + f"/violation/project/{uuid}")
        if response_api.status_code != 200:
            description = f"Error while getting project {uuid}"
            raise DependencyTrackApiError(description, response_api)

        json_object = json.loads(response_api.text)
        json_formatted_str = json.dumps(json_object, indent=2)

        output_path = f"{name}_{version}_policy_violations.json"
        with io.open(output_path, "w", encoding="utf-8") as output_file_handle:
            print(json_formatted_str, file=output_file_handle)
