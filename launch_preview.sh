#!/bin/bash
echo "🤖 Starting AI Automation Insiders Academy Preview Server..."
echo "========================================="

# Kill any existing servers on port 3000
lsof -ti:3000 | xargs kill -9 2>/dev/null || true

# Navigate to server directory
cd "$(dirname "$0")/Local_Preview/server"

# Start Python HTTP server
echo "🌐 Starting server at http://127.0.0.1:3000"
echo "📂 Server root: $(pwd)"
echo ""
echo "🔗 Available pages:"
echo "   Main: http://127.0.0.1:3000/simple.html"
echo "   Docs: http://127.0.0.1:3000/Documentation/"
echo "   Course: http://127.0.0.1:3000/Course_Content/"
echo "   Blueprints: http://127.0.0.1:3000/Automation_Blueprints/"
echo ""
echo "Press Ctrl+C to stop server"
echo "========================================="

python3 -m http.server 3000
