import unittest
from backend.main import Article, retrieve

class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.articles = [
            Article(id="KB-1", title="VPN connection troubleshooting", category="Network", tags="vpn remote tunnel disconnect", body="Restart the approved VPN client."),
            Article(id="KB-2", title="Printer offline", category="Hardware", tags="printer paper queue", body="Check the printer power.")
        ]
    def test_vpn(self):
        self.assertEqual(retrieve("VPN keeps disconnecting", self.articles)[0].id, "KB-1")
    def test_printer(self):
        self.assertEqual(retrieve("printer not responding", self.articles)[0].id, "KB-2")
    def test_unrelated(self):
        self.assertEqual(retrieve("astronomy galaxy telescope", self.articles), [])
if __name__=="__main__":
    unittest.main()
