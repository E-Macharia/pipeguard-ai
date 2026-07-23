import pandas as pd



def clean(df):


    print(
        "Cleaning data..."
    )


    # Remove duplicates

    df=df.drop_duplicates()



    # Convert timestamp

    df["timestamp"]=pd.to_datetime(
        df["timestamp"]
    )



    # Fill missing values

    df=df.ffill()



    # Remove invalid flow

    df=df[
        df["flow_in"] > 0
    ]



    # Calculate shrinkage

    df["product_loss"]=(

        df["flow_in"]

        -

        df["flow_out"]

    )



    return df