import unittest
from tracker import Rack, summary
class TestTracker(unittest.TestCase):
    def test_summary(self):
        racks=[Rack("1","London","complete","A",minutes_saved=7),Rack("2","Paris","blocked","B","Label",0)]
        result=summary(racks)
        self.assertEqual(result["completion_percent"],50.0)
        self.assertEqual(result["blocked"],["2"])
        self.assertEqual(result["minutes_saved"],7)
if __name__=="__main__": unittest.main()
