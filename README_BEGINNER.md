# QuantumFlow Toolkit - Beginner's Guide

This guide will help you run the QuantumFlow Toolkit step-by-step.

## 1. Prerequisites
Ensure you have the following installed on your computer:
- **Python** (version 3.9 or higher)
- **Node.js** (for the frontend)
- **Rust** (for the backend)

## 2. Initial Setup
Run these commands in your terminal **one by one** to verify everything is installed:

```bash
python --version
node --version
cargo --version
```

## 3. Install Dependencies
You need to install libraries for both the backend (Python) and frontend (React).

1. **Backend:**
   Open a terminal in the project root folder (`QuantumFlow-Toolkit`) and run:
   ```bash
   pip install -r backend/python/requirements.txt
   ```
   *Note: If you get errors, ensure your `pip` is updated (`python -m pip install --upgrade pip`).*

2. **Frontend:**
   Navigate to the frontend folder and install:
   ```bash
   cd frontend
   npm install
   ```

## 4. Running the Application
You need **two** terminal windows open to run the project.

### Terminal 1: Start the Backend Server
1. Open a new terminal in the `QuantumFlow-Toolkit` folder.
2. Run this command:
   ```bash
   uvicorn backend.python.api:app --reload --port 8000
   ```
   *You should see "Uvicorn running on http://127.0.0.1:8000".*

### Terminal 2: Start the Frontend Dashboard
1. Open a new terminal in the `QuantumFlow-Toolkit/frontend` folder.
2. Run:
   ```bash
   npm start
   ```
3. Your browser should automatically open to `http://localhost:3000`.

## 5. Using the Toolkit
1. **View Dashboard:** Go to `http://localhost:3000`. You will see "No workflows found" initially.
2. **Create/Run a Workflow:**
   Open a **third** terminal in the `QuantumFlow-Toolkit` folder and run this command:
   ```bash
   # Linux/Mac
   export PYTHONPATH=$PYTHONPATH:.
   # Windows (PowerShell)
   $env:PYTHONPATH='.'
   
   python backend/python/cli.py run-workflow --id 1
   ```
3. **Refresh Dashboard:** Go back to your browser and refresh the page. You should now see metrics appearing under "Performance Metrics".

## Troubleshooting
- **"ModuleNotFoundError":** Make sure you run commands from the root `QuantumFlow-Toolkit` folder and set `PYTHONPATH` as shown above.
- **"Failed to fetch data":** Ensure the backend server (Terminal 1) is running.
- **Status "Pending":** Workflows update to "Completed" after finishing. If it stays pending, refresh the page.
