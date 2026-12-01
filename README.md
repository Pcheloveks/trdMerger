# trdMerger

Builds a three-column, landscape A4 team reference document (TRD) PDF from C++ templates, with keyword highlighting and page numbers.

## Run

```sh
python3 -m pip install reportlab
printf '%s\n' 'trd.pdf' '../Cp-lib-trd' 'Team Name' '.git' '' | python3 mergeScript.py
```

The script reads five lines from standard input, in order.

1. Output PDF path
2. Template root directory
3. Team name
4. Space-separated directory names to skip
5. Space-separated file names to skip

Use a blank line for an empty skip list. Put templates in category folders directly under the root. Keep loose files out of the root and subfolders out of the category folders, since the script stops scanning at the first unexpected entry.

Templates use the exact markers `// === Description ===`, `// === Sources ===`, `// === Dependencies ===`, and `// === Code ===`. The PDF includes descriptions, dependencies, and code.
