import unittest

import app


class TodoTest(unittest.TestCase):
    def setUp(self):
        app.todos.clear()

    def test_add_strips_title(self):
        app.add("  milk ")
        self.assertEqual(app.todos[0]["title"], "milk")

    def test_mark_done_bad_index(self):
        self.assertIsNone(app.mark_done(5))

    def test_summary(self):
        app.add("a")
        app.add("b")
        app.mark_done(0)
        self.assertEqual(app.summary(), "1/2 done")


if __name__ == "__main__":
    unittest.main()
