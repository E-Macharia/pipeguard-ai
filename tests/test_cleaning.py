import pandas as pd
from src.transformation.clean import clean

def test_clean():
    """
    Tests that the data cleaning step removes duplicates, filters negative flows,
    and computes product loss correctly.
    """
    df = pd.DataFrame({
        "timestamp": ["2026-07-24 00:00:00", "2026-07-24 00:00:00", "2026-07-24 00:01:00"],
        "flow_in": [100.0, 100.0, -50.0],
        "flow_out": [98.0, 98.0, 48.0]
    })
    
    cleaned = clean(df)
    
    # Duplicate removed, negative flow filtered out
    assert len(cleaned) == 1
    assert float(cleaned.iloc[0]["product_loss"]) == 2.0
