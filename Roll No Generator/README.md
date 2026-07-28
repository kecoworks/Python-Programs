#  Roll Number Generator

A Python-based automation tool that generates student roll numbers and updates Excel sheets automatically.

This project was developed to simplify student data management by generating roll numbers based on the academic year, department, specialization, semester, and batch information.

##  Features

- Automatic roll number generation
- Excel integration using Pandas
- Department and specialization selection
- Batch-wise roll number creation
- Automatic section code generation
- Faculty allocation
- Password-protected access
- Automatic Excel export
- Error handling (Version 2)

## Departments Supported ( Can be changed according to the Courses and department)

### Computer Science

- Core
- AI & ML
- AI & DS
- Cyber Security

### Commerce

- General
- CA

### Design

- General
- Animation

### Electronics

- ECE

## Roll Number Format

```
YY + Batch + Specialization + Student Number
```

Example

```
2501ADS0001
```

## Technologies Used

- Python
- Pandas
- Excel (.xlsx)

## Requirements

```bash
pip install pandas openpyxl
```

## How to Run

```bash
python roll_no_generator.py
```

Follow the on-screen instructions.

## Version History

### Version 1

- Basic functionality
- Excel generation
- Password validation
- Manual error handling

### Version 2

- Improved code structure
- Exception handling
- Better validation
- Automatic output file naming
- Cleaner workflow

## Concepts Used

- Functions
- Match-Case
- Exception Handling
- File Handling
- Pandas
- Excel Automation
- String Formatting
- Loops

## Future Improvements

- GUI Version
- Database Integration
- QR Code generation
- Student ID Card generation
- PDF export
- Login system

## Author

**Kamesh G**