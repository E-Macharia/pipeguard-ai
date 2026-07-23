from pathlib import Path


# ETL imports
from ingestion.extract import extract
from transformation.clean import clean
from validation.quality_checks import quality_check
from loading.database import load_dataframe



# Project root directory

BASE_DIR = Path(__file__).resolve().parents[1]



# Raw dataset location

RAW_FILE = (

    BASE_DIR /

    "data" /

    "raw" /

    "kpc_pipeline_sensor_data.csv"

)



# Processed dataset location

PROCESSED_FILE = (

    BASE_DIR /

    "data" /

    "processed" /

    "clean_pipeline_data.csv"

)



# Create processed directory if missing

PROCESSED_FILE.parent.mkdir(

    parents=True,

    exist_ok=True

)



def run_pipeline():

    print(
        "\n========== PIPEGUARD AI ETL PIPELINE ==========\n"
    )



    # =========================
    # 1. EXTRACT
    # =========================

    df = extract(

        RAW_FILE

    )



    # =========================
    # 2. TRANSFORM
    # =========================

    clean_df = clean(

        df

    )



    # =========================
    # 3. VALIDATE
    # =========================

    report = quality_check(

        clean_df

    )



    print(
        "\nDATA QUALITY REPORT"
    )

    print(
        "-------------------"
    )



    for key, value in report.items():

        print(
            f"{key}: {value}"
        )



    # =========================
    # 4. SAVE PROCESSED DATA
    # =========================

    clean_df.to_csv(

        PROCESSED_FILE,

        index=False

    )


    print(
        "\nProcessed dataset saved:"
    )

    print(
        PROCESSED_FILE
    )



    # =========================
    # 5. LOAD TO POSTGRESQL
    # =========================

    load_dataframe(

        clean_df,

        "pipeline_readings"

    )



    print(
        "\n========== PIPELINE COMPLETED =========="
    )




if __name__ == "__main__":

    run_pipeline()