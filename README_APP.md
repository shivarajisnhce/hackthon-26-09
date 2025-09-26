# 🛫 Flight Delay Prediction Application

This application predicts flight delays based on day of week and destination airport using machine learning built from the content instructions in the content folder.

## 📊 Overview

Built following the hackathon content guidelines, this app includes:
- **Machine Learning Model**: Logistic regression trained on FAA 2013 flight data
- **REST API**: Flask-based API serving predictions and airport data  
- **Web Frontend**: Simple, interactive HTML interface
- **Complete Workflow**: From data processing to deployed application

## 🏗️ Project Structure

```
hackthon-26-09/
├── manage-flight-data.ipynb    # Main notebook for data processing & model building
├── server/                     # Backend API
│   ├── app.py                 # Flask API server
│   ├── model.pkl              # Trained ML model
│   ├── airports.csv           # Airport reference data
│   └── requirements.txt       # Python dependencies
├── client/                    # Frontend
│   └── index.html             # Web interface
├── data/                      # Original dataset
│   └── flights.csv           # FAA flight data (271K+ records)
└── content/                   # Workshop instructions
    ├── 0-get-started.md
    ├── 1-create-model-data.md
    ├── 2-create-api.md
    └── 3-create-frontend.md
```

## 🚀 Quick Start

### 1. Start the API Server
```powershell
cd server
python app.py
```
The API will be available at `http://localhost:5000`

### 2. Open the Frontend
- **Option A**: Open `client/index.html` directly in your web browser
- **Option B**: Serve with HTTP server for better CORS handling:
  ```powershell
  cd client
  python -m http.server 8000
  ```
  Then visit `http://localhost:8000`

### 3. Use the Application
1. Select a day of the week
2. Choose a destination airport from the dropdown
3. Click "🔮 Predict Delay" to get the prediction

## 🔌 API Endpoints

| Endpoint | Method | Description | Example |
|----------|--------|-------------|---------|
| `/predict` | GET | Predict delay probability | `/predict?day_of_week=1&airport_id=12892` |
| `/airports` | GET | List all airports | `/airports` |
| `/health` | GET | Health check | `/health` |

### Example API Usage:
```bash
# Get delay prediction for Monday flight to Las Vegas (airport ID 12892)
curl "http://localhost:5000/predict?day_of_week=1&airport_id=12892"

# Response:
{
  "certainty": 0.8234,  # Probability of no delay
  "delay": 0.1766       # Probability of delay (>15 min)
}
```

## 🧠 Model Details

- **Algorithm**: Logistic Regression
- **Features**: 
  - Day of Week (1=Monday, 7=Sunday)
  - Destination Airport ID
- **Target**: Flight arrival delay > 15 minutes (binary)
- **Training Data**: 245,381 flights after preprocessing
- **Accuracy**: ~86.9%
- **Data Source**: FAA flight data from 2013

## 📈 Built Following Content Guidelines

This project follows the exact requirements from the content folder:

### ✅ 1-create-model-data.md Requirements:
- ✅ Cleansed data by handling null values (replaced with zeros)
- ✅ Created model predicting delay chances for day/airport pairs  
- ✅ Saved model to file (model.pkl) for external use
- ✅ Created airport names/IDs file (airports.csv)

### ✅ 2-create-api.md Requirements:
- ✅ Endpoint accepting day of week and airport ID
- ✅ Returns delay probability and confidence
- ✅ Endpoint returning airport list sorted alphabetically
- ✅ All data returned as JSON
- ✅ Uses Flask framework

### ✅ 3-create-frontend.md Requirements:
- ✅ UI displaying days of week and airports
- ✅ Calls API after user selection
- ✅ Displays results to user
- ✅ Handles CORS for API communication

## 🔧 Development Setup

If you want to modify or extend the application:

```powershell
# Install dependencies
pip install pandas numpy scikit-learn flask flask-cors matplotlib seaborn

# Run the Jupyter notebook to rebuild the model
# Open manage-flight-data.ipynb and run all cells

# Start development server
cd server
python app.py
```

## 🎯 Features

- **Real-time Predictions**: Get instant delay probability predictions
- **70 Airports**: Covers major US airports from the dataset
- **Historical Data**: Based on 271K+ actual flight records
- **Responsive Design**: Works on desktop and mobile
- **Error Handling**: Graceful handling of API errors
- **CORS Enabled**: Frontend can call API from any origin

## 📊 Sample Predictions

The model provides probabilities like:
- Monday flight to Las Vegas: ~17% delay chance
- Friday flight to Chicago O'Hare: ~25% delay chance  
- Sunday flight to Atlanta: ~15% delay chance

## 🏆 Workshop Achievement

This application successfully demonstrates:
- Working with GitHub Copilot for ML development
- End-to-end data science workflow
- API development and deployment
- Frontend integration
- Real-world dataset processing (270K+ records)

Built as part of the GitHub Copilot workshop following the content guidelines! 🎉
