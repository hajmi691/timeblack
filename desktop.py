#!/usr/bin/env python3
"""
TimeBlock Desktop Application
Run this script to start the application in a desktop window using pywebview.
"""

import os
import sys
import threading
import time
import socket
from contextlib import closing

try:
    import webview
    WEBVIEW_AVAILABLE = True
except ImportError:
    WEBVIEW_AVAILABLE = False

from app import create_app


def find_free_port():
    """Find a free port to run the Flask server."""
    with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:
        s.bind(('', 0))
        s.listen(1)
        port = s.getsockname()[1]
    return port


def start_flask_server(port=5000):
    """Start Flask server in a separate thread."""
    try:
        app = create_app()
        
        # Run Flask server without debug mode for desktop app
        app.run(
            host='127.0.0.1',
            port=port,
            debug=False,
            use_reloader=False,
            threaded=True
        )
    except Exception as e:
        print(f"Error starting Flask server: {e}")
        sys.exit(1)


def main():
    """Main function to start the desktop application."""
    print("Starting TimeBlock Desktop Application...")
    
    # Check if pywebview is available
    if not WEBVIEW_AVAILABLE:
        print("Error: pywebview is not installed.")
        print("Please install it with: pip install pywebview")
        print("Falling back to web browser mode...")
        print("Please open your browser and go to: http://127.0.0.1:5000")
        
        # Start Flask server directly
        app = create_app()
        app.run(host='127.0.0.1', port=5000, debug=False)
        return
    
    # Find a free port
    port = find_free_port()
    
    # Start Flask server in background thread
    flask_thread = threading.Thread(target=start_flask_server, args=(port,), daemon=True)
    flask_thread.start()
    
    # Wait a moment for Flask to start
    time.sleep(3)
    
    # Create desktop window
    try:
        window = webview.create_window(
            title='TimeBlock - إدارة الوقت',
            url=f'http://127.0.0.1:{port}',
            width=1200,
            height=800,
            min_size=(800, 600),
            resizable=True,
            shadow=True,
            on_top=False
        )
        
        # Start the webview
        webview.start(debug=False)
        
    except Exception as e:
        print(f"Error starting desktop window: {e}")
        print(f"Please open your browser and go to: http://127.0.0.1:{port}")
        
        # Keep the Flask server running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nShutting down TimeBlock Desktop Application...")
            sys.exit(0)


if __name__ == '__main__':
    main()