import requests

from .config import get_config
from .exceptions import ApiError


class Http:
    def __init__(self, api_key: str | None = None, api_url: str | None = None):
        if api_key is None or api_url is None:
            config = get_config()
            api_key = api_key or config.api_key
            api_url = api_url or config.api_url

        self.api_key = api_key
        self.api_url = api_url.rstrip("/")

    def headers(self):
        return {
            "X-Api-Key": self.api_key,
            "Accept": "application/json",
        }

    def get(self, url: str, params: dict = None):
        return self.request("GET", url, params=params)

    def post(self, url: str, data: dict = None):
        return self.request("POST", url, data=data)

    def put(self, url: str, data: dict = None):
        return self.request("PUT", url, data=data)

    def delete(self, url: str):
        return self.request("DELETE", url)

    def download(self, url: str, params: dict = None):
        response = self._send("GET", url, params=params)
        return response.content

    def upload_file(self, url: str, file_path: str, field_name: str = "file"):
        with open(file_path, "rb") as file:
            files = {field_name: file}
            response = self._send("POST", url, files=files)

        return self._parse_response(response)

    def request(self, method: str, url: str, data: dict = None, params: dict = None):
        response = self._send(method, url, data=data, params=params)
        return self._parse_response(response)

    def _send(
        self,
        method: str,
        url: str,
        data: dict = None,
        params: dict = None,
        files: dict = None,
    ):
        try:
            response = requests.request(
                method,
                self.api_url + url,
                headers=self.headers(),
                json=data,
                params=params,
                files=files,
            )
            response.raise_for_status()
            return response
        except requests.HTTPError as e:
            raise ApiError(
                f"API request failed: {e.response.status_code} {e.response.text}"
            ) from e

    def _parse_response(self, response):
        payload = response.json()

        if isinstance(payload, dict) and "data" in payload:
            return payload["data"]

        return payload
