
"""
Gunicorn configuration for AI Ops Control Center.

This file contains production WSGI server settings.
Environment variables can override selected defaults.
"""

import os


# ---------------------------------------------------------------------
# Server Socket
# ---------------------------------------------------------------------

bind = f"0.0.0.0:{os.environ.get('PORT', '8000')}"


# ---------------------------------------------------------------------
# Worker Processes
# ---------------------------------------------------------------------

workers = int(os.environ.get("WEB_CONCURRENCY", "2"))

worker_class = "sync"


# ---------------------------------------------------------------------
# Request Handling
# ---------------------------------------------------------------------

timeout = 60

graceful_timeout = 30

keepalive = 5


# ---------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------

accesslog = "-"

errorlog = "-"

loglevel = os.environ.get("GUNICORN_LOG_LEVEL", "info")

capture_output = True
