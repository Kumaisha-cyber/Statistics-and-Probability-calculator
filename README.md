# Statistics and Probability Calculator

## Live Website

[Open Statistics and Probability Calculator](https://kumaisha-cyber-statistics-and-probability-calculator-app-edrohq.streamlit.app/)


A user-friendly web application developed using **Python, Streamlit and Matplotlib**. It helps students calculate descriptive statistics and solve basic probability, permutation and combination problems.

## Main Modules

### 1. Descriptive Statistics
- Mean, median and mode
- Minimum, maximum and range
- Population and sample variance
- Population and sample standard deviation
- Frequency distribution table
- Histogram for data visualization
- Download calculated results as a CSV report

### 2. Probability
- Probability using favourable and total outcomes
- Decimal and percentage results
- Fraction representation
- Input validation

### 3. Permutations and Combinations
- Permutation (nPr)
- Combination (nCr)
- Validation of n and r

## Software Requirements
- Python 3.9 or newer
- Streamlit
- Matplotlib

## How to Run
1. Clone the repository:
   `git clone https://github.com/Kumaisha-cyber/Statistics-and-Probability-calculator.git`
2. Open the project folder:
   `cd Statistics-and-Probability-calculator`
3. Install packages:
   `pip install -r requirements.txt`
4. Start the application:
   `streamlit run app.py`
5. Open the local address shown in the terminal (usually `http://localhost:8501`).

## Run Tests
Run the built-in unit tests:
`python -m unittest`

## Sample Calculation
Input data: 10, 20, 20, 30, 40

- Mean = 24
- Median = 20
- Mode = 20
- Minimum = 10
- Maximum = 40
- Range = 30

For a probability example, if one outcome is favourable out of six equally likely outcomes, P(E) = 1/6 = 0.1667 (16.67%).

## Project Structure
- `app.py` – Streamlit user interface
- `calculations.py` – reusable mathematical calculation functions
- `test_calculations.py` – unit tests
- `requirements.txt` – required Python packages

## Conclusion
This project provides a simple and interactive way to perform common statistical and probability calculations. It reduces manual calculation effort and presents results in a clear format with a visual histogram.

**Technology:** Python | Streamlit | Matplotlib
