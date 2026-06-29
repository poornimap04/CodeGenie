from agent.tools import list_files, read_file, write_file
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


def generate_review_report():
    """
    Reviews every generated file and creates review_report.md
    """

    files = list_files.invoke({"directory": "."}).split("\n")

    report = "# AI Code Review Report\n\n"

    for file in files:

        if not file.strip():
            continue

        code = read_file.invoke({"path": file})

        prompt = f"""
You are a Senior Software Engineer.

Review this file.

Filename:
{file}

Code:
{code}

Evaluate:

1. Code Quality
2. Bugs
3. Performance
4. Security
5. Best Practices
6. UI/UX (if HTML/CSS)

Return exactly:

Quality Score: x/10

Strengths:
- ...

Issues:
- ...

Suggestions:
- ...
"""

        response = llm.invoke(prompt)

        report += f"## {file}\n\n"
        report += response.content
        report += "\n\n"

    write_file.invoke({
        "path": "review_report.md",
        "content": report
    })

    print("✅ Review report generated.")