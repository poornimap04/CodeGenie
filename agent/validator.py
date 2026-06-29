from agent.tools import read_file, list_files

def validate_project():
    files = list_files.invoke({"directory": "."}).split("\n")

    errors = []

    if "index.html" in files:
        html = read_file.invoke({"path": "index.html"})

        # CSS
        if 'href="style.css"' in html and "style.css" not in files:
            errors.append("Missing style.css")

        # JS
        if 'src="script.js"' in html and "script.js" not in files:
            errors.append("Missing script.js")

    if errors:
        print("\nVALIDATION FAILED\n")

        for e in errors:
            print("❌", e)

        return False

    print("\n✅ Validation Passed")

    return True