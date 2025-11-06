# Weapon Detection System using YOLOv8 and Flask

Real-time weapon detection system using YOLOv8 and Flask web interface with live webcam feed.

## Features

- Real-time weapon detection (gun, knife, scissors)
- Web interface with live video feed
- Secure login system for authorized personnel
- Audio alerts on weapon detection
- Easy-to-use interface with visual alerts

## Requirements

- Python 3.9+
- OpenCV
- Flask
- Ultralytics YOLOv8
- NumPy

## Installation

1. Clone the repository:
```bash
git clone https://github.com/abhishek-dev117/weapon-detection-webcam.git
cd weapon-detection-webcam
```

2. Create and activate virtual environment:
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Flask web application:
```bash
python app.py
```

2. Open your browser and go to:
```
http://localhost:5000
```

3. Login with default credentials:
- Username: admin
- Password: admin123

## Configuration

- Edit `config.py` to change:
  - Admin credentials
  - Session settings
  - Other configuration options

## Security Notes

- Change default passwords in production
- Use HTTPS in production
- Store credentials securely
- Enable proper access controls

## License

MIT License

## Author

abhishek-dev117