import io
import unittest
from contextlib import redirect_stdout

from main import generate_report, separate_students, students


def report(student_list):
    """Return what generate_report prints for `student_list`."""
    output = io.StringIO()
    with redirect_stdout(output):
        generate_report(student_list)
    return output.getvalue()


class TestSeparateStudents(unittest.TestCase):

    def test_pass_mark_is_75(self):
        passed, failed = separate_students([
            {"name": "A", "marks": 75},
            {"name": "B", "marks": 74},
        ])
        self.assertEqual([s["name"] for s in passed], ["A"])
        self.assertEqual([s["name"] for s in failed], ["B"])

    def test_every_student_is_in_exactly_one_list(self):
        passed, failed = separate_students(students)
        self.assertEqual(len(passed) + len(failed), len(students))
        for student in passed:
            self.assertNotIn(student, failed)

    def test_empty_list(self):
        self.assertEqual(separate_students([]), ([], []))


class TestGenerateReport(unittest.TestCase):

    def test_sections_list_the_right_students(self):
        text = report([
            {"name": "Asha", "marks": 95},
            {"name": "Ben", "marks": 80},
            {"name": "Chen", "marks": 40},
            {"name": "Dia", "marks": 10},
        ])
        passed, rest = text.split("Failed Students:")
        failed, top = rest.split("Top Performers (90+):")
        self.assertIn("- Asha", passed)
        self.assertIn("- Ben", passed)
        self.assertNotIn("- Chen", passed)
        self.assertIn("- Chen", failed)
        self.assertIn("- Dia", failed)
        self.assertIn("- Asha", top)
        self.assertNotIn("- Ben", top)

    def test_pass_percentage(self):
        text = report([
            {"name": "Asha", "marks": 95},
            {"name": "Ben", "marks": 80},
            {"name": "Chen", "marks": 40},
        ])
        self.assertIn("Pass Percentage: 66.67%", text)

    def test_top_performer_mark_is_90(self):
        text = report([
            {"name": "Asha", "marks": 90},
            {"name": "Ben", "marks": 89},
        ])
        top = text.split("Top Performers (90+):")[1]
        self.assertIn("- Asha", top)
        self.assertNotIn("- Ben", top)

    def test_empty_list_does_not_crash(self):
        self.assertIn("No students to report.", report([]))

    def test_built_in_list(self):
        self.assertIn("Pass Percentage: 41.67%", report(students))


if __name__ == "__main__":
    unittest.main()
