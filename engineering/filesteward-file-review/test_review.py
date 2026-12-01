import unittest

from review import Rename, apply_review


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.files = {"scan-a.pdf": 1, "scan-b.pdf": 2}
        self.first = Rename("scan-a.pdf", 1, "receipt.pdf")
        self.second = Rename("scan-b.pdf", 2, "invoice.pdf")

    def test_stale_selection_blocks_the_whole_batch(self):
        self.files["scan-b.pdf"] = 3
        before = self.files.copy()
        self.assertEqual(apply_review(self.files, [self.first, self.second]), ("needs review", []))
        self.assertEqual(self.files, before)

    def test_two_files_cannot_claim_one_destination(self):
        collision = Rename("scan-b.pdf", 2, self.first.target)
        before = self.files.copy()
        self.assertEqual(apply_review(self.files, [self.first, collision]), ("needs review", []))
        self.assertEqual(self.files, before)

    def test_change_during_apply_preserves_completed_work(self):
        def external_edit(files, proposal):
            if proposal == self.second:
                files[proposal.source] += 1

        result = apply_review(self.files, [self.first, self.second], before_write=external_edit)
        self.assertEqual(result, ("partial", ["receipt.pdf"]))
        self.assertEqual(self.files, {"receipt.pdf": 1, "scan-b.pdf": 3})

    def test_unchecked_file_is_outside_the_batch(self):
        skipped = Rename("scan-b.pdf", 99, self.first.target, selected=False)
        self.assertEqual(apply_review(self.files, [self.first, skipped]), ("complete", ["receipt.pdf"]))
        self.assertEqual(self.files, {"receipt.pdf": 1, "scan-b.pdf": 2})
