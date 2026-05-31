from __future__ import annotations


def _clean_payload(payload: dict) -> dict:
    return {key: value for key, value in payload.items() if value is not None}


def _group_fields_by_page(fields: list[dict]) -> list[dict]:
    entries_by_page = {}

    for field in fields:
        page_id = field["page_id"]
        assignment_field = {
            "signer_id": field["signer_id"],
            "field_id": field["field_id"],
            "display_settings": field["display_settings"],
        }
        entries_by_page.setdefault(page_id, []).append(assignment_field)

    return [
        {"page_id": page_id, "fields": page_fields}
        for page_id, page_fields in entries_by_page.items()
    ]


class AssignmentResources:
    def __init__(self, client):
        self.client = client

    def create(self, document_id: str, data: dict):
        return self.client.post(f"/documents/{document_id}/assignments", data=data)

    def estimate_cost(self, document_id: str, data: dict):
        return self.client.post(
            f"/documents/{document_id}/assignments/estimate-cost",
            data=data,
        )

    def create_virtual(
        self,
        document_id: str,
        signers: list[dict],
        message: str | None = None,
        expires_at: str | None = None,
        copy_receivers: list[str] | None = None,
    ):
        data = _clean_payload(
            {
                "method": "virtual",
                "signers": signers,
                "message": message,
                "expires_at": expires_at,
                "copy_receivers": copy_receivers,
            }
        )
        return self.create(document_id, data)

    def create_collect(
        self,
        document_id: str,
        signers: list[dict],
        entries: list[dict],
        message: str | None = None,
        expires_at: str | None = None,
        copy_receivers: list[str] | None = None,
    ):
        data = _clean_payload(
            {
                "method": "collect",
                "signers": signers,
                "entries": entries,
                "message": message,
                "expires_at": expires_at,
                "copy_receivers": copy_receivers,
            }
        )
        return self.create(document_id, data)

    def create_positioned_signatures(
        self,
        document_id: str,
        signers: list[dict],
        fields: list[dict],
        message: str | None = None,
        expires_at: str | None = None,
        copy_receivers: list[str] | None = None,
    ):
        return self.create_collect(
            document_id=document_id,
            signers=signers,
            entries=_group_fields_by_page(fields),
            message=message,
            expires_at=expires_at,
            copy_receivers=copy_receivers,
        )

    def signature_field(
        self,
        page_id: str,
        signer_id: str,
        field_id: str,
        x: int | float,
        y: int | float,
        width: int | float | None = None,
        height: int | float | None = None,
        font_size: int | float = 18,
        font_family: str = "Arial",
        background_color: str | None = None,
    ) -> dict:
        display_settings = _clean_payload(
            {
                "left": x,
                "top": y,
                "width": width,
                "height": height,
                "fontSize": font_size,
                "fontFamily": font_family,
                "backgroundColor": background_color,
            }
        )

        return {
            "page_id": page_id,
            "signer_id": signer_id,
            "field_id": field_id,
            "display_settings": display_settings,
        }

    def resend(self, document_id: str, assignment_id: str, signer_id: str):
        return self.client.put(
            f"/documents/{document_id}/assignments/{assignment_id}/signers/{signer_id}/resend"
        )

    def estimate_resend_cost(
        self,
        document_id: str,
        assignment_id: str,
        signer_id: str,
    ):
        return self.client.post(
            f"/documents/{document_id}/assignments/{assignment_id}/signers/{signer_id}/estimate-resend-cost"
        )

    def reset_expiration(
        self,
        document_id: str,
        assignment_id: str,
        expires_at: str | None,
    ):
        return self.client.put(
            f"/documents/{document_id}/assignments/{assignment_id}/reset-expiration",
            data={"expires_at": expires_at},
        )
