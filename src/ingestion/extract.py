import pandas as pd

from pathlib import Path



def extract(filepath: str | Path) -> pd.DataFrame:
    """
    Extract raw pipeline data from CSV file.

    Args:
        filepath: Path to raw CSV dataset

    Returns:
        Pandas DataFrame containing pipeline readings
    """

    filepath = Path(filepath)


    print("Reading raw dataset...")


    # Check if file exists

    if not filepath.exists():

        raise FileNotFoundError(
            f"Dataset not found: {filepath}"
        )


    # Load CSV

    df = pd.read_csv(filepath)



    print(
        f"Loaded {len(df)} records"
    )


    print(
        f"Columns detected: {list(df.columns)}"
    )


    return df