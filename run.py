#!/usr/bin/env python3
"""
TimeBlock - Time Management Application
Run this script to start the Flask development server.
"""

import os
from app import create_app

# Create Flask app instance
app = create_app()

if __name__ == '__main__':
    # Get configuration from environment
    debug = os.environ.get('FLASK_DEBUG', 'True').lower() == 'true'
    host = os.environ.get('FLASK_HOST', '127.0.0.1')
    port = int(os.environ.get('FLASK_PORT', 5000))
    
    print(f"Starting TimeBlock application...")
    print(f"Debug mode: {debug}")
    print(f"Server: http://{host}:{port}")
    print("Press Ctrl+C to stop the server")
    
    # Run the Flask development server
    app.run(
        host=host,
        port=port,
        debug=debug,
        threaded=True
    )