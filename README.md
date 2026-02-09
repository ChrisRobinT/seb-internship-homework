# seb-internship-homework

ECB Exchange Rates ETL Pipeline for SEB Youth LAB Software Developer Internship application.

## Overview

This project implements a simple ETL (Extract-Transform-Load) pipeline that:
- Extracts Euro foreign exchange reference rates from the European Central Bank (ECB)
- Transforms the data by filtering for USD, SEK, GBP, and JPY currencies and calculating historical means
- Loads the results into a Markdown table

## Requirements

- Python 3.12 or later
- Dependencies listed in `requirements.txt`

## Installation
```bash
# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage
```bash
python3 exchange_rates.py
```

This will generate `exchange_rates.md` in the project root with the current exchange rates and historical means.

## Output Example

The generated `exchange_rates.md` contains:

| Currency Code | Rate | Mean Historical Rate |
|:--------------|-----:|---------------------:|
| USD | 1.1886 | 1.1823 |
| SEK | 10.6505 | 9.6888 |
| GBP | 0.8701 | 0.7847 |
| JPY | 185.6500 | 131.5917 |

## AI Tool Usage

AI tools were used for confirming the ETL structure, for minor
code style suggestions, and efficient creation of README file. 
All implementation, testing, and final code decisions were completed
manually by the author.

## Project Structure
```
seb-internship-homework/
├── exchange_rates.py         # Main ETL script
├── exchange_rates.md          # Output file (generated)
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Author

Chris-Robin Tals  
Computer Science Student, Radboud University