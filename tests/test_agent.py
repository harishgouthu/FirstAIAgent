import unittest

from first_ai_agent.agent import FirstAIAgent


class FirstAIAgentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = FirstAIAgent()

    def test_greeting(self):
        response = self.agent.reply("hello there")
        self.assertEqual(response.source, "local")
        self.assertIn("first AI agent".lower(), response.text.lower())

    def test_calculation(self):
        response = self.agent.reply("calculate 2 * (3 + 4)")
        self.assertEqual(response.source, "calculator")
        self.assertIn("14", response.text)

    def test_invalid_calculation(self):
        response = self.agent.reply("calculate __import__('os').system('ls')")
        self.assertEqual(response.source, "calculator")
        self.assertIn("Could not calculate", response.text)


if __name__ == "__main__":
    unittest.main()
