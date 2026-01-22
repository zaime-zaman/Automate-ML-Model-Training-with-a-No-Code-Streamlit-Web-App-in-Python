# No-Code ML Model Training Web App

A powerful, user-friendly Streamlit web application that enables anyone to train machine learning models without writing a single line of code. Perfect for data scientists, analysts, and ML enthusiasts who want to quickly prototype and evaluate different models.

## 🌟 Features

- **No-Code Training**: Train ML models with an intuitive web interface
- **Multiple Algorithms**: Support for 4 different machine learning algorithms:
  - Logistic Regression
  - Support Vector Classifier (SVC)
  - Random Forest Classifier
  - XGBoost Classifier
- **Data Preprocessing**: Automatic handling of:
  - Missing values (mean imputation for numerical, mode imputation for categorical)
  - Feature scaling (Standard Scaler and MinMax Scaler)
  - Categorical encoding (One-Hot Encoding)
- **Multiple Data Formats**: Support for CSV and Excel files
- **Model Evaluation**: Instant accuracy evaluation on test data
- **Model Persistence**: Save trained models for later use

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/zaime-zaman/Automate-ML-Model-Training-with-a-No-Code-Streamlit-Web-App-in-Python.git
cd Automate-ML-Model-Training-with-a-No-Code-Streamlit-Web-App-in-Python
```

2. **Create a virtual environment (optional but recommended)**
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. **Install required packages**
```bash
pip install -r requirements.txt
```

## 📖 Usage

1. **Run the Streamlit app**
```bash
streamlit run src/main.py
```

2. **Using the Application**
   - Select a dataset from the dropdown (place CSV/Excel files in the `data/` folder)
   - View a preview of the data
   - Choose the target column for prediction
   - Select a scaler type (Standard or MinMax)
   - Pick a machine learning model
   - Enter a name for your trained model
   - Click "Train the Model" button
   - View the test accuracy of your model

3. **View trained models**
   - All trained models are saved in the `trained_model/` folder as pickle files

## 📁 Project Structure

```
.
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── data/                     # Directory for datasets (CSV/Excel)
│   ├── diabetes.csv
│   └── heart.csv
├── src/                      # Source code
│   ├── main.py              # Streamlit main application
│   ├── ml_utility.py        # ML utility functions
│   └── test/                # Test files
└── trained_model/           # Directory for saved trained models
```

## 🛠️ Technology Stack

- **Streamlit**: Web framework for ML applications
- **Scikit-learn**: Machine learning library
- **XGBoost**: Gradient boosting library
- **Pandas**: Data manipulation
- **OpenPyXL**: Excel file handling

## 📊 Supported Data Formats

- CSV files (.csv)
- Excel files (.xlsx, .xls)

## 🤝 Contributing

Feel free to fork this repository and submit pull requests for any improvements!

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

**Zaeem Zaman**  
GitHub: [@zaime-zaman](https://github.com/zaime-zaman)

## 🙏 Acknowledgments

This project demonstrates the power of building ML applications with Streamlit, making machine learning accessible to everyone.

---

**Note**: Ensure your dataset has both features and a target column. The app automatically handles both numerical and categorical data.
