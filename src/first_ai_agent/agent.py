"""Core agent implementation for the First AI Agent project."""

from __future__ import annotations

import ast
import datetime as dt
import os
import re
from dataclasses import dataclass
from typing import Optional


@dataclass
class AgentResponse:
    """Structured response returned by the agent."""

    text: str
    source: str


class SafeCalculator(ast.NodeVisitor):
    """Safely evaluate arithmetic expressions using a restricted AST."""

    allowed_nodes = {
        ast.Expression,
        ast.BinOp,
        ast.UnaryOp,
        ast.Add,
        ast.Sub,
        ast.Mult,
        ast.Div,
        ast.Mod,
        ast.Pow,
        ast.FloorDiv,
        ast.USub,
        ast.UAdd,
        ast.Constant,
    }

    def visit(self, node):  # noqa: D401
        if type(node) not in self.allowed_nodes:  # pylint: disable=unidiomatic-typecheck
            raise ValueError(f"Unsupported expression element: {type(node).__name__}")
        return super().visit(node)

    def evaluate(self, expression: str) -> float:
        parsed = ast.parse(expression, mode="eval")
        self.visit(parsed)
        return self._eval(parsed.body)

    def _eval(self, node: ast.AST) -> float:
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError("Only numeric constants are allowed")

        if isinstance(node, ast.BinOp):
            left = self._eval(node.left)
            right = self._eval(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                return left / right
            if isinstance(node.op, ast.Mod):
                return left % right
            if isinstance(node.op, ast.Pow):
                return left**right
            if isinstance(node.op, ast.FloorDiv):
                return left // right

        if isinstance(node, ast.UnaryOp):
            value = self._eval(node.operand)
            if isinstance(node.op, ast.UAdd):
                return +value
            if isinstance(node.op, ast.USub):
                return -value

        raise ValueError("Unsupported arithmetic expression")


class FirstAIAgent:
    """Simple first AI agent with local tools and optional LLM fallback."""

    greeting_pattern = re.compile(r"\b(hi|hello|hey)\b", re.IGNORECASE)
    help_pattern = re.compile(r"\b(help|what can you do)\b", re.IGNORECASE)
    time_pattern = re.compile(r"\b(time|clock)\b", re.IGNORECASE)
    calc_pattern = re.compile(r"^(?:calculate|calc)\s+(.+)$", re.IGNORECASE)

    def __init__(self, model: str = "gpt-4o-mini") -> None:
        self.model = model
        self._calculator = SafeCalculator()

    def reply(self, user_input: str) -> AgentResponse:
        text = user_input.strip()
        if not text:
            return AgentResponse("Please enter a message.", "local")

        if self.greeting_pattern.search(text):
            return AgentResponse(
                "Hello! I am your first AI agent. Ask for help to see what I can do.",
                "local",
            )

        if self.help_pattern.search(text):
            return AgentResponse(
                "I can greet you, show local time, and calculate expressions. "
                "Try: 'calculate 2 * (3 + 4)' or 'what time is it?'.",
                "local",
            )

        calc_match = self.calc_pattern.match(text)
        if calc_match:
            expression = calc_match.group(1)
            try:
                result = self._calculator.evaluate(expression)
                return AgentResponse(f"Result: {result}", "calculator")
            except Exception as exc:  # noqa: BLE001
                return AgentResponse(f"Could not calculate that expression: {exc}", "calculator")

        if self.time_pattern.search(text):
            now = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            return AgentResponse(f"Current local time: {now}", "clock")

        llm_response = self._reply_with_openai(text)
        if llm_response:
            return AgentResponse(llm_response, "openai")

        return AgentResponse(
            "I do not have an API key configured for open-ended questions yet. "
            "Set OPENAI_API_KEY or ask for 'help' to use local tools.",
            "local",
        )

    def _reply_with_openai(self, prompt: str) -> Optional[str]:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return None

        try:
            from openai import OpenAI

            client = OpenAI(api_key=api_key)
            response = client.responses.create(
                model=self.model,
                input=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant in a starter AI agent project.",
                    },
                    {"role": "user", "content": prompt},
                ],
            )
            return response.output_text.strip()
        except Exception:
            return None
