import pandas as pd

def groupby_basics(data: dict, group_col: str, value_col: str) -> dict:
    """
    Returns sum, mean, and count dictionaries keyed by group label.
    """
    df=pd.DataFrame(data)
    mn=df.groupby(group_col)[value_col]
    return{
        "sum":mn.sum().to_dict(),
        "count":mn.count().to_dict(),
        "mean":mn.mean().to_dict()
    }
    
    
