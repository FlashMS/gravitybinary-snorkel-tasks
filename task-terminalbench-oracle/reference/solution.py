import json
import sys

def identify_code_format(snippet: str) -> str:
    # JSON check
    try:
        json.loads(snippet)
        return "json"
    except Exception:
        pass

    lower = snippet.lower()

    # Python indicators
    if "def " in snippet or "import " in snippet or "class " in snippet:
        return "python"

    # C# indicators
    if "using " in lower or lower.startswith("namespace "):
        return "csharp"

    # Unknown
    return "unknown"


if __name__ == "__main__":
    snippet = sys.stdin.read()
    print(identify_code_format(snippet))
