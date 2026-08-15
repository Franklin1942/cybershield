# Cyber Shield AI - Smart Threat Detection for Students

An AI-powered cybersecurity system that helps students and small website owners detect suspicious activity in real time.

## Features

- Real-time monitoring of web traffic
- Anomaly detection using machine learning
- Risk assessment (Low/Medium/High)
- Alert system for suspicious activities
- Interactive dashboard with live logs and visualizations

## Tech Stack

- **Frontend**: React, Material-UI, Chart.js
- **Backend**: FastAPI, WebSockets
- **ML**: Scikit-learn (Isolation Forest)
- **Data Simulation**: Custom data simulator for demo purposes

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 16+
- npm or yarn

### Project Structure

```
backend/
  main.py                      # uvicorn entrypoint
  requirements.txt
  .env.example
  app/
    main.py                    # FastAPI app: /api/health, /api/logs, /api/stats, /ws
    models/anomaly_detector.py # Isolation Forest anomaly scoring
    services/data_simulator.py # Simulated traffic generator
    services/firebase_services.py # Optional Firestore persistence
frontend/
  public/index.html
  src/{index.js,App.js,theme.js}
  package.json
```

### Backend Setup

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows
   .\venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables (optional):**
   ```bash
   cp .env.example .env
   ```

5. **Run the backend server:**
   ```bash
   python main.py
   ```
   The server runs at `http://127.0.0.1:8000` (interactive API docs at `/docs`)
   and streams simulated activity over the WebSocket at `ws://127.0.0.1:8000/ws`.

### Firebase (optional)

Firestore persistence is disabled unless credentials are provided. To enable it,
set `FIREBASE_CREDENTIALS_JSON` to the contents of a service account key, or put
the key file at `backend/firebase-credentials.json`. Never commit that file.

### Frontend Setup

1. **Navigate to the frontend directory:**
   ```bash
   cd ../frontend
   ```

2. **Install the required dependencies:**
   ```bash
   npm install
   ```

3. **Configure the backend URL (optional):**
   ```bash
   cp .env.example .env.local   # defaults to ws://localhost:8000/ws
   ```

4. **Run the frontend development server:**
   ```bash
   npm start
   ```
   The application will open automatically in your browser at `http://localhost:3000`.