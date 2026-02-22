# YouTube Like Count Predictor

A machine learning tool that predicts YouTube video like counts using Random Forest regression. Trained on a dataset of 347,623 videos across 15 categories from 2010-2017.

## Features

- Predicts video like counts based on video and channel metrics
- Random Forest model with R² score of ~0.84
- Data collection scripts for YouTube API
- Feature engineering and data processing notebooks
- Supports batch predictions

## Dataset

- **Size**: 347,623 videos
- **Time Period**: 2010-2017
- **Categories**: 15 YouTube categories
- **Features**: Video metrics, channel statistics, engagement rates

## Model Performance

- **Algorithm**: Random Forest Regressor
- **Parameters**: 200 estimators, max_depth=25
- **Training Time**: ~18 minutes
- **R² Score**: 0.84

### Feature Importance
1. Dislike Count (51.3%)
2. Comment Count (27.4%)
3. Views per Video Age (7.5%)
4. View Count (7.2%)
5. Subscriber/Video Ratio (6.6%)

## Installation

### Prerequisites
- Python 3.7+
- pip

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/YouTube-Like-predictor.git
cd YouTube-Like-predictor
```

2. **Create virtual environment (recommended)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up API keys (for data collection/predictions)**

Create a `.env` file in the project root:
```
YOUTUBE_API_KEYS=your_key1,your_key2,your_key3
```

Or set environment variable:
```bash
# Windows
set YOUTUBE_API_KEYS=your_key1,your_key2,your_key3

# Linux/Mac
export YOUTUBE_API_KEYS=your_key1,your_key2,your_key3
```

Get YouTube API keys from [Google Cloud Console](https://console.cloud.google.com/).

## Usage

### Quick Test

Test the model with a small dataset:
```bash
cd model
python test_training.py
```

### Train Model

Train on the full dataset (takes ~18 minutes):
```bash
cd model
python train_model.py
```

This creates a `model-final` file containing the trained model.

### Make Predictions

Predict like counts for YouTube videos:
```bash
cd model
python predict.py VIDEO_ID1 VIDEO_ID2 VIDEO_ID3
```

Example:
```bash
python predict.py dOyJqGtP-wU ASO_zypdnsQ wEduiMyl0ko
```

**Note**: Maximum 40 video IDs per run.

Output includes:
- Original like count
- Predicted like count
- Difference (+/-)
- Error rate (%)
- R² score

### Hyperparameter Tuning

Find optimal model parameters:
```bash
cd model
python model_grid.py
```

## Project Structure

```
YouTube-Like-predictor/
├── data/                      # Data collection scripts
│   ├── get_IDS.py            # Extract video IDs by category
│   ├── scrape_video.py       # Collect video metadata
│   ├── scrape_channel.py     # Collect channel data
│   └── scrape_social.py      # Scrape social links
│
├── dataset/                   # Data files
│   ├── data.csv              # Raw collected data
│   └── data_final.csv        # Processed data for training
│
├── model/                     # Model scripts
│   ├── train_model.py        # Train the model
│   ├── predict.py            # Make predictions
│   ├── model_grid.py         # Hyperparameter tuning
│   └── test_training.py      # Quick validation
│
├── notebook/                  # Jupyter notebooks
│   ├── DataProcessing.ipynb         # Data cleaning
│   └── FeatureEngineering.ipynb     # Feature creation
│
├── requirements.txt           # Python dependencies
├── .gitignore                # Git ignore rules
└── README.md                 # This file
```

## Data Collection

### 1. Collect Video IDs
```bash
cd data
python get_IDS.py
```
Extracts ~22,000-24,000 video IDs per category.

### 2. Scrape Video Data
```bash
python scrape_video.py
```
Collects video metadata using YouTube API.

### 3. Scrape Channel Data
```bash
python scrape_channel.py
```
Gathers channel statistics for all videos.

### 4. Scrape Social Links (Optional)
```bash
python scrape_social.py
```
Extracts social media links from channel pages.

## Features Used

The model uses 5 key features:

1. **viewCount** - Total video views
2. **commentCount** - Number of comments
3. **dislikeCount** - Number of dislikes
4. **viewCount/video_month_old** - Views normalized by video age
5. **subscriberCount/videoCount** - Channel engagement metric

## Data Processing

Data processing is done in Jupyter notebooks:

1. **DataProcessing.ipynb** - Data cleaning, encoding, merging
2. **FeatureEngineering.ipynb** - Derived feature creation

To run notebooks:
```bash
jupyter notebook
```

## Model Details

### Training Process
1. Load processed data from `dataset/data_final.csv`
2. Select 5 key features
3. Train Random Forest with 200 trees
4. Train for 2 epochs (data concatenated)
5. Save model to pickle file

### Prediction Process
1. Fetch video data from YouTube API
2. Fetch channel data
3. Calculate derived features
4. Load trained model
5. Generate predictions

## API Rate Limits

YouTube API has quota limits:
- 10,000 units per day (default)
- Search: 100 units per request
- Video details: 1 unit per request

Use multiple API keys to increase limits.

## Troubleshooting

### Import Errors
```bash
pip install -r requirements.txt
```

### API Key Errors
Ensure `YOUTUBE_API_KEYS` environment variable is set with valid keys.

### Model File Not Found
Train the model first:
```bash
cd model
python train_model.py
```

### Data File Not Found
The dataset is included in the repository. If missing, run data collection scripts.

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Citation

If you use this project in your research, please cite:

```
@misc{youtube-like-predictor,
  author = {Your Name},
  title = {YouTube Like Count Predictor},
  year = {2024},
  publisher = {GitHub},
  url = {https://github.com/yourusername/YouTube-Like-predictor}
}
```

## Acknowledgments

- YouTube Data API v3
- scikit-learn library
- pandas and numpy communities

## Future Improvements

- [ ] Add more recent data (2018-2024)
- [ ] Include more features (tags, description length, etc.)
- [ ] Try other algorithms (XGBoost, Neural Networks)
- [ ] Create web interface for predictions
- [ ] Add real-time prediction API
- [ ] Implement cross-validation
- [ ] Add model versioning
- [ ] Create Docker container

## Contact

For questions or issues, please open an issue on GitHub.

---

**Note**: This project is for educational purposes. Respect YouTube's Terms of Service and API usage policies.
