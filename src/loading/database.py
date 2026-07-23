from sqlalchemy import create_engine
from config.settings import DATABASE_URL


engine = create_engine(
    DATABASE_URL,
    echo=False
)


def load_dataframe(df, table_name):

    print("Loading data into PostgreSQL...")


    df.to_sql(

        name=table_name,

        con=engine,

        if_exists="append",

        index=False

    )


    print(
        f"{len(df)} records loaded into {table_name}"
    )