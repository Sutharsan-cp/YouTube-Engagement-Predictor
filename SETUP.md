# Quick Setup Guide

## Prerequisites
- Python 3.7 or higher
- pip package manager
- YouTube Data API v3 keys (for data collection/predictions)

## Installation Steps

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/YouTube-Like-predictor.git
cd YouTube-Like-predictor
```

### 2. Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Keys (Optional)

Only needed for data collection or making predictions on new videos.

**Option A: Environment Variable**
```bash
# Windows
set YOUTUBE_API_KEYS=key1,key2,key3

# Linux/Mac
export YOUTUBE_API_KEYS=key1,key2,key3
```

**Option B: .env File**
```bash
# Copy example file
cp .env.example .env

# Edit .env and add your keys
YOUTUBE_API_KEYS=your_key1,your_key2,your_key3
```

Get API keys from [Google Cloud Console](https://console.cloud.google.com/).

## Quick Start

### Test Installation
```bash
cd model
python test_training.py
```

Expected output:
```
✅ Model training test successful!
R² Score on training data: 0.8415
```

### Train Model
```bash
cd model
python train_model.py
```

This takes ~18 minutes and creates `model-final` file.

### Make Predictions
```bash
cd model
python predict.py VIDEO_ID1 VIDEO_ID2
```

Example:
```bash
python predict.py dOyJqGtP-wU ASO_zypdnsQ
```

## Troubleshooting

### "No module named 'sklearn'"
```bash
pip install scikit-learn
```

### "No module named 'pandas'"
```bash
pip install -r requirements.txt
```

### "FileNotFoundError: data_final.csv"
The dataset is included in the repository. Ensure you're in the correct directory.

### "YOUTUBE_API_KEYS not set"
Only needed for predictions on new videos. For training with existing data, this is optional.

### Model training is slow
This is normal. Training on 347,623 videos takes ~18 minutes. Use `test_training.py` for quick validation.

## Project Structure

```
YouTube-Like-predictor/
├── data/              # Data collection scripts
├── dataset/           # Training data (included)
├── model/             # Model training & prediction
├── notebook/          # Jupyter notebooks
├── requirements.txt   # Dependencies
└── README.md         # Full documentation
```

## Next Steps

1. ✅ Test installation with `test_training.py`
2. ✅ Train model with `train_model.py`
3. ✅ Make predictions with `predict.py`
4. 📖 Read full [README.md](README.md) for details
5. 🤝 Check [CONTRIBUTING.md](CONTRIBUTING.md) to contribute

## Support

- 📖 Read the [README](README.md)
- 🐛 Report bugs via [GitHub Issues](https://github.com/yourusername/YouTube-Like-predictor/issues)
- 💬 Ask questions in [Discussions](https://github.com/yourusername/YouTube-Like-predictor/discussions)

## Quick Commands Reference

```bash
# Test
python model/test_training.py

# Train
python model/train_model.py

# Predict
python model/predict.py VIDEO_ID

# Tune hyperparameters
python model/model_grid.py

# Jupyter notebooks
jupyter notebook
```

---

**Ready to go!** Start with `python model/test_training.py` to verify everything works.
