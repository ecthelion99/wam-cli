# WAM Calculator

A command-line tool for calculating your Weighted Average Mark (WAM) based on your unit grades.

## Installation

### Option 1: Direct Installation
1. Clone this repository
2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

### Option 2: Local pipx Installation (Recommended)
1. Make sure you have pipx installed:
```bash
python -m pip install --user pipx
python -m pipx ensurepath
```

2. Install the package locally:
```bash
pipx install -e .
```

This will install the `wamcli` command globally while keeping the package in development mode.

## Usage

The tool supports the following commands:

### Calculate WAM
```bash
wamcli calculate [additional_units...]
```
Calculates your WAM based on the grades in grades.txt and any additional units provided as arguments.
Additional units should be provided in the format: "UNIT_CODE CREDIT_POINTS GRADE"

Example:
```bash
wamcli calculate "FIT1001 6 85" "FIT1002 6 90"
```

### Add Unit
```bash
wamcli add UNIT_CODE CREDIT_POINTS GRADE
```
Adds a new unit to your grades.txt file.

Example:
```bash
wamcli add FIT1001 6 85
```

### Calculate Target Grade
```bash
wamcli target TARGET_WAM REMAINING_CREDITS
```
Calculates the required average grade for your remaining units to achieve a target WAM.

Example:
```bash
wamcli target 80 24
```

## File Format

The grades.txt file should contain one unit per line in the following format:
```
UNIT_CODE CREDIT_POINTS GRADE
```

Example:
```
FIT1001 6 85
FIT1002 6 90
```

## WAM Formula

The WAM is calculated using the following formula:

WAM = (Σ (first year unit marks × unit credit points × 0.5) + Σ (later year unit marks × unit credit points × 1.0))
      ÷
      (Σ (first year unit credit points × 0.5) + Σ (later year unit credit points × 1.0)) 