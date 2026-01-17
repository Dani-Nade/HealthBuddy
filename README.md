# HealthBuddy 🏥

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.2.1-red.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.2-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**AI-Powered Health Risk Assessment System**

*Combining Deep Learning, Medical Knowledge Retrieval, and Generative AI*

[🚀 Quick Start](#quick-start) • [📚 Documentation](#documentation) • [🎯 Features](#features) • [⚙️ Architecture](#architecture) • [🤝 Contributing](#contributing)

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Quick Start](#quick-start)
- [System Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Model Performance](#model-performance)
- [Project Structure](#project-structure)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)
- [Disclaimer](#disclaimer)

---

## 🎯 Overview

**HealthBuddy** is an intelligent health risk assessment system that leverages state-of-the-art deep learning and generative AI to provide comprehensive health screening and personalized recommendations.

### Key Capabilities
- 🧠 **Symptom-Based Disease Prediction** - Identifies risks for 400+ medical conditions
- 🏃 **Lifestyle-Based Diabetes Risk** - Assesses cardiovascular and metabolic health
- 📚 **Medical Knowledge Integration** - Retrieves evidence-based information from 47K+ medical QA pairs
- 🤖 **AI-Generated Plans** - Personalized health recommendations using Google Gemini
- 🌐 **Web Interface** - User-friendly dashboard for easy access
- 🌍 **Multilingual** - Support for English and Urdu

### Why HealthBuddy?

Modern healthcare faces significant accessibility challenges:

| Challenge | HealthBuddy Solution |
|-----------|----------------------|
| ⏰ Long appointment waits | Instant 2-3 second assessment |
| 💰 High consultation costs | Free preliminary screening |
| 🌍 Limited rural access | 24/7 online availability |
| 📊 No self-assessment tools | Immediate risk indicators |

---

## ✨ Features

### 1. 🔬 Dual Neural Network System

#### **Symptom Risk Model**
- **Architecture**: 1300 → 640 → 512 → 400 neurons
- **Input**: 1,300 binary symptom indicators
- **Output**: 400 disease probability scores
- **Performance**: 88.7% top-5 accuracy
- **Framework**: PyTorch with dropout regularization

#### **Lifestyle Risk Model**
- **Architecture**: 21 → 128 → 64 → 3 neurons
- **Input**: 21 lifestyle/demographic features (age, BMI, sleep, etc.)
- **Output**: 3-class diabetes risk (No Risk / Prediabetic / Diabetic)
- **Performance**: 75.8% accuracy | 0.83 AUC-ROC
- **Framework**: PyTorch with probability calibration

### 2. 📚 Medical Knowledge Integration

- **Database**: MedQuAD (47,457 medical Q&A pairs from NIH, CDC, FDA)
- **Retrieval**: Semantic similarity search using SBERT embeddings
- **Performance**: 84% recall@5
- **Embedding Model**: all-MiniLM-L6-v2 (384 dimensions)

### 3. 🤖 Generative AI Integration

- **Provider**: Google Gemini API
- **Purpose**: Generate personalized health plans and recommendations
- **Context**: Uses symptom analysis + medical knowledge for guidance
- **Output**: Natural language health recommendations

### 4. 📊 Comprehensive Reporting

- **Format**: Interactive PDF reports with visualizations
- **Contents**: Risk scores, condition details, medical facts, recommendations
- **Generation**: Real-time report creation from assessment results

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- CUDA 11.8+ (for GPU acceleration, optional but recommended)
- 4GB RAM minimum

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/HealthBuddy.git
cd HealthBuddy
```

2. **Create virtual environment**
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
# Create .env file
cp .env.example .env
# Edit .env and add your Google Gemini API key
echo "GOOGLE_API_KEY=your_api_key_here" >> .env
```

5. **Run the application**
```bash
cd app
python main.py
```

The application will be available at `http://localhost:5000`

---

## ⚙️ Architecture

```
┌─────────────────────────────────────────────┐
│        Flask Web Application                │
│  (Templates: HTML/CSS/JavaScript)           │
└────────────────┬────────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
   ┌────▼──────┐   ┌──────▼──────┐
   │ /symptom  │   │ /lifestyle  │
   │  endpoint │   │  endpoint   │
   └────┬──────┘   └──────┬──────┘
        │                 │
    ┌───▼─────────────────▼───┐
    │  PyTorch Neural Networks │
    ├───┬─────────────────┬───┤
    │   │ Risk Scores     │   │
    └───┴─────────────────┴───┘
        │
    ┌───▼──────────────────┐
    │  Post-Processing     │
    ├─ Top-5 conditions    │
    ├─ Severity ranking    │
    └──────┬───────────────┘
           │
      ┌────▼──────────┐
      │ MedQuAD Search├──────▶ Medical Knowledge Base
      └────┬──────────┘       (47K Q&A pairs)
           │
      ┌────▼──────────────┐
      │ Gemini API        │
      │ (Recommendations) │
      └────┬──────────────┘
           │
      ┌────▼──────────────┐
      │ PDF Report Gen    │
      │ (ReportLab)       │
      └────────────────────┘
```

---

## 🛠 Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Backend** | Flask 3.0.2 | REST API & Web Server |
| **ML/DL** | PyTorch 2.2.1 | Neural Network Inference |
| **NLP** | Sentence-Transformers 2.7.0 | Semantic Search & Embeddings |
| **AI** | Google Generative AI | Health Recommendations |
| **Frontend** | HTML5, CSS3, JavaScript | User Interface |
| **Data** | Pandas 2.2.2, NumPy 1.26.4 | Data Processing |
| **Reporting** | ReportLab 4.2.3, FPDF2 2.7.9 | PDF Generation |
| **ML Utilities** | Scikit-learn 1.4.2 | Metrics & Preprocessing |

---

## 📦 Installation

### Full Setup

1. Clone and navigate to repository
2. Create Python virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Set up environment variables (see Configuration)
5. Download trained models (see Models)
6. Run: `python app/main.py`

### Docker (Optional)

```bash
docker build -t healthbuddy .
docker run -p 5000:5000 -e GOOGLE_API_KEY=your_key healthbuddy
```

---

## 💻 Usage

### Web Interface
1. Navigate to `http://localhost:5000`
2. Choose assessment type:
   - **Symptom Assessment**: Select symptoms, get disease predictions
   - **Lifestyle Assessment**: Enter health data, get diabetes risk
3. Review results with detailed recommendations
4. Download PDF report

### API Usage

#### Symptom Risk Prediction
```bash
curl -X POST http://localhost:5000/predict/symptom-risk \
  -H "Content-Type: application/json" \
  -d '{"symptom_vector": [0, 1, 0, ..., 1]}'
```

#### Lifestyle Risk Prediction
```bash
curl -X POST http://localhost:5000/predict/lifestyle-risk \
  -H "Content-Type: application/json" \
  -d '{
    "lifestyle_features": [
      45,      # age
      28.5,    # bmi
      7.5,     # sleep_hours
      0,       # smoker
      150,     # systolic_bp
      ...
    ]
  }'
```

---

## 🎯 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Main dashboard |
| `/health` | GET | Health check |
| `/predict/symptom-risk` | POST | Symptom-based prediction |
| `/predict/lifestyle-risk` | POST | Lifestyle-based prediction |
| `/medical-knowledge/<condition>` | GET | Retrieve medical facts |
| `/generate-plan` | POST | AI health plan generation |
| `/download-report/<report_id>` | GET | Download PDF report |

---

## 📊 Model Performance

### Symptom Risk Model
- **Dataset**: SymCAT-400 (1,300 symptoms × 400 conditions)
- **Top-5 Accuracy**: 88.7%
- **Top-1 Accuracy**: 64.2%
- **Training Time**: ~45 minutes (GPU)
- **Inference Latency**: ~200ms per request

### Lifestyle Risk Model
- **Dataset**: BRFSS 2015 (253,680 samples × 21 features)
- **Overall Accuracy**: 75.8%
- **Precision (Diabetes)**: 0.81
- **Recall (Diabetes)**: 0.76
- **AUC-ROC**: 0.83
- **Inference Latency**: ~50ms per request

---

## 📁 Project Structure

```
HealthBuddy/
├── app/                          # Flask application
│   ├── main.py                   # Flask app entry point
│   ├── symptom_model_loader.py   # Load symptom neural network
│   ├── lifestyle_model_loader.py # Load lifestyle neural network
│   ├── medquad_retriever.py      # Medical knowledge search
│   ├── symptom_text_to_vector.py # NLP preprocessing
│   ├── condition_labels.py       # Load disease labels
│   ├── static/                   # CSS, JavaScript, assets
│   └── templates/                # HTML templates
│
├── models/                       # Neural network definitions
│   ├── symptom_model.py
│   └── lifestyle_model.py
│
├── training/                     # Training scripts
│   ├── train_symptom_model.py
│   ├── train_lifestyle_model.py
│   └── retriever_medquad.py
│
├── stored_models/                # Trained model weights
│   ├── SymptomRisk/
│   ├── LifestyleRisk/
│   └── Reports/
│
├── datasets/                     # Training data
│   ├── symcat_400/              # Symptom data
│   ├── Diabetes Health Indicators/  # Lifestyle data
│   └── MedQuAD/                 # Medical knowledge base
│
├── documentation/               # Project documentation
├── tests/                       # Unit tests
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment template
└── README.md                    # This file
```

---

## 📚 Documentation

Comprehensive documentation is available in the `/documentation` folder:

- **[IEEE_Project_Documentation.md](documentation/IEEE_Project_Documentation.md)** - Complete technical specification
- **[User_Guide.md](documentation/User_Guide.md)** - End-user instructions
- **[Presentation.md](documentation/Presentation.md)** - Full presentation content
- **[MERMAID_DIAGRAMS_FIXED.md](documentation/MERMAID_DIAGRAMS_FIXED.md)** - System diagrams
- **[PLANTUML_DIAGRAMS.md](documentation/PLANTUML_DIAGRAMS.md)** - Architecture diagrams

---

## 🧠 Training Models

### Training Symptom Model
```bash
cd training
python train_symptom_model.py
```

### Training Lifestyle Model
```bash
cd training
python train_lifestyle_model.py
```

### Building MedQuAD Index
```bash
cd training
python retriever_medquad.py
```

---

## ⚙️ Configuration

### Environment Variables (.env)
```env
# Google Gemini API
GOOGLE_API_KEY=your_api_key_here

# Flask Configuration
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=your_secret_key

# Model Configuration
MODEL_PATH=./stored_models
DEVICE=cuda  # or cpu
```

### Model Parameters
Edit configuration in:
- `models/symptom_model.py` - Neural network architecture
- `models/lifestyle_model.py` - Neural network architecture

---

## 🧪 Testing

Run the test suite:
```bash
# Run all tests
pytest tests/

# Run specific test
pytest tests/test_api.py -v

# With coverage
pytest --cov=app tests/
```

Test files:
- `tests/test_api.py` - API endpoint tests
- `tests/test.py` - Model inference tests

---

## 🚀 Deployment

### Local Development
```bash
python app/main.py  # Runs on http://localhost:5000
```

### Production Deployment

#### Using Gunicorn
```bash
pip install gunicorn
gunicorn --workers 4 --bind 0.0.0.0:5000 app.main:app
```

#### Using Docker
```bash
docker build -t healthbuddy:latest .
docker run -p 5000:5000 \
  -e GOOGLE_API_KEY=your_key \
  healthbuddy:latest
```

#### Cloud Platforms
- **Heroku**: `git push heroku main`
- **Google Cloud**: Deploy to Cloud Run or App Engine
- **AWS**: Use Elastic Beanstalk or Lambda
- **Azure**: App Service deployment

---

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Development Guidelines
- Follow PEP 8 style guide
- Add unit tests for new features
- Update documentation as needed
- Test thoroughly before submitting PR

### Areas for Contribution
- [ ] Additional disease conditions
- [ ] Performance optimization
- [ ] Mobile app development
- [ ] Multilingual expansion
- [ ] Additional data sources
- [ ] UI/UX improvements
- [ ] Model enhancements
- [ ] Documentation

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## ⚠️ Important Disclaimer

### Medical Disclaimer

**HealthBuddy is NOT a substitute for professional medical diagnosis or treatment.**

This system is designed for:
- ✅ Preliminary health screening only
- ✅ Educational and informational purposes
- ✅ Health awareness and self-monitoring
- ✅ Supporting discussions with healthcare providers

**This tool should NOT be used for:**
- ❌ Making final medical diagnoses
- ❌ Replacing professional medical consultation
- ❌ Emergency medical decisions
- ❌ Treatment decisions without doctor approval

**Always consult qualified healthcare professionals** for:
- Medical advice and diagnosis
- Treatment recommendations
- Any serious health concerns
- Emergency medical situations

### Liability
The developers and maintainers of HealthBuddy are not liable for any health outcomes resulting from use of this tool. Users assume all responsibility for decisions made based on this system's outputs.

---

## 📞 Contact & Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/HealthBuddy/issues)
- **Email**: your.email@example.com
- **Documentation**: See `/documentation` folder

---

## 🙏 Acknowledgments

- **SymCAT-400** dataset for symptom training data
- **BRFSS 2015** dataset for lifestyle data
- **MedQuAD** for medical knowledge base
- **NIH, CDC, FDA** for authoritative medical information
- **PyTorch team** for deep learning framework
- **Google** for Gemini API

---

<div align="center">

**Made with ❤️ for better health accessibility**

![Star](https://img.shields.io/github/stars/yourusername/HealthBuddy?style=social)
![Follow](https://img.shields.io/github/followers/yourusername?style=social)

</div>
