

class SignerResources:
   def __init__(self, client, account_id: str):
      self.client = client
      self.account_id = account_id
      self.base_url = f"/accounts/{account_id}/signers"

   def list(self, search: str = None):
      return self.client.get(self.base_url, params={"search": search} if search else None)
   
   def get(self, signer_id: str):
      return self.client.get(f"{self.base_url}/{signer_id}")

   def create(self, full_name: str, email: str, phone: str):
      data = {"full_name": full_name, "email": email, "phone": phone}
      return self.client.post(self.base_url, data=data)
   
   def get_self(self):
      return self.client.get(f"{self.base_url}/self")
   