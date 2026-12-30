# Cafe Sales Prediction

This project is a small Streamlit app that predicts the total spending for a cafe transaction.

## Run it on your computer

### What you need

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/getting-started/installation/) to install the project dependencies
- Git

### Setup and start

1. Install Python and uv if you do not already have them.
2. Clone this repository and move into its folder:

   ```bash
   git clone https://github.com/roshanrjl/Cafe_Sales.git
   cd Cafe_Sales
   ```

3. Install the dependencies:

   ```bash
   uv sync
   ```

   This creates a virtual environment and installs the versions recorded in `uv.lock`.

4. Start the app:

   ```bash
   uv run streamlit run main.py
   ```

5. Open the local address printed in the terminal (usually `http://localhost:8501`) in your browser.

To stop the app, press `Ctrl+C` in the terminal.

## Using the app

Choose the transaction details, then select **Predict Total Spending** to see the prediction. Keep the `models` folder in place; the app loads its trained model and scaler from that folder when it starts.

The notebooks and CSV files are used for data cleaning and model experimentation. You do not need to run them to use the app.
