# Assinafy API Python Client

Small Python client for the Assinafy API.

## Install

```bash
poetry install --with dev
```

## Configuration

Create a `.env` file:

```env
API_KEY=your-api-key
API_URL=https://sandbox.assinafy.com.br/v1
ACCOUNT_ID=your-workspace-account-id
```

Configure the package once with your API credentials:


```python
import assinafy_api

assinafy_api.configure(
    api_key="your-api-key",
    api_url="https://sandbox.assinafy.com.br/v1",
)

client = assinafy_api.Client(account_id="your-workspace-account-id")
```

You can also pass credentials directly to a client:

```python
from assinafy_api import Client

client = Client(
    api_key="your-api-key",
    api_url="https://sandbox.assinafy.com.br/v1",
    account_id="your-workspace-account-id",
)
```

## Documents

```python
document = client.documents.upload("invoice.pdf")
document = client.documents.get(document["id"])
```

## Signers

```python
signer = client.signers.create(
    full_name="Carlos Calgaro",
    email="carloscalgarof@gmail.com",
    phone="",
)
```

## Positioned Signatures

Assinafy supports positioned signing through `collect` assignments. The document must be in `metadata_ready` status because positioned fields need page metadata.

```python
page_id = document["pages"][0]["id"]

field = client.assignments.signature_field(
    page_id=page_id,
    signer_id=signer["id"],
    field_id="signature-field-id",
    x=69,
    y=282,
    width=501,
    height=27.34,
)

assignment = client.assignments.create_positioned_signatures(
    document_id=document["id"],
    signers=[
        {
            "id": signer["id"],
            "verification_method": "Email",
            "notification_methods": ["Email"],
        }
    ],
    fields=[field],
)
```

## Example Script

The local `run.py` script uploads `invoice.pdf`, waits for metadata, and creates a positioned signature assignment for `carloscalgarof@gmail.com`.

Optional position values:

```env
SIGNATURE_X=69
SIGNATURE_Y=282
SIGNATURE_WIDTH=501
SIGNATURE_HEIGHT=27.34
```

Run it:

```bash
poetry run python run.py
```

## Tests

```bash
poetry run pytest
```
