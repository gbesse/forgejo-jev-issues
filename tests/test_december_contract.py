import unittest
from app import InvalidEvent, issue_event
class Contract(unittest.TestCase):
    def test_falsy_nontext_body_is_invalid_and_null_is_empty(self):
        event={'action':'opened','repository':{'full_name':'owner/project'},
               'issue':{'number':7,'title':'Bug','body':False}}
        with self.assertRaisesRegex(InvalidEvent,'invalid_issue_text'):
            issue_event(event,'owner/project')
        event['issue']['body']=None
        self.assertEqual(issue_event(event,'owner/project')[-1],'Bug\n')
