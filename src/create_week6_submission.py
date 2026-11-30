
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "reports" / "week6_deep_dive_submission.zip"

INCLUDE_FOLDERS = [
    "src",
    "sql",
    "reports",
    "visualizations",
]

EXCLUDE_DIRS = {
    "venv",
    ".venv",
    "__pycache__",
    ".git",
}

EXCLUDE_FILES = {
    "week6_deep_dive_submission.zip",
    "milestone_1_submission.zip",
    "create_week6_submission.py",
}

# Only include deliverables and project code.
# Do not include raw/processed patient data or database files.
ALLOWED_EXTENSIONS = {
    ".py", ".sql", ".md", ".csv", ".xlsx", ".png"
}

with ZipFile(OUTPUT, "w", ZIP_DEFLATED) as zip_file:
    for folder_name in INCLUDE_FOLDERS:
        folder = ROOT / folder_name

        if not folder.exists():
            print("Skipped missing folder:", folder_name)
            continue

        for path in folder.rglob("*"):
            if not path.is_file():
                continue

            relative = path.relative_to(ROOT)

            if any(part in EXCLUDE_DIRS for part in relative.parts):
                continue

            if path.name in EXCLUDE_FILES:
                continue

            if path.suffix.lower() not in ALLOWED_EXTENSIONS:
                continue

            # Exclude generated databases and any data directory contents.
            if "data" in relative.parts:
                continue

            zip_file.write(path, relative.as_posix())

print("WEEK 6 SUBMISSION ZIP CREATED")
print("File:", OUTPUT)
print("Size:", f"{OUTPUT.stat().st_size / 1024:.2f} KB")

with ZipFile(OUTPUT, "r") as zip_file:
    files = zip_file.namelist()
    print("Files packaged:", len(files))
    print("\nIncluded folders:")
    for folder in INCLUDE_FOLDERS:
        count = sum(name.startswith(folder + "/") for name in files)
        print(f"{folder}: {count} files")
