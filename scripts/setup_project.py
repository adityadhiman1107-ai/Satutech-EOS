from pathlib import Path

PROJECT_NAME = "SATUTECH EOS"

FOLDERS = [
    "src/eos/ai",
    "src/eos/core",
    "src/eos/config",
    "src/eos/memory",
    "src/eos/plugins",
    "src/eos/safety",
    "src/eos/services",
    "src/eos/ui",
    "src/eos/utils",
    "src/eos/voice",
    "tests",
    "docs",
    "assets",
    "configs",
    "data",
    "logs",
    "models",
    "scripts",
]

FILES = {
    "README.md": f"# {PROJECT_NAME}\n\nOffline First AI Voice Companion\n",
    "requirements.txt": "",
    ".gitignore": """__pycache__/
*.pyc
.venv/
.idea/
logs/
""",
    "LICENSE": "Copyright (c) SATUTECH",
    "main.py": """def main():
    print("=" * 50)
    print("SATUTECH EOS")
    print("Version 0.1")
    print("Boot Successful")
    print("=" * 50)


if __name__ == "__main__":
    main()
""",
}


def create_structure():
    root = Path.cwd()

    print(f"\nCreating project: {PROJECT_NAME}\n")

    for folder in FOLDERS:
        folder_path = root / folder
        folder_path.mkdir(parents=True, exist_ok=True)

        init_file = folder_path / "__init__.py"
        init_file.touch(exist_ok=True)

        print(f"[DIR ] {folder}")

    for filename, content in FILES.items():
        file_path = root / filename

        if not file_path.exists():
            file_path.write_text(content, encoding="utf-8")
            print(f"[FILE] {filename}")

    print("\nProject setup completed successfully.")


if __name__ == "__main__":
    create_structure()
