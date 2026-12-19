import unittest
from pathlib import Path

import app
from streamlit.testing.v1 import AppTest


class DatasetTests(unittest.TestCase):
    def test_loads_all_workbook_records_and_categories(self):
        records = app.load_qa_records()

        self.assertEqual(len(records), 50)
        self.assertEqual(len({record["category"] for record in records}), 8)
        self.assertTrue(all(record["id"] and record["question"] and record["answer"] for record in records))

    def test_prompt_contains_dataset_answers_and_fictional_policy_guardrail(self):
        records = app.load_qa_records()

        prompt = app.build_system_prompt(records)

        self.assertIn("[Q001 | Booking]", prompt)
        self.assertIn("fictional airline", prompt)
        self.assertIn("Answer using only the supplied dataset", prompt)

    def test_build_messages_limits_history_and_keeps_latest_question_context(self):
        records = app.load_qa_records()
        history = [
            {"role": "user", "content": f"Question {index}"}
            for index in range(12)
        ]

        messages = app.build_messages(records, history)

        self.assertEqual(messages[0]["role"], "system")
        self.assertEqual(len(messages), 11)
        self.assertEqual(messages[1]["content"], "Question 2")
        self.assertEqual(messages[-1]["content"], "Question 11")

    def test_streamlit_page_renders_dataset_topics_and_chat_input(self):
        test_app = AppTest.from_file(str(Path(app.__file__))).run()

        self.assertFalse(test_app.exception)
        self.assertEqual(test_app.title[0].value, "✈️ SkyNova Support")
        self.assertEqual(len(test_app.chat_input), 1)


if __name__ == "__main__":
    unittest.main()
