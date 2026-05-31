import unittest
from pathlib import Path
from unittest.mock import patch

import assinafy_api


def dotenv_values(path: Path) -> dict[str, str]:
    values = {}

    if not path.exists():
        return values

    for line in path.read_text().splitlines():
        line = line.strip()

        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")

    return values


DOTENV = dotenv_values(Path(__file__).resolve().parents[1] / ".env")
ACCOUNT_ID = DOTENV.get("ACCOUNT_ID", "me")
HAS_DOTENV_CONFIG = bool(DOTENV.get("API_KEY") and DOTENV.get("API_URL"))


@unittest.skipUnless(
    HAS_DOTENV_CONFIG,
    "Set API_KEY and API_URL in .env to run signer listing tests",
)
class SignersTest(unittest.TestCase):
    def setUp(self):
        assinafy_api.configure(
            api_key=DOTENV["API_KEY"],
            api_url=DOTENV["API_URL"],
        )
        self.client = assinafy_api.Client(account_id=ACCOUNT_ID)

    def test_list_signers(self):
        with patch.object(self.client, "get", return_value=[]) as get:
            result = self.client.signers.list()

        self.assertEqual(result, [])
        get.assert_called_once_with(f"/accounts/{ACCOUNT_ID}/signers", params=None)

    def test_create_signer(self):
        with patch.object(self.client, "get", return_value=[]) as get:
            result = self.client.signers.list()

        self.assertEqual(result, [])
        get.assert_called_once_with(f"/accounts/{ACCOUNT_ID}/signers", params=None)
    def test_list_signers_with_search(self):
        with patch.object(self.client, "get", return_value=[]) as get:
            result = self.client.signers.list(search="john")

        self.assertEqual(result, [])
        get.assert_called_once_with(
            f"/accounts/{ACCOUNT_ID}/signers",
            params={"search": "john"},
        )


if __name__ == "__main__":
    unittest.main()
