from __future__ import annotations


def _clean_params(params: dict) -> dict | None:
    cleaned = {key: value for key, value in params.items() if value is not None}
    return cleaned or None


class DocumentResources:
    def __init__(self, client, account_id: str):
        self.client = client
        self.account_id = account_id
        self.base_url = f"/accounts/{account_id}/documents"

    def statuses(self):
        return self.client.get("/documents/statuses")

    def list(
        self,
        status: str | None = None,
        method: str | None = None,
        search: str | None = None,
        tags: str | list[str] | None = None,
        sort: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ):
        if isinstance(tags, list):
            tags = ",".join(tags)

        return self.client.get(
            self.base_url,
            params=_clean_params(
                {
                    "status": status,
                    "method": method,
                    "search": search,
                    "tags": tags,
                    "sort": sort,
                    "page": page,
                    "per-page": per_page,
                }
            ),
        )

    def upload(self, file_path: str):
        return self.client.upload_file(self.base_url, file_path)

    def create_from_template(self, template_id: str, data: dict):
        return self.client.post(
            f"/accounts/{self.account_id}/templates/{template_id}/documents",
            data=data,
        )

    def estimate_template_cost(self, template_id: str, data: dict):
        return self.client.post(
            f"/accounts/{self.account_id}/templates/{template_id}/documents/estimate-cost",
            data=data,
        )

    def get(self, document_id: str):
        return self.client.get(f"/documents/{document_id}")

    def delete(self, document_id: str):
        return self.client.delete(f"/documents/{document_id}")

    def download(self, document_id: str, artifact_name: str = "original"):
        return self.client.download(f"/documents/{document_id}/download/{artifact_name}")

    def thumbnail(self, document_id: str):
        return self.client.download(f"/documents/{document_id}/thumbnail")

    def page(self, document_id: str, page_id: str):
        return self.client.download(f"/documents/{document_id}/pages/{page_id}/download")

    def verify(self, signature_hash: str):
        return self.client.get(f"/documents/{signature_hash}/verify")

    def activities(self, document_id: str):
        return self.client.get(f"/documents/{document_id}/activities")

    def public_info(self, document_id: str):
        return self.client.get(f"/public/documents/{document_id}")

    def send_token(self, document_id: str, recipient: str, channel: str):
        return self.client.put(
            f"/public/documents/{document_id}/send-token",
            data={"recipient": recipient, "channel": channel},
        )

    def tags(self, document_id: str):
        return self.client.get(f"{self.base_url}/{document_id}/tags")

    def replace_tags(self, document_id: str, tags: list[str]):
        return self.client.put(f"{self.base_url}/{document_id}/tags", data={"tags": tags})

    def append_tags(self, document_id: str, tags: list[str]):
        return self.client.post(f"{self.base_url}/{document_id}/tags", data={"tags": tags})

    def detach_tag(self, document_id: str, tag_id: str):
        return self.client.delete(f"{self.base_url}/{document_id}/tags/{tag_id}")
