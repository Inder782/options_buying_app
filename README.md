# Indian Intraday Options Buying App

A real-time intraday options buying application for the Indian market. Features an automated trading algorithm backend that executes trades and journals them to Supabase, with a Next.js frontend for real-time visual monitoring.

## 📋 Features

- **Automated Trading Algorithm**: Backend executes intraday options trades automatically
- **Real-time Monitoring**: Live dashboard to visualize trading activity
- **Trade Journaling**: All trades logged to Supabase database
- **WebSocket Streaming**: Live market data from Delta Exchange
- **Early Stage**: MVP with core functionality

## 🛠️ Tech Stack

- **Frontend**: Next.js 14+, React, JavaScript
- **Backend**: FastAPI, Python, WebSockets
- **Database**: Supabase (PostgreSQL)
- **Exchange**: Delta Exchange (India)
- **Node.js**: 20+
- **Python**: 3.12+

## 📦 Installation

### Prerequisites

- Node.js >= 20.9.0
- Python >= 3.12
- Conda (Miniconda)
- Supabase account and credentials

### Backend Setup

```bash
cd backend
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
pip install fastapi uvicorn websockets python-multipart supabase
```

Create a `.env` file in the backend directory:

```
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
```

### Frontend Setup

```bash
conda install -c conda-forge nodejs=20
cd frontend
npm install
```

## 🚀 Running the Application

### Terminal 1: Start FastAPI Backend

```bash
cd backend
fastapi dev main.py
```

Backend will run on: `http://localhost:8000`

### Terminal 2: Start Next.js Frontend

```bash
cd frontend
npm run dev
```

Frontend will run on: `http://localhost:3000`

## 📡 System Architecture

```
Market Data (Delta Exchange)
        ↓
WebSocket Connection
        ↓
FastAPI Backend
    ├── Trading Algorithm
    ├── Order Execution
    └── Supabase Journaling
        ↓
Next.js Frontend
    └── Real-time Dashboard
```

## 📊 Data Flow

1. **Algorithm** monitors intraday options on Indian market
2. **Executes trades** based on predefined conditions
3. **Journals trades** to Supabase with timestamps, symbols, entry/exit prices
4. **Frontend** displays live trading activity and trade history

## 🔗 WebSocket Usage

```javascript
const ws = new WebSocket("ws://localhost:8000/ws");

ws.onmessage = (event) => {
  const tradeData = JSON.parse(event.data);
  console.log("Trade update:", tradeData);
};
```

## 📝 Project Structure

```
options_buying_app/
├── backend/
│   ├── main.py
│   ├── algorithm.py
│   ├── supabase_journal.py
│   ├── env/
│   ├── .env
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   │   ├── TradeFeed.js
│   │   │   └── Dashboard.js
│   │   └── pages/
│   ├── package.json
│   └── next.config.js
└── README.md
```
