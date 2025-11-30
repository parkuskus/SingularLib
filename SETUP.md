# Setup & Run Instructions

## Prerequisites

- Python 3.8+ installed
- Node.js and npm installed

## Step 1: Install Backend Dependencies

1. Open a terminal and navigate to the project root:

   ```bash
   cd algeo2-dilarangmenginjakrumput
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Step 2: Install Frontend Dependencies

1. Navigate to the frontend directory:

   ```bash
   cd src/frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

## Step 3: Run the Application

You need to run both backend and frontend in **separate terminal windows**.

**Terminal 1: Backend Server**

1. Navigate to backend directory:

   ```bash
   cd src/backend
   ```

2. Start the FastAPI server:

   ```bash
   uvicorn app.main:app --reload
   ```

3. Wait for the message "✅ Backend is ready!"
4. Backend will be running at: **http://localhost:8000**

**Terminal 2: Frontend Server**

1. Navigate to frontend directory:

   ```bash
   cd src/frontend
   ```

2. Start the Next.js development server:

   ```bash
   npm run dev
   ```

3. Frontend will be running at: **http://localhost:3000**

## Step 4: Access the Application

Open your browser and go to:

- **http://localhost:3000** - This is your web application

The frontend will automatically connect to the backend API.

## Quick Test

- Backend API: Visit http://localhost:8000 - You should see `{"message": "Backend OK!"}`
- Frontend: Visit http://localhost:3000 - You should see your web application

## Troubleshooting

- If backend fails to start, make sure all Python dependencies are installed
- If frontend fails to start, make sure Node.js dependencies are installed (`npm install`)
- Make sure both servers are running before accessing the frontend
- First startup might take a while as the backend loads the dataset
