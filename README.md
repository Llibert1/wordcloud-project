# Wordcloud Project

## Description
This project generates an **interactive wordcloud** from a specific CSV file. The main purpose is to showcase the **final result**, not to provide a fully generic pipeline.

## Result
The final output can be found in:  
`R/output/`

There is a `wordcloud.html` file, which can be opened directly in a web browser (e.g., Google Chrome) to view the visualization.

## Reproducing with your own data

To generate a word cloud with a different CSV, follow these steps:

1. **Place your CSV** in the `python/data/` folder.  

2. **Prepare the Python environment**:
   ```bash
   # Create a virtual environment
   python -m venv venv
   # Activate it (Windows)
   venv\Scripts\activate
   # or (macOS/Linux)
   source venv/bin/activate
   # Install dependencies
   pip install -r requirements.txt

3. **Adjust the Python script** `transform_csv.py` to match the structure of your new CSV.

4. **Prepare the R environment:**
    ```bash
    # Load renv
    renv::activate()
    # Restore packages from the lockfile
    renv::restore()

5. **Run the scripts:**
- Run `transform_csv`.py to transform the CSV.
- Run `plot_wordtag.R` to generate the word cloud.

The output will be saved in:
`R/output/`

> ⚠️ Note: The pipeline is only a reference; the Python script must be adapted for new data.