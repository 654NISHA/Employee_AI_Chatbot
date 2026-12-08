import subprocess
import sys
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    backend = None

    try:
        # Start FastAPI backend
        backend = subprocess.Popen([
            sys.executable, "-m", "uvicorn",
            "src.main:app",
            "--host", "127.0.0.1",
            "--port", "8000"
        ])

        logger.info("FastAPI backend started.")

        # Start Streamlit frontend
        subprocess.run([
            sys.executable, "-m", "streamlit",
            "run", "frontend/app.py"
        ], check=True)

    except Exception:
        logger.exception("Application startup failed.")

    finally:
        # Stop backend when Streamlit stops
        if backend and backend.poll() is None:
            backend.terminate()
            backend.wait()

        logger.info("Application stopped.")


if __name__ == "__main__":
    main()