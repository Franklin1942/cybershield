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

- Python 3.8+
- Node.js 16+
- npm or yarn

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

4. **Run the backend server:**
   ```bash
   python main.py
   ```
   The server will be running at `http://127.0.0.1:8000`.

### Frontend Setup

1. **Navigate to the frontend directory:**
   ```bash
   cd ../frontend
   ```

2. **Install the required dependencies:**
   ```bash
   npm install
   ```

3. **Run the frontend development server:**
   ```bash
   npm start
   ```
   The application will open automatically in your browser at `http://localhost:3000`.