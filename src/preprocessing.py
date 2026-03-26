from sklearn.preprocessing import LabelEncoder
import pickle

def preprocess_data(df):
    """
    Preprocess dataset and save feature names
    """
    df = df.drop(columns=["CustomerID"], axis=1)  # Drop ID column
    df = df.copy()



    # Encode categorical columns
    encoder = LabelEncoder()
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = encoder.fit_transform(df[col])

    # Target = last column
    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]

    # Save feature names (IMPORTANT FOR STREAMLIT)
    feature_names = X.columns.tolist()
    pickle.dump(feature_names, open("deployment/features.pkl", "wb"))

    return X, y