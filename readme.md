# Data Masking Script

## Overview
A comprehensive data masking script that identifies and masks sensitive personal and financial information in text data. It uses a combination of regex pattern matching and Natural Language Processing (NLP) with Named Entity Recognition (NER) to detect and anonymize sensitive data in Excel files.

## Features

### Supported Sensitive Data Types
1. **PAN (Permanent Account Number)** - Indian tax identification number
   - Pattern: `[A-Z]{5}[0-9]{4}[A-Z]{1}`
   - Example: `ABCDE1234F` → `[PAN_MASKED]`

2. **Aadhaar** - Indian 12-digit unique identity number
   - Patterns: 
     - With spaces: `2-9][0-9]{3}\s[0-9]{4}\s[0-9]{4}`
     - Without spaces: `[2-9][0-9]{11}`
   - Example: `1234 5678 9012` → `[AADHAAR_MASKED]`

3. **Mobile Numbers** - Indian phone numbers
   - Pattern: `(?:\+91|91|0)?[6-9]\d{9}`
   - Example: `+919876543210` → `[MOBILE_MASKED]`

4. **Email Addresses** - Various formats including shorthand notation
   - Pattern: Matches `name gmail.com`, `name@gmail.com`, `name at gmail.com`
   - Supported domains: Gmail, Yahoo, Outlook, Hotmail, Rediffmail, iCloud, ProtonMail
   - Example: `john@gmail.com` → `[EMAIL_MASKED]`

5. **UDYAM** - Unique business registration number
   - Pattern: `UDYAM-[A-Z]{2}-\d{2}-\d{7,10}`
   - Example: `UDYAM-AA-01-1234567` → `[UDYAM_MASKED]`

6. **UAM** - Provisional registration number
   - Pattern: `[A-Z]{2}\d{2}[A-Z]\d{7,12}`

### Named Entity Recognition (NER)
Uses Stanza NLP library to identify and mask:
- **PERSON** - Personal names
- **LOC** - Locations
- **GPE** - Geopolitical entities (countries, cities)
- **FAC** - Facilities
- **ORG** - Organizations

### Language Support
- **English** - Full NER support
- **Hindi** - Full NER support
- GPU acceleration available (auto-detected)

## Dependencies
```
pandas
re (built-in)
stanza
torch
openpyxl (for Excel support)
```

## Installation
```bash
pip install pandas stanza torch openpyxl
```

## Usage

### Basic Usage
```python
from Masking_Data import run_masking

run_masking("input.xlsx", "Column1", "Column2")
```

### Parameters
- `input_path` (str): Path to the input Excel file
- `col1` (str): Name of the first column to mask
- `col2` (str): Name of the second column to mask
- `output_path` (str, optional): Path for the output file (default: `"final_masked_data.xlsx"`)

### Example
```python
run_masking(
    input_path="customer_data.xlsx",
    col1="Name",
    col2="Contact_Info",
    output_path="masked_customer_data.xlsx"
)
```

## Function Reference

### `mask_text_comprehensive(text)`
Core masking function that applies both regex and NER-based masking.

**Parameters:**
- `text` (str): Input text to mask

**Returns:**
- `str`: Masked text with all sensitive information replaced

**Behavior:**
1. Returns original text if empty or null
2. Applies regex patterns to detect standard formats
3. Applies English NER masking
4. Applies Hindi NER masking
5. Returns fully masked text

### `run_masking(input_path, col1, col2, output_path="final_masked_data.xlsx")`
Main function to process an entire Excel file.

**Parameters:**
- `input_path` (str): Path to input Excel file
- `col1` (str): Name of first column to process
- `col2` (str): Name of second column to process
- `output_path` (str): Path for output file

**Returns:**
- None (Saves output to file)

## GPU Support
The script automatically detects and utilizes GPU acceleration if available:
```
GPU Available: True
Using GPU: NVIDIA GeForce RTX 3080
```

## Output
- All sensitive information is replaced with standardized masks: `[TYPE_MASKED]` or `[MASKED]`
- Output is saved as an Excel file with masked data
- Original file is not modified

## Example

### Input
```
Name: John Doe, PAN: ABCDE1234F, Mobile: 9876543210
Email: john@gmail.com, Aadhaar: 1234 5678 9012
```

### Output
```
Name: [MASKED], PAN: [PAN_MASKED], Mobile: [MOBILE_MASKED]
Email: [EMAIL_MASKED], Aadhaar: [AADHAAR_MASKED]
```

## Performance Notes
- First run downloads NLP models (~500MB+) for both English and Hindi
- GPU acceleration significantly speeds up NER processing for large datasets
- Regex patterns are applied before NER for efficiency

## Limitations
- Requires internet connection for first-time model downloads
- NER accuracy depends on text language purity
- Mixed language text may show reduced performance
- Column names must exist in the input Excel file

## Error Handling
- Empty or null cells are passed through unchanged
- Invalid Excel paths will raise `FileNotFoundError`
- Non-existent column names will be skipped without error

## Notes
- Supports both standard and informal email formats
- Handles multiple formatting variations for Indian identification numbers
- Case-insensitive matching for some patterns (e.g., UDYAM)
- Entity masking preserves document structure
