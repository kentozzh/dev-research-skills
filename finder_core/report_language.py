"""Localize the offline Markdown projection without translating source evidence."""
from functools import cache
from importlib.resources import files
import json
import re

from .validation import ContractError


@cache
def _english_catalog() -> dict[str, str]:
    return json.loads(files("finder_core").joinpath("resources/report-en.json").read_text(encoding="utf-8"))


class ReportText:
    def __init__(self, language: str):
        self.language = language
        self.messages = _english_catalog() if language == "en" else {}

    @classmethod
    def for_request(cls, request: dict, language: str | None = None):
        selected = language or request.get("preferences", {}).get("report_language") or "auto"
        if not isinstance(selected, str):
            raise ContractError("report.language", "Expected a language tag such as en or zh")
        tag = selected.strip().lower().replace("_", "-").split("-")[0]
        if tag == "auto":
            # The host records the conversation language. Older requests have only the original prompt.
            prompt = request.get("raw_request", "")
            han = len(re.findall(r"[\u3400-\u9fff]", prompt))
            words = len(re.findall(r"[a-zA-Z]+", prompt))
            tag = "zh" if han and han >= words else "en"
        if tag not in {"en", "zh"}:
            raise ContractError("report.language", "For other languages, use --format json and have the coding agent render the final report in the requested language")
        return cls(tag)

    def __call__(self, message: str, *values) -> str:
        message = self.messages.get(message, message)
        return message.format(*values) if values else message

    def template(self, template: str) -> str:
        return "\n".join(self(line) for line in template.split("\n"))

    def system_reason(self, reason: str) -> str:
        if self.language == "en":
            # Ranking snapshots retain these original generated reasons, including formatted counts.
            match = re.fullmatch(r"所属 GitHub 仓库有 ([\d,]+) Stars，低于 ([\d,]+) Stars 的推荐门槛。", reason)
            if match:
                return f"The repository has {match[1]} stars. The minimum is {match[2]}."
            match = re.fullmatch(r"所属 GitHub 仓库的 Star 数未核实，推荐至少需要 ([\d,]+) Stars。", reason)
            if match:
                return f"The repository star count is unverified. The minimum is {match[1]}."
        return self(reason)
