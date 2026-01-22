"""
Machine Learning Utility Functions
Author: Zaeem Zaman
GitHub: https://github.com/zaime-zaman

This module contains utility functions for:
- Reading and loading datasets
- Preprocessing and transforming data
- Training machine learning models
- Evaluating model performance
"""

import os
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, MinMaxScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score


# Get the working directory of the main.py file
working_dir = os.path.dirname(os.path.abspath(__file__))

# Get the parent directory
parent_dir = os.path.dirname(working_dir)


def read_data(file_name):
    """
    Read data from CSV or Excel files.
    
    Args:
        file_name (str): The name of the file to read from the data folder
        
    Returns:
        pd.DataFrame: The loaded dataframe, or None if format is not supported
    """
    file_path = f"{parent_dir}/data/{file_name}"
    if file_path.endswith('.csv'):
    """
    Preprocess data by handling missing values, scaling, and encoding.
    
    Steps:
    1. Split features and target
    2. Handle missing values (mean for numerical, mode for categorical)
    3. Scale numerical features
    4. Encode categorical features using one-hot encoding
    5. Split into train and test sets
    
    Args:
        df (pd.DataFrame): Input dataframe
        target_column (str): Name of the target column
        scaler_type (str): Type of scaler - 'standard' or 'minmax'
        
    Returns:
        tuple: (X_train, X_test, y_train, y_test)
    """
    # Split features and target
    X = df.drop(columns=[target_column])
    y = df[target_column]

    # Check if there are only numerical or categorical columns
    numerical_cols = X.select_dtypes(include=['number']).columns
    categorical_cols = X.select_dtypes(include=['object', 'category']).columns

    if len(numerical_cols) == 0:
        pass
    else:
        # Split data into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Impute missing values for numerical columns (mean imputation)
        num_imputer = SimpleImputer(strategy='mean')
        X_train[numerical_cols] = num_imputer.fit_transform(X_train[numerical_cols])
        X_test[numerical_cols] = num_imputer.transform(X_test[numerical_cols])

        # Scale the numerical features based on scaler_type
        if scaler_type == 'standard':
            scaler = StandardScaler()
        elif scaler_type == 'minmax':
            scaler = MinMaxScaler()

        X_train[numerical_cols] = scaler.fit_transform(X_train[numerical_cols])
        X_test[numerical_cols] = scaler.transform(X_test[numerical_cols])

    if len(categorical_cols) == 0:
        pass
    else:
        # Impute missing values for categorical columns (mode imputation)
        cat_imputer = SimpleImputer(strategy='most_frequent')
        X_train[categorical_cols] = cat_imputer.fit_transform(X_train[categorical_cols])
        X_test[categorical_cols] = cat_imputer.transform(X_test[categorical_cols])

        # One-hot encode categorical features
        encoder = OneHotEncoder()
        X_train_encoded = encoder.fit_transform(X_train[categorical_cols])
        X_test_encoded = encoder.transform(X_test[categorical_cols])
    """
    Train a machine learning model and save it to disk.
    
    Args:
        X_train (pd.DataFrame): Training features
        y_train (pd.Series): Training target values
        model: Scikit-learn model object
        model_name (str): Name to save the model with
        
    Returns:
        model: The trained model object
    """
    # Training the selected model
    model.fit(X_train, y_train)
    # Saving the trained model
    with open(f"{parent_dir}/trained_model/{model_name}.pkl", 'wb') as file:
        pickle.dump(model, file)
    return model

DataFrame(X_test_encoded.toarray(), columns=encoder.get_feature_names(categorical_cols))
        X_train = pd.concat([X_train.drop(columns=categorical_cols), X_train_encoded], axis=1)
        X_test = pd.concat([X_test.drop(columns=categorical_cols), X_test_encoded], axis=1)

    return X_train, X_test, y_train, y_test


# Step 3: Train the model
def """
    Evaluate the trained model on test data.
    
    Args:
        model: Trained model object
        X_test (pd.DataFrame): Test features
        y_test (pd.Series): Test target values
        
    Returns:
        float: Accuracy score rounded to 2 decimal places
    """
    train_model(X_train, y_train, model, model_name):
    # training the selected model
    model.fit(X_train, y_train)
    # saving the trained model
    with open(f"{parent_dir}/trained_model/{model_name}.pkl", 'wb') as file:
        pickle.dump(model, file)
    return model


# Step 4: Evaluate the model
def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    accuracy = round(accuracy, 2)
    return accuracy
