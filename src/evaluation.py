import numpy as np
import pandas as pd
from scipy import stats

def holdout_tests(df, seg_col = "segment"):
    '''
    Conduct validation on held-out variables (variables excluded from clustering) using Kruskal-Wallis test and Chi-Square test to
    determine whether segments differed from the clustered segments

    Params:
    df (DataFrame): a DataFrame containing the segment labels and the held-out variables (brand_loyalty_score, loyalty_program_member, and
    premium_subscription)
    seg_col (str): name of the column holding each customer's segment label

    Returns:
    DataFrame: one row per variable with columns: variable, test, effect, effect_name, and p
    '''
    n, k = len(df), df[seg_col].nunique()
    out = []
    H, p = stats.kruskal(*[g["brand_loyalty_score"].values for _, g in df.groupby(seg_col)])
    out.append({"variable": "brand_loyalty_score", "test": "Kruskal-Wallis",
                "effect": (H - k + 1) / (n - k), "effect_name": "eta^2", "p": p})
    for col in ["loyalty_program_member", "premium_subscription"]:
        tab = pd.crosstab(df[seg_col], df[col])
        chi2, p, *_ = stats.chi2_contingency(tab)
        out.append({"variable": col, "test": "Chi-square",
                    "effect": (chi2 / (n * (min(tab.shape) - 1))) ** 0.5,
                    "effect_name": "Cramér's V", "p": p})
    return pd.DataFrame(out)