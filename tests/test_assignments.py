from unittest.mock import patch

import assinafy_api


def client():
    return assinafy_api.Client(
        account_id="account-id",
        api_key="api-key",
        api_url="https://api.assinafy.com.br/v1",
    )


def test_create_assignment_with_raw_payload():
    api = client()
    data = {"method": "virtual", "signers": [{"id": "signer-id"}]}

    with patch.object(api, "post", return_value={"id": "assignment-id"}) as post:
        result = api.assignments.create("document-id", data)

    assert result == {"id": "assignment-id"}
    post.assert_called_once_with(
        "/documents/document-id/assignments",
        data=data,
    )


def test_create_virtual_assignment():
    api = client()
    signers = [{"id": "signer-id", "verification_method": "Email"}]

    with patch.object(api, "post", return_value={"id": "assignment-id"}) as post:
        result = api.assignments.create_virtual(
            "document-id",
            signers=signers,
            message="Please sign",
            expires_at="2030-08-03T21:00:00Z",
        )

    assert result == {"id": "assignment-id"}
    post.assert_called_once_with(
        "/documents/document-id/assignments",
        data={
            "method": "virtual",
            "signers": signers,
            "message": "Please sign",
            "expires_at": "2030-08-03T21:00:00Z",
        },
    )


def test_signature_field_uses_xy_as_left_top():
    api = client()

    field = api.assignments.signature_field(
        page_id="page-id",
        signer_id="signer-id",
        field_id="signature-field-id",
        x=69,
        y=282,
        width=501,
        height=27.34,
        background_color="rgb(185, 218, 255)",
    )

    assert field == {
        "page_id": "page-id",
        "signer_id": "signer-id",
        "field_id": "signature-field-id",
        "display_settings": {
            "left": 69,
            "top": 282,
            "width": 501,
            "height": 27.34,
            "fontSize": 18,
            "fontFamily": "Arial",
            "backgroundColor": "rgb(185, 218, 255)",
        },
    }


def test_create_positioned_signatures_assignment():
    api = client()
    signers = [
        {
            "id": "signer-1",
            "verification_method": "Email",
            "notification_methods": ["Email"],
            "step": 1,
        },
        {
            "id": "signer-2",
            "verification_method": "Whatsapp",
            "notification_methods": ["Whatsapp"],
            "step": 2,
        },
    ]
    fields = [
        api.assignments.signature_field(
            page_id="page-id",
            signer_id="signer-1",
            field_id="signature-field-id",
            x=69,
            y=282,
        ),
        api.assignments.signature_field(
            page_id="page-id",
            signer_id="signer-2",
            field_id="signature-field-id",
            x=639,
            y=285,
        ),
    ]

    with patch.object(api, "post", return_value={"id": "assignment-id"}) as post:
        result = api.assignments.create_positioned_signatures(
            document_id="document-id",
            signers=signers,
            fields=fields,
            expires_at="2030-08-03T21:00:00Z",
        )

    assert result == {"id": "assignment-id"}
    post.assert_called_once_with(
        "/documents/document-id/assignments",
        data={
            "method": "collect",
            "signers": signers,
            "entries": [
                {
                    "page_id": "page-id",
                    "fields": [
                        {
                            "signer_id": "signer-1",
                            "field_id": "signature-field-id",
                            "display_settings": {
                                "left": 69,
                                "top": 282,
                                "fontSize": 18,
                                "fontFamily": "Arial",
                            },
                        },
                        {
                            "signer_id": "signer-2",
                            "field_id": "signature-field-id",
                            "display_settings": {
                                "left": 639,
                                "top": 285,
                                "fontSize": 18,
                                "fontFamily": "Arial",
                            },
                        },
                    ],
                }
            ],
            "expires_at": "2030-08-03T21:00:00Z",
        },
    )


def test_estimate_assignment_cost():
    api = client()
    data = {"method": "virtual", "signers": [{}]}

    with patch.object(api, "post", return_value={"total_credits": 0}) as post:
        result = api.assignments.estimate_cost("document-id", data)

    assert result == {"total_credits": 0}
    post.assert_called_once_with(
        "/documents/document-id/assignments/estimate-cost",
        data=data,
    )


def test_resend_assignment_notification():
    api = client()

    with patch.object(api, "put", return_value={"is_sent": True}) as put:
        result = api.assignments.resend("document-id", "assignment-id", "signer-id")

    assert result == {"is_sent": True}
    put.assert_called_once_with(
        "/documents/document-id/assignments/assignment-id/signers/signer-id/resend"
    )


def test_estimate_resend_cost():
    api = client()

    with patch.object(api, "post", return_value={"total": 0}) as post:
        result = api.assignments.estimate_resend_cost(
            "document-id",
            "assignment-id",
            "signer-id",
        )

    assert result == {"total": 0}
    post.assert_called_once_with(
        "/documents/document-id/assignments/assignment-id/signers/signer-id/estimate-resend-cost"
    )


def test_reset_assignment_expiration():
    api = client()

    with patch.object(api, "put", return_value={"expires_at": None}) as put:
        result = api.assignments.reset_expiration(
            "document-id",
            "assignment-id",
            expires_at=None,
        )

    assert result == {"expires_at": None}
    put.assert_called_once_with(
        "/documents/document-id/assignments/assignment-id/reset-expiration",
        data={"expires_at": None},
    )
