import copy
import unittest

import yaml
from markdown_it import MarkdownIt

from build_course import ROOT, build
from build_pages import add_stage_writing_examples


class StageWritingExampleTest(unittest.TestCase):
    def test_one_stage_only_example_per_unit(self):
        for module in (4, 5):
            with self.subTest(module=module):
                folder = ROOT / ("exercises/lab/2" if module == 4 else "exercises/module/5")
                learner = build(course_file=folder / "course.yaml")
                stage = copy.deepcopy(learner)
                source = folder / "stage-writing-examples.yaml"
                add_stage_writing_examples(stage, source)
                examples = yaml.safe_load(source.read_text(encoding="utf-8"))
                units_with_examples = []
                learner_pages = [page["html"] for lesson in learner["lessons"] for page in lesson["pages"]]
                for lesson in stage["lessons"]:
                    for page in lesson["pages"]:
                        if 'class="exercise-answer writing-example"' in page["html"]:
                            units_with_examples.append(lesson["unit"])
                            sample = MarkdownIt("commonmark").render(examples[lesson["id"]]["answer"]).strip()
                            self.assertIn(sample, page["html"])
                            self.assertFalse(any(sample in text for text in learner_pages), lesson["id"])
                self.assertCountEqual(units_with_examples, [unit["id"] for unit in learner["units"]])
                self.assertFalse(any("writing-example" in text or "report_u" in text for text in learner_pages))


if __name__ == "__main__":
    unittest.main()
