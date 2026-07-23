import pandas as pd
import random
import os

from pathlib import Path
from datetime import datetime, timedelta



BASE_DIR = Path(__file__).resolve().parents[2]


RAW_FOLDER = BASE_DIR / "data" / "raw"


RAW_FOLDER.mkdir(
    parents=True,
    exist_ok=True
)


OUTPUT_FILE = (
    RAW_FOLDER /
    "kpc_pipeline_sensor_data.csv"
)



PIPELINES = [

    "KPC-P001",
    "KPC-P002",
    "KPC-P003"

]


LOCATIONS = [

    "Mombasa",
    "Nairobi",
    "Nakuru",
    "Eldoret"

]


PRODUCTS = [

    "Petrol",
    "Diesel",
    "Jet A1"

]



def generate_data(records=10000):


    data=[]


    start_time = datetime(
        2026,
        7,
        24
    )


    for i in range(records):


        timestamp = (
            start_time +
            timedelta(minutes=i)
        )


        flow_in = random.randint(
            9000,
            15000
        )


        flow_out = (

            flow_in *

            random.uniform(
                0.95,
                1
            )

        )


        pressure = random.uniform(
            60,
            100
        )


        status="Normal"



        # Simulate pipeline leakage

        if random.random() < 0.05:


            flow_out = (

                flow_in *

                random.uniform(
                    0.70,
                    0.85
                )

            )


            pressure=random.uniform(
                20,
                50
            )


            status="Leak"



        data.append({

            "timestamp":timestamp,

            "pipeline_id":
            random.choice(PIPELINES),

            "location":
            random.choice(LOCATIONS),

            "product_type":
            random.choice(PRODUCTS),

            "flow_in":
            round(flow_in,2),

            "flow_out":
            round(flow_out,2),

            "pressure":
            round(pressure,2),

            "temperature":
            round(
                random.uniform(
                    25,
                    40
                ),
                2
            ),

            "status":status

        })


    return pd.DataFrame(data)



if __name__ == "__main__":


    df = generate_data()


    df.to_csv(

        OUTPUT_FILE,

        index=False

    )


    print(
        "Dataset generated successfully"
    )


    print(
        OUTPUT_FILE
    )