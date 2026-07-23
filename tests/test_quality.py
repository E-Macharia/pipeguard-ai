import pandas as pd
from src.validation.quality_checks import quality_check

def test_quality_check():
    """
    Tests that quality_check generates the correct summary report of total records,
    missing values, negative flow counts, and shrinkage events.
    """
    df = pd.DataFrame({
        "timestamp": ["2026-07-24 00:00:00", "2026-07-24 00:01:00"],
        "flow_in": [100.0, -10.0],
        "flow_out": [98.0, 5.0],
        "status": ["Normal", "Leak"]
    })
    
    # Check for any nulls to verify missing values logic
    df.loc[1, "flow_out"] = None
    
    report = quality_check(df)
    
    assert report["total_records"] == 2
    assert report["negative_flow"] == 1
    assert report["missing_values"] == 1
    assert report["shrinkage_events"] == 1
