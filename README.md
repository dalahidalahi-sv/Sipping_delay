## Technologies

- Python 3.10.14
- pathlib
- logging
- argparse
- datetime
- json
- csv
- random# Shipping Delay Analysis Script

## Overview

This project is a Python application
designed to help shipping teams 
analyze shipping delays.

It identifies the worst-performing port 
based on the highest individual 
shipping delay and generates 
reports containing shipping analysis results.

## Features

- Read TXT files.
- Analyze shipping delays.
- Calculate shipping delay durations.
- Classify delay severity.
- Export data to CSV.
- Generate JSON reports.
- Log errors.

##  Project Structure

```text
Shipping_Delay_Analyses_Script/
│
├── config/
│   └── logging_config.py
│
├── model_shipping/
│   └── shipping.py
│
├── models_shipping/
│   ├── __init__.py
│   └── shippings.py
│
├── scripts/
│   └── generate_test_files.py
│
├── storages/
│   ├── __init__.py
│   ├── csv_storage.py
│   ├── json_storage.py
│   └── txt_storage.py
│
├── .gitignore
├── README.md
└── main.py
```

## Requirements

- Python 3.10 or higher.
- No external dependencies are required.

## Installation

git clone https://github.com/dalahidalahi-sv/Shipping_Delay_Analyses.git

cd Shipping_Delay_Analyses

## Generate Sample Data 

Generate Sample TXT file 
```bash
python scripts/generate_test_files.py
```

## Usage

Run the shipping delay analysis:

```bash
python main.py folder_SOURCE folder_DESTINATION
```