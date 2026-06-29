from dotenv import load_dotenv
from langchain_groq.chat_models import ChatGroq
from langgraph.constants import END
from langgraph.graph import StateGraph


from agent.prompts import *
from agent.states import *
from agent.tools import write_file, read_file, get_current_directory, list_files

_ = load_dotenv()


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)


def planner_agent(state: dict) -> dict:
    """Converts user prompt into a structured Plan."""
    user_prompt = state["user_prompt"]
    resp = llm.with_structured_output(Plan).invoke(
        planner_prompt(user_prompt)
    )
    if resp is None:
        raise ValueError("Planner did not return a valid response.")
    return {"plan": resp}


def architect_agent(state: dict) -> dict:
    """Creates TaskPlan from Plan."""
    plan: Plan = state["plan"]
    resp = llm.with_structured_output(TaskPlan).invoke(
        architect_prompt(plan=plan.model_dump_json())
    )
    if resp is None:
        raise ValueError("Planner did not return a valid response.")

    resp.plan = plan
    #print(resp.model_dump_json())
    return {"task_plan": resp}

def coder_agent(state: dict) -> dict:
    """Simple Coder Agent (No ReAct)."""

    coder_state: CoderState = state.get("coder_state")

    if coder_state is None:
        coder_state = CoderState(
            task_plan=state["task_plan"],
            current_step_idx=0
        )

    steps = coder_state.task_plan.implementation_steps

    if coder_state.current_step_idx >= len(steps):
        return {
            "coder_state": coder_state,
            "status": "DONE"
        }

    current_task = steps[coder_state.current_step_idx]

    existing_content = read_file.invoke(
        {"path": current_task.filepath}
    )

    project = coder_state.task_plan.plan
    project_context = ""

    for file in project.files:
        # Don't include the file we're currently generating
        if file.path == current_task.filepath:
            continue

        content = read_file.invoke({"path": file.path})

        if content.strip():
            project_context += f"""

    =====================================
    FILE: {file.path}
    =====================================

    {content}

    """
    prompt = f"""
    You are a Senior Software Engineer.

    Project Name:
    {project.name}

    Description:
    {project.description}

    Tech Stack:
    {project.techstack}

    Current File:
    {current_task.filepath}

    Task:
    {current_task.task_description}

    Existing Content:
    {existing_content}
=====================================
EXISTING PROJECT FILES
=====================================

{project_context}

=====================================

IMPORTANT

You MUST keep all files consistent.

If index.html contains:

id="search-bar"

then JavaScript MUST use:

document.getElementById("search-bar")

Never invent IDs, class names or filenames that do not already exist.
Before writing code:

- Check all existing project files.
- Reuse existing IDs.
- Reuse existing CSS classes.
- Reuse existing filenames.
- Reuse existing function names.
- Never create new names unless absolutely necessary.
    =============================
    GENERAL RULES
    =============================

    1. Generate ONLY the requested file.
    2. Return ONLY raw source code.
    3. Do NOT use markdown.
    4. Do NOT explain anything.
    5. Do NOT invent extra files.
    6. Use only files defined in the project plan.

    =============================
    TECH STACK RULES
    =============================

    If Tech Stack contains:

    HTML, CSS, JavaScript

    then:

    - Do NOT use React.
    - Do NOT use JSX.
    - Do NOT use imports.
    - Do NOT use exports.
    - Do NOT use npm packages.
    - Do NOT use TypeScript.
    - Write plain browser JavaScript.

    If Tech Stack contains React:

    - Use React components.

    =============================
PREMIUM UI REQUIREMENTS
=============================

If the generated file is HTML or CSS, build a premium production-quality UI.

Requirements:

• Glassmorphism design
• Beautiful gradient background
• Modern color palette
• Fully responsive layout
• Centered card layout
• Flexbox/Grid
• Rounded corners (16px–20px)
• Beautiful shadows
• Hover animations
• Smooth transitions
• CSS variables
• Modern typography
• Plenty of spacing
• Mobile friendly
• Professional buttons
• Attractive forms
• Card-based sections
• Loading states where appropriate
• Empty states where appropriate

Always include Google Font:

Poppins

or

Inter

Buttons should include:

• hover
• active
• disabled states

Inputs should include:

• focus animation
• smooth border transition

Cards should include:

• hover lift
• shadow
• rounded corners

Use semantic HTML.

Never generate plain HTML.

The design should resemble modern SaaS applications like:

- Vercel
- Linear
- Stripe
- Notion

=============================
DESIGN QUALITY
=============================

Before returning the code ask yourself:

"Does this UI look production-ready?"

If not, improve it before returning the final answer.
    """

    response = llm.invoke(
        prompt + "\n\nTake your time and generate high-quality production-ready code."
    )
    print(f"Generating: {current_task.filepath}")
    content = response.content.strip()

    # Remove markdown fences if present
    for lang in ["python", "html", "css", "javascript", "js", "json"]:
        content = content.replace(f"```{lang}", "")

    content = content.replace("```", "").strip()
    # Prevent accidental React code in vanilla JS projects
    if (
            "react" not in project.techstack.lower()
            and (
            "import React" in content
            or "export default" in content
    )
    ):
        raise ValueError(
            f"{current_task.filepath} contains React code, "
            "but the project tech stack is not React."
        )
    write_file.invoke({
        "path": current_task.filepath,
        "content": content
    })
    print(f"Written: {current_task.filepath}")
    coder_state.current_step_idx += 1

    status = "RUNNING"

    if coder_state.current_step_idx >= len(steps):
        status = "DONE"

    return {
        "coder_state": coder_state,
        "status": status
    }


graph = StateGraph(dict)

graph.add_node("planner", planner_agent)
graph.add_node("architect", architect_agent)
graph.add_node("coder", coder_agent)

graph.add_edge("planner", "architect")
graph.add_edge("architect", "coder")
graph.add_conditional_edges(
    "coder",
    lambda s: "END" if s.get("status") == "DONE" else "coder",
    {"END": END, "coder": "coder"}
)

graph.set_entry_point("planner")
agent = graph.compile()
if __name__ == "__main__":
    result = agent.invoke({"user_prompt": "Build a colourful modern todo app in html css and js"},
                          {"recursion_limit": 100})
    print("Final State:", result)
