# SHA-256 File Integrity Checker

A Python-based file integrity monitoring tool that uses SHA-256 cryptographic hashing to detect changes in files within a directory.

## Features

- Generate a baseline of file hashes.
- Verify file integrity against the saved baseline.
- Detect modified files.
- Detect newly added files.
- Detect deleted files.
- Process files in chunks for memory efficiency.
- Command-line interface using `argparse`.

## Technologies Used

- Python 3
- hashlib
- pathlib
- json
- argparse

## Project Structure

```text
file-integrity-checker/
├── integrity.py
├── baseline.json
├── files/
│   ├── document.txt
│   └── newfile.txt
└── README.md
```

## Usage

### 1. Create a baseline

```bash
python3 integrity.py create files
```

### 2. Verify file integrity

```bash
python3 integrity.py verify files
```

The program compares current file hashes against the saved baseline.

## Detection Examples

```text
UNCHANGED: files/document.txt
MODIFIED: files/document.txt
NEW FILE: files/newfile.txt
DELETED: files/notes.txt
```

## How It Works

1. Reads files in binary mode.
2. Calculates SHA-256 hashes using `hashlib`.
3. Stores file paths and hashes in `baseline.json`.
4. Compares current hashes against the baseline.
5. Reports unchanged, modified, new, and deleted files.

## Author

Shaik Syeda Sheerin
