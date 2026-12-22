import sys,unittest,json;sys.path.insert(0,"src")
from handler import lambda_handler
class T(unittest.TestCase):
 def test(self):
  e={"Records":[{"s3":{"bucket":{"name":"b"},"object":{"key":"a.csv"}}}]}
  self.assertIn("queued",lambda_handler(e)["body"])
