import io
import unittest
from contextlib import redirect_stdout
from unittest import mock

import morse_translator
from morse_translator import MORSE_CODE_DICT, decode_from_morse, encode_to_morse


class TestEncode(unittest.TestCase):

    def test_single_word(self):
        self.assertEqual(encode_to_morse("SOS"), "... --- ...")

    def test_lower_case_is_encoded_like_upper_case(self):
        self.assertEqual(encode_to_morse("sos"), encode_to_morse("SOS"))

    def test_words_are_separated_by_three_spaces(self):
        self.assertEqual(
            encode_to_morse("HELLO WORLD"),
            ".... . .-.. .-.. ---   .-- --- .-. .-.. -.."
        )

    def test_digits_and_punctuation(self):
        self.assertEqual(encode_to_morse("A1!"), ".- .---- -.-.--")

    def test_unknown_character_becomes_question_mark(self):
        self.assertEqual(encode_to_morse("A#B"), ".- ? -...")

    def test_empty_text(self):
        self.assertEqual(encode_to_morse(""), "")


class TestDecode(unittest.TestCase):

    def test_single_word(self):
        self.assertEqual(decode_from_morse("... --- ..."), "SOS")

    def test_words_are_separated_by_three_spaces(self):
        self.assertEqual(
            decode_from_morse(".... . .-.. .-.. ---   .-- --- .-. .-.. -.."),
            "HELLO WORLD"
        )

    def test_words_can_be_separated_by_a_slash(self):
        self.assertEqual(decode_from_morse(".... .. / - .... . .-. ."), "HI THERE")
        self.assertEqual(decode_from_morse(".... ../- .... . .-. ."), "HI THERE")

    def test_two_spaces_do_not_start_a_new_word(self):
        self.assertEqual(decode_from_morse(".-  -..."), "AB")

    def test_unknown_code_becomes_question_mark(self):
        self.assertEqual(decode_from_morse(".- ........ -..."), "A?B")

    def test_empty_code(self):
        self.assertEqual(decode_from_morse(""), "")


class TestDictionary(unittest.TestCase):

    def test_every_code_is_unique(self):
        codes = list(MORSE_CODE_DICT.values())
        self.assertEqual(len(codes), len(set(codes)))

    def test_every_character_survives_a_round_trip(self):
        for character in MORSE_CODE_DICT:
            with self.subTest(character=character):
                self.assertEqual(decode_from_morse(encode_to_morse(character)), character)

    def test_sentence_survives_a_round_trip(self):
        text = "MEET ME AT 10:30, OK?"
        self.assertEqual(decode_from_morse(encode_to_morse(text)), text)


class TestProgram(unittest.TestCase):

    def run_program(self, *answers):
        """Run the program with `answers` typed at the keyboard and return what it printed."""
        output = io.StringIO()
        with mock.patch("builtins.input", side_effect=answers), redirect_stdout(output):
            morse_translator.main()
        return output.getvalue()

    def test_encode(self):
        self.assertIn("Encoded Morse:\n... --- ...", self.run_program("e", "sos"))

    def test_decode(self):
        self.assertIn("Decoded Text:\nSOS", self.run_program(" D ", "... --- ..."))

    def test_invalid_choice(self):
        self.assertIn("Invalid choice", self.run_program("x"))


if __name__ == "__main__":
    unittest.main()
