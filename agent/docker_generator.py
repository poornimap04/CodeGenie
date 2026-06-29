from agent.tools import write_file

def generate_docker_files():

    dockerfile = """
FROM nginx:alpine

COPY . /usr/share/nginx/html

EXPOSE 80
"""

    compose = """
version: "3"

services:
  app:
    build: .
    ports:
      - "8080:80"
"""

    ignore = """
.git
__pycache__
*.pyc
.env
"""

    write_file.invoke({
        "path": "Dockerfile",
        "content": dockerfile.strip()
    })

    write_file.invoke({
        "path": "docker-compose.yml",
        "content": compose.strip()
    })

    write_file.invoke({
        "path": ".dockerignore",
        "content": ignore.strip()
    })

    print("✅ Docker files generated.")