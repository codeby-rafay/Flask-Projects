# Heart Rate Monitoring API

A Flask-based REST API for tracking and storing heart rate data in real-time using Firebase Firestore.

## Overview

This application provides a backend service for recording heart rate measurements (BPM - Beats Per Minute) from wearable devices or health monitoring applications. The data is securely stored in Firebase Firestore, allowing users to maintain a historical record of their heart rate readings with timestamps.

## Features

- **Add Heart Rate Records**: Accept BPM data from clients and store with automatic timestamps
- **Firebase Integration**: Secure data storage using Firebase Firestore
- **Cross-Origin Support**: CORS enabled for web and mobile frontends
- **Health Check Endpoint**: Monitor API availability
- **Cloud-Ready**: Configured for deployment on Koyeb or similar cloud platforms
- **RESTful API**: Simple JSON-based communication protocol

## Prerequisites

- Python 3.7 or higher
- Firebase project with Firestore database
- Service account credentials (JSON key file)

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Heart-Rate-Monitoring
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   ```

   **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

### Firebase Setup

1. Create a Firebase project at [Firebase Console](https://console.firebase.google.com/)
2. Create a Firestore database
3. Generate a service account key:
   - Go to Project Settings → Service Accounts
   - Click "Generate New Private Key"
   - Download the JSON file

### Environment Variables

Set the `SA_JSON` environment variable with your Firebase service account JSON:

**On Windows (PowerShell)**:
```powershell
$env:SA_JSON = (Get-Content "path/to/serviceAccountKey.json" -Raw)
```

**On macOS/Linux (bash)**:
```bash
export SA_JSON=$(cat path/to/serviceAccountKey.json)
```

**On Koyeb (via environment variables panel)**:
Add `SA_JSON` as an environment variable in your deployment settings.

## Usage

### Running Locally

```bash
python app.py
```

The API will start on `http://0.0.0.0:8000`

### API Endpoints

#### 1. Add Heart Rate Record
- **Endpoint**: `POST /add_bpm`
- **Description**: Record a new heart rate measurement
- **Request Body**:
  ```json
  {
    "uid": "user_unique_id",
    "bpm": 72
  }
  ```
- **Success Response** (200):
  ```json
  {
    "message": "BPM 72 saved for user user_unique_id"
  }
  ```
- **Error Response** (400):
  ```json
  {
    "error": "uid and bpm required"
  }
  ```
- **Error Response** (500):
  ```json
  {
    "error": "error message details"
  }
  ```

#### 2. Health Check
- **Endpoint**: `GET /health`
- **Description**: Check if the API is running
- **Response** (200):
  ```
  ok
  ```

### Example Usage

**Using cURL**:
```bash
curl -X POST http://localhost:8000/add_bpm \
  -H "Content-Type: application/json" \
  -d '{"uid": "user123", "bpm": 75}'
```

**Using Python**:
```python
import requests

url = "http://localhost:8000/add_bpm"
data = {"uid": "user123", "bpm": 75}
response = requests.post(url, json=data)
print(response.json())
```

**Using JavaScript/React Native**:
```javascript
fetch('http://localhost:8000/add_bpm', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    uid: 'user123',
    bpm: 75
  })
})
.then(res => res.json())
.then(data => console.log(data))
.catch(err => console.error(err));
```

## Database Structure

Heart rate data is stored in Firebase Firestore with the following structure:

```
users/
├── {uid}/
│   └── heart_rate_records/
│       ├── {recordId1}/
│       │   ├── bpm: 72
│       │   └── timestamp: 2024-01-15T10:30:00Z
│       ├── {recordId2}/
│       │   ├── bpm: 75
│       │   └── timestamp: 2024-01-15T10:35:00Z
│       └── ...
└── ...
```

## Deployment

### Deploy to Koyeb

1. Push your code to a Git repository (GitHub, GitLab, etc.)
2. Log in to [Koyeb Console](https://console.koyeb.com/)
3. Create a new service:
   - Select "Dockerfile" or "Code from Git"
   - Connect your repository
   - Set the build command: `pip install -r requirements.txt`
   - Set the run command: `python app.py`
4. Add environment variables:
   - `SA_JSON`: Your Firebase service account JSON
5. Deploy!

### Deploy to Other Platforms

The application includes a `Procfile` for deployment to Heroku or similar platforms:
```
web: python app.py
```

## Technologies Used

- **Flask** (3.0.3): Python web framework
- **Firebase Admin SDK** (6.0.1): Firebase integration
- **Flask-CORS** (1.x): Cross-Origin Resource Sharing support
- **Requests** (2.31.0): HTTP library

## Project Structure

```
Heart-Rate-Monitoring/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── Procfile           # Deployment configuration
└── README.md          # This file
```

## Error Handling

The API handles the following scenarios:

| Error | HTTP Code | Cause |
|-------|-----------|-------|
| Missing `uid` or `bpm` | 400 | Invalid request payload |
| Firebase not initialized | 500 | Missing `SA_JSON` environment variable |
| Database error | 500 | Firestore connection/write failure |

## Security Considerations

- **Environment Variables**: Never commit service account keys to version control
- **CORS**: Currently enabled for all origins; restrict in production: `CORS(app, resources={r"/*": {"origins": ["your-domain.com"]}})`
- **Input Validation**: Add additional validation for BPM ranges (typically 30-200)
- **Authentication**: Consider adding JWT or API key authentication

## Future Enhancements

- GET endpoint to retrieve heart rate history
- Data analytics and statistics (average, max, min BPM)
- User authentication and authorization
- Real-time notifications for abnormal heart rates
- Data export functionality (CSV, PDF)
- WebSocket support for live data streaming

## Support

For issues or questions, please create an issue in the repository or contact the development team.

## License

This project is open source and available under the MIT License.

## Author

Rafay Ali

---

**Purpose**: This is a module of my FYP Project.

**Happy Coding!**
