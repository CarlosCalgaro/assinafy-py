import unittest

import assinafy_api


class ConfigTest(unittest.TestCase):
    def test_configure_sets_default_client_credentials(self):
        assinafy_api.configure(
            api_key="test-key",
            api_url="https://api.example.com/",
        )

        client = assinafy_api.Client()

        self.assertEqual(client.api_key, "test-key")
        self.assertEqual(client.api_url, "https://api.example.com")
        self.assertEqual(
            client.headers(),
            {
                "X-Api-Key": "test-key",
                "Accept": "application/json",
            },
        )

    def test_client_accepts_direct_credentials(self):
        client = assinafy_api.Client(
            api_key="direct-key",
            api_url="https://direct.example.com/",
        )

        self.assertEqual(client.api_key, "direct-key")
        self.assertEqual(client.api_url, "https://direct.example.com")


if __name__ == "__main__":
    unittest.main()
