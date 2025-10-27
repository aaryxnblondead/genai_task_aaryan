#!/bin/bash

echo "🚀 Interview Prep Agent Deployment Script"
echo "=========================================="

# Check if Vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI not found. Installing..."
    npm install -g vercel
fi

# Check if .env exists and has API key
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Please create it with your GOOGLE_API_KEY"
    echo "Example: GOOGLE_API_KEY=your-key-here"
    exit 1
fi

echo "📦 Installing dependencies..."
pip install -r requirements.txt

echo "🔧 Setting up Vercel project..."
vercel --prod

echo "✅ Deployment complete!"
echo "🌐 Your app should be live at the URL shown above"