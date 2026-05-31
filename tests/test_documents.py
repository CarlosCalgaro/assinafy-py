from unittest.mock import patch

import assinafy_api


def client():
    return assinafy_api.Client(
        account_id="account-id",
        api_key="api-key",
        api_url="https://api.assinafy.com.br/v1",
    )


def test_list_documents():
    api = client()

    with patch.object(api, "get", return_value=[]) as get:
        result = api.documents.list()

    assert result == []
    get.assert_called_once_with("/accounts/account-id/documents", params=None)


def test_list_documents_with_filters():
    api = client()

    with patch.object(api, "get", return_value=[]) as get:
        result = api.documents.list(
            status="ready",
            method="virtual",
            search="contract",
            tags=["tag-1", "tag-2"],
            sort="-updated_at",
            page=2,
            per_page=25,
        )

    assert result == []
    get.assert_called_once_with(
        "/accounts/account-id/documents",
        params={
            "status": "ready",
            "method": "virtual",
            "search": "contract",
            "tags": "tag-1,tag-2",
            "sort": "-updated_at",
            "page": 2,
            "per-page": 25,
        },
    )


def test_upload_document():
    api = client()

    with patch.object(api, "upload_file", return_value={"id": "document-id"}) as upload:
        result = api.documents.upload("/tmp/document.pdf")

    assert result == {"id": "document-id"}
    upload.assert_called_once_with("/accounts/account-id/documents", "/tmp/document.pdf")


def test_create_document_from_template():
    api = client()
    data = {"name": "contract.pdf", "signers": []}

    with patch.object(api, "post", return_value={"id": "document-id"}) as post:
        result = api.documents.create_from_template("template-id", data)

    assert result == {"id": "document-id"}
    post.assert_called_once_with(
        "/accounts/account-id/templates/template-id/documents",
        data=data,
    )


def test_estimate_template_cost():
    api = client()
    data = {"signers": [{"role_id": "role-id"}]}

    with patch.object(api, "post", return_value={"total_credits": 0}) as post:
        result = api.documents.estimate_template_cost("template-id", data)

    assert result == {"total_credits": 0}
    post.assert_called_once_with(
        "/accounts/account-id/templates/template-id/documents/estimate-cost",
        data=data,
    )


def test_get_document():
    api = client()

    with patch.object(api, "get", return_value={"id": "document-id"}) as get:
        result = api.documents.get("document-id")

    assert result == {"id": "document-id"}
    get.assert_called_once_with("/documents/document-id")


def test_delete_document():
    api = client()

    with patch.object(api, "delete", return_value={"deleted": True}) as delete:
        result = api.documents.delete("document-id")

    assert result == {"deleted": True}
    delete.assert_called_once_with("/documents/document-id")


def test_download_document():
    api = client()

    with patch.object(api, "download", return_value=b"pdf") as download:
        result = api.documents.download("document-id")

    assert result == b"pdf"
    download.assert_called_once_with("/documents/document-id/download/original")


def test_document_tag_methods():
    api = client()

    with patch.object(api, "get", return_value=[]) as get:
        assert api.documents.tags("document-id") == []
        get.assert_called_once_with("/accounts/account-id/documents/document-id/tags")

    with patch.object(api, "put", return_value=[]) as put:
        assert api.documents.replace_tags("document-id", ["Contracts"]) == []
        put.assert_called_once_with(
            "/accounts/account-id/documents/document-id/tags",
            data={"tags": ["Contracts"]},
        )

    with patch.object(api, "post", return_value=[]) as post:
        assert api.documents.append_tags("document-id", ["Urgent"]) == []
        post.assert_called_once_with(
            "/accounts/account-id/documents/document-id/tags",
            data={"tags": ["Urgent"]},
        )

    with patch.object(api, "delete", return_value={"detached": True}) as delete:
        assert api.documents.detach_tag("document-id", "tag-id") == {"detached": True}
        delete.assert_called_once_with(
            "/accounts/account-id/documents/document-id/tags/tag-id"
        )
