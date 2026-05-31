from .http import Http
from .resources.assignment import AssignmentResources
from .resources.document import DocumentResources
from .resources.signer import SignerResources


class Client(Http):
    def __init__(
        self,
        account_id: str = "me",
        api_key: str | None = None,
        api_url: str | None = None,
    ):
        super().__init__(api_key, api_url)
        self.account_id = account_id
        self.assignments = AssignmentResources(self)
        self.documents = DocumentResources(self, account_id=self.account_id)
        self.signers = SignerResources(self, account_id=self.account_id)

    def __str__(self):
        return f"Client(account_id={self.account_id}, api_url={self.api_url})"
