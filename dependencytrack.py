"""Dependency-Track API client."""

# Copyright 2020 Alvin Chen sonoma001@gmail.com
# SPDX-License-Identifier: GPL-2.0+

import logging

import requests

from components import Components
from exceptions import DependencyTrackApiError
from licenses import Licenses
from projects import Projects

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class DependencyTrack(Projects, Components, Licenses):
    """Main Dependency-Track API class.

    Manipulation against a running Dependency-Track instance is performed using
    an API key.

    :param url: URL of the Dependency-Track instance
    :param api_key: The API key generated using the Dependency-Track UI
    :type url: str
    :type api_key: str
    """

    def __init__(self, url, api_key):
        super().__init__()
        self.host = url
        self.api_key = api_key

        self.api = self.host + "/api/v1"
        self.session = requests.Session()
        self.session.headers.update(
            {
                "X-Api-Key": self.api_key,
                "X-Total-Count": "5aa0",
            }
        )

        # Most APIs are paginated. If there are more than 100 results, paging is
        # required. Use a high page size for this reporting tool.
        self.paginated_param_payload = {
            "pageSize": "10000",
            "pageNumber": "1",
        }

        logger.info(
            "DependencyTrack instance against %s using %s",
            self.host,
            self.api,
        )

    def close(self):
        """Close the underlying HTTP session."""
        self.session.close()

    def search(self, query):
        """Search from the server.

        API endpoint: GET /search/{query}

        :return: the search result
        :rtype: dict
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/search/{query}",
            params=self.paginated_param_payload,
        )

        logger.debug("Search response: %s", response.text)
        logger.debug("Search URL: %s/search/%s", self.api, query)

        if response.status_code == 200:
            return response.json()["results"]

        description = "Error while searching"
        raise DependencyTrackApiError(description, response)

    def search_component(self, query):
        """Search components from the server.

        API endpoint: GET /component/?searchText={query}

        :return: the search result
        :rtype: dict
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/component/?searchText={query}",
            params=self.paginated_param_payload,
        )
        if response.status_code == 200:
            return response.json()

        description = "Error while searching components"
        raise DependencyTrackApiError(description, response)

    def search_project(self, query):
        """Search projects from the server.

        API endpoint: GET /project/?searchText={query}

        :return: the search result
        :rtype: dict
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/project/?searchText={query}",
            params=self.paginated_param_payload,
        )
        if response.status_code == 200:
            return response.json()

        description = "Error while searching projects"
        raise DependencyTrackApiError(description, response)

    def search_vulnerability(self, query):
        """Search vulnerabilities from the server.

        API endpoint: GET /vulnerability/?searchText={query}

        :return: the search result
        :rtype: dict
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/vulnerability/?searchText={query}",
            params=self.paginated_param_payload,
        )
        if response.status_code == 200:
            return response.json()

        description = "Error while searching vulnerabilities"
        raise DependencyTrackApiError(description, response)

    def search_license(self, query):
        """Search licenses from the server.

        API endpoint: GET /license/?searchText={query}

        :return: the search result
        :rtype: dict
        :raises DependencyTrackApiError: if the REST call failed
        """
        response = self.session.get(
            self.api + f"/license/?searchText={query}",
            params=self.paginated_param_payload,
        )
        if response.status_code == 200:
            return response.json()

        description = "Error while searching licenses"
        raise DependencyTrackApiError(description, response)
