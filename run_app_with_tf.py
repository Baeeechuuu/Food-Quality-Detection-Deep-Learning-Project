"""
Script untuk menjalankan app.py dengan TensorFlow yang diinstall di C:\\tf
"""
import sys
import os

# Set encoding untuk console Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# Tambahkan path ke TensorFlow
sys.path.insert(0, r'C:\tf')

# Set environment variables
os.environ['PYTHONPATH'] = r'C:\tf' + os.pathsep + os.environ.get('PYTHONPATH', '')

# Import dan jalankan app
if __name__ == '__main__':
    # Test import TensorFlow
    try:
        import tensorflow as tf
        print(f"[OK] TensorFlow loaded successfully: {tf.__version__}")
    except ImportError as e:
        print(f"[ERROR] Failed to import TensorFlow: {e}")
        sys.exit(1)
    
    # Import app dan jalankan
    print("\nStarting Flask application...\n")
    
    # Import app module
    import app as flask_app

