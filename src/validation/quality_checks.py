def quality_check(df):


    report={}


    report["total_records"]=len(df)



    report["missing_values"]=(
        df.isnull()
        .sum()
        .sum()
    )



    report["negative_flow"]=(
        df["flow_in"] < 0
    ).sum()



    report["shrinkage_events"]=(
        df["status"]=="Leak"
    ).sum()



    return report