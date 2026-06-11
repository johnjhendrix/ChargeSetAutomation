# Charge Set Automation (HIPAA-Safe Version)

## Overview

Charge Set Automation is a local Python utility designed to streamline the process of converting preference card PDFs into structured charge set entries.

This tool extracts relevant charge items from a preference card PDF, cleans and normalizes the text, and allows the user to step through each item interactively while automatically copying formatted values to the clipboard for fast entry into downstream systems.

This version is intended for **local use only** and is structured to avoid handling or storing sensitive data in source control.

---

## Purpose

The tool helps reduce manual effort when building or validating charge sets by:

- Extracting item names from preference card PDFs
- Removing unnecessary formatting, headers, and noise
- Standardizing item names using predefined replacement rules
- Supporting quantities where applicable
- Providing a step-by-step workflow for copying items into another system

---

## Key Features

- 📄 PDF parsing using PyPDF2
- 🧹 Automatic cleanup of irrelevant lines (headers, metadata, formatting)
- 🔁 Replacement dictionary for normalizing item names
- 🔢 Quantity detection and formatting (e.g., `(QTY X)`)
- 📋 Clipboard integration for rapid data entry
- ⏭ Interactive navigation (next, back, repeat, restart)
- 🧠 Section-based parsing (Sutures, Medications, Instruments, Supplies)

---

## How It Works

1. The script scans the working directory for PDF files
2. You select a file from the list
3. The tool:
   - Extracts text from the PDF
   - Filters out non-relevant content
   - Identifies structured sections and charge items
4. Each item is:
   - Cleaned and normalized
   - Optionally mapped using replacement rules
   - Copied to your clipboard automatically
5. You navigate through items interactively:
   - `Enter` → next item  
   - `b` → go back  
   - `r` → repeat current  
   - `s` → restart  
   - `q` → quit  

---

## Requirements

Install required Python packages:

```bash
pip install PyPDF2 pyperclip

------------------------------------------------------------------------------------------------

How To Use

Place your preference card PDF in the same folder as the script
Run the script:

Shellpython main.pyShow more lines

Select the desired PDF
Follow the interactive prompts
Paste each copied value into your target system as you go


Replacement Logic
The script includes a built-in dictionary (REPLACEMENTS) to standardize item names by removing internal codes and identifiers.
Example:
"SYRINGE 50CC LUER-LOK BF309653" → "SYRINGE 50CC LUER-LOK"

This helps align extracted text with system-friendly naming conventions.

Limitations

Depends on consistent PDF formatting
Uses text extraction (layout-based PDFs may vary)
Quantity detection relies on numeric patterns
Does not validate clinical or billing accuracy
Requires manual review during use


Best Practices

Run only on secure, internal systems
Do not commit PDFs or output data
Keep all processing local
Review each item before use in production systems


Future Improvements

Batch processing of multiple PDFs
Improved parsing accuracy for complex layouts
GUI version for non-technical users
Enhanced matching and normalization logic


Author
Jayden Hendrix
