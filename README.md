# Drone Telemetry Analyzer

## Project Description
This project is a simple command-line tool built in Python to analyze simulated flight data from a drone. The script reads data from a CSV file, processes it, and calculates key metrics, such as the average speed and altitude.

## Key Skills Demonstrated
* **File I/O:** Reading data from an external text file (`flight_data.txt`).
* **Data Parsing:** Using string methods like `.strip()` and `.split(',')` to clean and separate data.
* **Data Structures:** Using lists to store and manage collected data.
* **Type Casting:** Converting strings to numbers (`float()`) for mathematical operations.
* **Error Handling:** Using a `try/except ValueError` block to gracefully handle corrupted or missing data.

## How to Run the Project
1.  Ensure you have `analyzer.py` and `flight_data.txt` in the same directory.
2.  Open your terminal in that directory.
3.  Run the script using the command:
    ```bash
    python analyzer.py
    ```

---
Built by Chrys Anderson
