import pandas as pd


def get_df_train( ):
    train = pd.read_csv("/home/yaz00ub/RideFlow-DynamicPricing-ML/data/nyc-taxi-trip-duration/train.csv")
    test = pd.read_csv("/home/yaz00ub/RideFlow-DynamicPricing-ML/data/nyc-taxi-trip-duration/test.csv")

    return train
def get_df_test( ):
    test = pd.read_csv("/home/yaz00ub/RideFlow-DynamicPricing-ML/data/nyc-taxi-trip-duration/test.csv")

    return test
