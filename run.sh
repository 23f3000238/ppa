#!/bin/bash
# Quick start script for Placement Portal

echo "================================================"
echo "  Placement Portal Application - Quick Start"
echo "================================================"

# Start backend
echo ""
echo "Starting backend server..."
cd backend
if [ ! -f "placement_portal.db" ]; then
    echo "Initializing database..."
    python init_db.py
fi
python app.py &
BACKEND_PID=$!
echo "Backend started (PID: $BACKEND_PID) on http://localhost:5000"

# Start frontend
echo ""
echo "Starting frontend..."
cd ../frontend
if [ ! -d "node_modules" ]; then
    echo "Installing dependencies..."
    npm install
fi
npm run dev &
FRONTEND_PID=$!
echo "Frontend started (PID: $FRONTEND_PID) on http://localhost:5173"

echo ""
echo "================================================"
echo "  Application is running!"
echo "  Frontend: http://localhost:5173"
echo "  Backend:  http://localhost:5000"
echo ""
echo "  Admin login:"
echo "    Email:    admin@placement.edu"
echo "    Password: Admin@123"
echo "================================================"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
