#!/usr/bin/env python3
"""
AI Automation Insiders Academy - Local Preview Server
A simple HTTP server to preview the complete AI Automation Insiders Academy project locally.
"""

import http.server
import socketserver
import webbrowser
import os
import sys
from pathlib import Path

class InsidersHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler for AI Automation Insiders Academy preview server."""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(Path(__file__).parent), **kwargs)
    
    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def log_message(self, format, *args):
        # Custom logging format
        print(f"🚀 AI Automation Insiders Server: {format % args}")

def main():
    """Start the AI Automation Insiders Academy preview server."""
    PORT = 8080
    
    print("🤖 AI Automation Insiders Academy - Local Preview Server")
    print("=" * 60)
    
    # Check if we're in the right directory
    server_dir = Path(__file__).parent
    index_file = server_dir / "index.html"
    
    if not index_file.exists():
        print("❌ Error: index.html not found!")
        print(f"   Make sure you're running this from: {server_dir}")
        sys.exit(1)
    
    # Start the server
    try:
        with socketserver.TCPServer(("", PORT), InsidersHTTPRequestHandler) as httpd:
            print(f"✅ Server starting on http://localhost:{PORT}")
            print("\n🎯 What you'll see:")
            print("   • Complete AI Automation Insiders Academy overview")
            print("   • Skool community structure")
            print("   • Full curriculum breakdown")
            print("   • Content conversion pipeline")
            print("   • Launch strategy and messaging")
            print("\n📱 Interactive Features:")
            print("   • Click navigation links to jump to sections")
            print("   • Hover over cards for enhanced details")
            print("   • Click action buttons for setup guides")
            print("   • Timeline items animate as you scroll")
            
            print(f"\n🌐 Opening browser to http://localhost:{PORT}...")
            
            # Open browser automatically
            try:
                webbrowser.open(f"http://localhost:{PORT}")
            except:
                print("   (Couldn't auto-open browser - please visit manually)")
            
            print("\n⏹️  Press Ctrl+C to stop the server")
            print("=" * 60)
            
            # Serve forever
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n\n👋 AI Automation Insiders Server stopped. Thanks for previewing!")
        print("   Ready to build your AI automation empire? 🚀")
    except OSError as e:
        if e.errno == 48:  # Port already in use
            print(f"❌ Error: Port {PORT} is already in use!")
            print("   Try a different port or stop the other server.")
            
            # Try alternative ports
            for alt_port in [8081, 8082, 8083, 3000, 5000]:
                try:
                    with socketserver.TCPServer(("", alt_port), InsidersHTTPRequestHandler) as httpd:
                        print(f"✅ Using alternative port {alt_port}")
                        webbrowser.open(f"http://localhost:{alt_port}")
                        httpd.serve_forever()
                    break
                except OSError:
                    continue
            else:
                print("❌ No available ports found. Please stop other servers and try again.")
        else:
            print(f"❌ Server error: {e}")

if __name__ == "__main__":
    main()