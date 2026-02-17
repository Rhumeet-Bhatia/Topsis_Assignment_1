## Assignment-1: TOPSIS for Multiple-Criteria Decision Making 

## Overview

This project implements the TOPSIS (Technique for Order Preference by Similarity to Ideal Solution) algorithm for multi-criteria decision making. The system evaluates alternatives based on multiple weighted criteria and ranks them according to their distance from an ideal best and ideal worst solution.

The assignment is delivered in three stages:

- Command-line TOPSIS implementation
- PyPI package with CLI support
- Flask-based web service capable of emailing ranked results



## Part-I: Command Line Program

### Description
Part-I provides a command-line implementation of the TOPSIS algorithm. The script reads a dataset file, validates user inputs, computes TOPSIS scores, and generates a ranked output file.


### Command-Line Syntax
```bash
python <program.py> <InputDataFile> <Weights> <Impacts> <OutputResultFileName>
```

### Parameters
The program takes 4 input parameters (excluding the script name):

| Parameter   | Format                 | Example       | Description                     |
|------------|-------------------------|--------------|---------------------------------|
| Input file | Path string             | `"data.csv"` | Path to your CSV file           |
| Weights    | Comma-separated string  | `"1,1,1,1"`  | Weight for each criterion       |
| Impacts    | Comma-separated string  | `"+,+,-,+"`  | `+` for benefit, `-` for cost   |
| Output file| Path string             | `"result.csv"` | Where to save results         |


### Example Execution

Requirements: numpy, pandas, openpyxl

Grab an input csv or excel file strictly adheres to the following structure:
1. The file must have at least 3 columns- Candidate Identifier column followed by min. 2 criteria.
2. The first column must contain the names/IDs of the alternatives.
3. Criteria columns must contain only numeric values.

A sample dataset file (`data1.csv`) is shown below:

| Model | Corr | Rseq | RMSE | Accuracy |
|------|------|------|------|----------|
| M1 | 0.79 | 0.62 | 1.25 | 60.89 |
| M2 | 0.66 | 0.44 | 2.89 | 63.07 |
| M3 | 0.56 | 0.31 | 1.57 | 62.87 |
| M4 | 0.82 | 0.67 | 2.68 | 70.19 |
| M5 | 0.75 | 0.56 | 1.30 | 80.39 |

Run the following command through the terminal.
```bash
python topsis.py data1.csv "1,1,1,1" "+,+,-,+" output1.csv
```

The output file (`output1.csv`) is generated as shown:
| Model | Corr | Rseq | RMSE | Accuracy | Topsis Score | Rank |
| ----- | ---- | ---- | ---- | -------- | ------------ | ---- |
| M1    | 0.79 | 0.62 | 1.25 | 60.89    | 0.7722       | 2    |
| M2    | 0.66 | 0.44 | 2.89 | 63.07    | 0.2256       | 5    |
| M3    | 0.56 | 0.31 | 1.57 | 62.87    | 0.4389       | 4    |
| M4    | 0.82 | 0.67 | 2.68 | 70.19    | 0.5239       | 3    |
| M5    | 0.75 | 0.56 | 1.30 | 80.39    | 0.8114       | 1    |

### Interpretation:
The TOPSIS scores represent how close each alternative is to the ideal best solution.

From the sample output:
- M5 achieved the highest TOPSIS score (0.8114) and is ranked 1
- M2 achieved the lowest TOPSIS score (0.2256) and is ranked 5

Thus, according to the given criteria, weights, and impacts, M5 is the best alternative.

#### Sample input and output files are available in the `sample_data/` folder.

---

## Part-II: PyPI Package

### Description
In Part-II, the TOPSIS implementation is packaged and published to PyPI, allowing installation using pip and execution via a global CLI command.

### Package Information
- **Package Name:** Topsis-Rhumeet-102317171
- **Version:** 1.0.0
- **License:** MIT
- #### PyPI Link: https://pypi.org/project/Topsis-Rhumeet-102317171/1.0.0/

### Package Installation

```bash
pip install Topsis-Rhumeet-102317171
```
### Usage

```bash
topsis <InputDataFile> <Weights> <Impacts> <ResultFileName>
```

### Package Testing: Successful !
<img src="assets/package_testing.jpeg">

---

## Part-III: Web Service (Flask)

### Description
Part-III introduces a Flask-based web interface where users upload a dataset, specify weights and impacts, and receive the generated TOPSIS result file through email.


### Features

- Upload dataset file (.csv / .xlsx)
- Enter weights and impacts
- Enter valid email ID
- Output file is generated and emailed to the user

### User Interface 
<img src="assets/web_interface.jpeg">

### Email Output
<img src="assets/email.jpeg">

## Procedure to run locally
Follow these steps to set up and run the web service on your machine:

### 1. Prerequisites
Ensure you have Python installed and a Gmail account with an App Password generated (Required for SMTP authentication).

### 2. Clone and Setup
```bash
# Navigate to the web service directory
cd "web_service"

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the web_service folder to store your credentials securely:

```Plaintext
GMAIL_APP_PASSWORD=your_16_char_app_password
FLASK_SECRET_KEY=any_random_string_here
```

### 4. Launch the Server
```bash
python app.py
```

The application will start at `http://127.0.0.1:5000`.

### 5. Usage
- Open the URL in your browser.
- Upload your criteria file.
- Enter Weights and Impacts.
- Provide your email address and click **Run TOPSIS & Send Result**.
- Check your email for the `result.csv` attachment.
