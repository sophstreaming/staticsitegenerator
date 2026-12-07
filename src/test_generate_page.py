import unittest
from generate_page import extract_title


class TestHeader(unittest.TestCase):
    def test_extract_header(self):
        test_mark1 = ""
        test_mark2 = "# So no head?"
        test_mark3 = "sdlgaliusdg\n# Header            \nldscbliscISUDCbsiucbiudsvb\nsicaduaipsdugcasdvpiugasdviu\n####   usyfguasyfcouygsc"

        test_result2 = "So no head?"
        test_result3 = "Header"
        "with self.assertRaises(Exception):"
        
        with self.assertRaises(Exception):
            extract_title(test_mark1)

        self.assertEqual(test_result2, extract_title(test_mark2))
        self.assertEqual(test_result3, extract_title(test_mark3))


if __name__ == "__main__":
    unittest.main()