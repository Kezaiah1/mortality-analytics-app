# 🏥 Smart Analytics System for Mortality Prediction

A comprehensive web-based analytics system for predicting mortality patterns in Greater Accra, Ghana using machine learning techniques.

## 📋 Overview

This system leverages **Linear Regression** and **Artificial Neural Networks (ANN)** to forecast mortality trends and provides an interactive dashboard for visualization and analysis. Designed for health officers and researchers working with mortality data.

## ✨ Features

### 📊 Data Management

- CSV/Excel file upload with drag-and-drop support

- Automatic data validation and quality checks
- Missing value handling (mean/median/mode/zero imputation)
- Outlier detection and removal
- Feature scaling and categorical encoding
- Data quality reports

### 🤖 Machine Learning Models

- **Linear Regression**: Simple, interpretable model with coefficient analysis
- **Artificial Neural Network (ANN)**: Deep learning model with configurable architecture
- Hyperparameter tuning for ANN (layers, neurons, learning rate, epochs)
- Model comparison and performance evaluation

### 📈 Analytics & Visualization

- Mortality trends over time
- Age-specific mortality patterns
- Sex-based mortality comparisons
- Correlation heatmaps
- Actual vs Predicted visualizations
- Residual analysis
- Forecast visualizations with confidence intervals

### 🔮 Forecasting

- Generate predictions for 1-10 years ahead
- Scenario-based forecasting (age groups, sex)
- Multiple model comparison
- Downloadable forecast results

### 📊 Performance Metrics

- RMSE (Root Mean Squared Error)
- MAE (Mean Absolute Error)
- R² (R-squared score)
- MAPE (Mean Absolute Percentage Error)
- Residual plots and analysis

### 🔐 Authentication

- User login system
- Session management
- Firebase integration for user storage

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Firebase project with Firestore enabled
- Firebase service account key

### Setup Steps

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd mortality-analytics-app
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Firebase**
   - Place your Firebase service account key at `firebase/serviceAccountKey.json`
   - Ensure Firestore is enabled in your Firebase project

5. **Run the application**

   ```bash
   streamlit run app.py
   ```

6. **Access the application**
   - Open your browser and navigate to `http://localhost:8501`
   - Default credentials: Username: `admin`, Password: `admin123`

## 📁 Project Structure

mortality-analytics-app/
├── app.py                      # Main Streamlit application
├── pages/                      # Streamlit pages
│   ├── 1_Home.py              # Home/Overview page
│   ├── 2_Data_Upload.py       # Data upload & preprocessing
│   ├── 3_EDA.py               # Exploratory data analysis
│   ├── 4_Model_Training.py    # Model training interface
│   ├── 5_Forecasting.py      # Mortality forecasting
│   ├── 6_Visualization.py    # Visualization & comparison
│   └── 7_Performance.py      # Model performance metrics
├── models/                     # ML models
│   ├── linear_regression.py   # Linear Regression implementation
│   ├── ann_model.py          # ANN implementation
│   └── model_utils.py        # Model utility functions
├── utils/                      # Utility modules
│   ├── data_preprocessing.py  # Data preprocessing functions
│   ├── visualization.py      # Visualization functions
│   └── authentication.py     # Authentication system
├── config/                     # Configuration
│   └── config.py             # System configuration
├── data/                       # Data storage
│   ├── raw/                  # Raw uploaded data
│   └── processed/            # Processed data
├── firebase/                   # Firebase configuration
│   ├── firebase_config.py    # Firebase setup
│   └── serviceAccountKey.json # Firebase credentials (not in repo)
├── requirements.txt           # Python dependencies
└── README.md                  # This file

## 📝 Data Format

Your CSV/Excel file should contain the following columns:

- **Year**: Calendar year (numeric, e.g., 2015, 2016)
- **Age_Group**: Age group category (string, e.g., "0-4", "5-14", "15-24")
- **Sex**: Gender (string, "Male" or "Female")
- **Deaths**: Number of deaths (numeric)
- **Population**: Population size (numeric)
- **Mortality_Rate**: Mortality rate (numeric, optional - will be calculated if missing)

### Example Data Format

```csv
Year,Age_Group,Sex,Deaths,Population,Mortality_Rate
2015,0-4,Male,150,50000,0.003
2015,0-4,Female,130,48000,0.0027
2015,5-14,Male,45,75000,0.0006
2016,0-4,Male,160,51000,0.0031
2016,0-4,Female,140,49000,0.0029
```

## 🎯 Usage Guide

### 1. Login

- Use default credentials or create new user accounts
- Default: Username: `admin`, Password: `admin123`

### 2. Upload Data

- Navigate to "Data Upload & Preprocessing"
- Upload your CSV/Excel file
- Review data quality report
- Configure preprocessing options
- Preprocess and download processed data

### 3. Exploratory Data Analysis

- View mortality trends over time
- Analyze age-specific patterns
- Compare sex-based mortality
- Explore correlations

### 4. Train Models

- Select models to train (Linear Regression and/or ANN)
- Configure hyperparameters for ANN
- Train models and view performance metrics

### 5. Generate Forecasts

- Select forecast horizon (1-10 years)
- Choose age groups and sex categories
- Generate predictions
- Download forecast results

### 6. Visualize Results

- Compare historical vs predicted values
- View model comparison charts
- Analyze age-group breakdowns
- Compare scenarios

### 7. Evaluate Performance

- Review performance metrics
- Analyze residuals
- Compare model performance
- View detailed model information

## 🔧 Model Details

### Linear Regression

- **Equation**: Mortality_Rate = β₀ + β₁(Age) + β₂(Sex) + β₃(Calendar_Year) + ε
- **Features**: Age, Sex, Calendar Year
- **Output**: Predicted mortality rate
- **Advantages**: Interpretable, fast training, coefficient analysis

### Artificial Neural Network (ANN)

- **Architecture**: Multi-layer feedforward network
- **Mathematical representation**: y_t = α₀ + Σ(α_j *g(β₀_j + Σ(β_i_j* y_{t-i}))) + ε_t
- **Layers**: Input → Hidden (configurable) → Output
- **Activation**: ReLU for hidden layers, Linear for output
- **Advantages**: Non-linear relationships, flexible architecture

## Performance Metrics

- **RMSE**: Root Mean Squared Error - measures average error magnitude
- **MAE**: Mean Absolute Error - average absolute difference
- **R²**: R-squared - proportion of variance explained
- **MAPE**: Mean Absolute Percentage Error - percentage error

## 🔐 Security Notes

- Default passwords should be changed in production
- Use environment variables for sensitive credentials
- Implement proper password hashing (currently SHA256)
- Consider role-based access control for production

## 🐛 Troubleshooting

### Firebase Connection Issues

- Ensure `serviceAccountKey.json` is in the correct location
- Verify Firestore is enabled in Firebase console
- Check Firebase credentials are valid

### Model Training Errors

- Ensure data has required columns
- Check for missing values in target column
- Verify sufficient data for training

### Import Errors

- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version (3.8+)

## 📚 Data Sources

For real-world data, refer to:

- **Ghana Statistical Service (GSS)**: Official statistics for Ghana
- **Ghana Birth and Death Registry**: Vital statistics data

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📄 License

This project is licensed under the MIT License.

## 👥 Authors

Developed for mortality analytics in Greater Accra, Ghana.

## 🙏 Acknowledgments

- Ghana Statistical Service
- Ghana Birth and Death Registry
- Streamlit community
- TensorFlow/Keras team

---

**Note**: This is a development system. For production use, implement additional security measures, error handling, and data validation.
