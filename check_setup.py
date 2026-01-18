"""
Setup Checker - Verify all components are ready
"""
import os
import sys
from pathlib import Path

def print_header(text):
    print("\n" + "="*60)
    print(text)
    print("="*60)

def check_item(item_name, condition, message=""):
    status = "✓" if condition else "✗"
    color = "\033[92m" if condition else "\033[91m"  # Green or Red
    reset = "\033[0m"
    print(f"{color}{status}{reset} {item_name}")
    if message and not condition:
        print(f"  → {message}")
    return condition

def main():
    print_header("SETUP VERIFICATION - AI FOOD QUALITY DETECTION")
    
    all_checks = []
    
    # Check Python version
    print("\n📌 Python Environment:")
    python_version = sys.version_info
    all_checks.append(
        check_item(
            f"Python Version: {python_version.major}.{python_version.minor}.{python_version.micro}",
            python_version >= (3, 8),
            "Required: Python 3.8 or higher"
        )
    )
    
    # Check required packages
    print("\n📦 Required Packages:")
    packages = {
        'flask': 'Flask',
        'tensorflow': 'TensorFlow',
        'numpy': 'NumPy',
        'PIL': 'Pillow',
        'sklearn': 'scikit-learn'
    }
    
    for package, display_name in packages.items():
        try:
            __import__(package)
            all_checks.append(check_item(display_name, True))
        except ImportError:
            all_checks.append(
                check_item(
                    display_name,
                    False,
                    f"Install: pip install {package if package != 'PIL' else 'Pillow'}"
                )
            )
    
    # Check project structure
    print("\n📁 Project Structure:")
    required_files = {
        'app.py': 'Flask application',
        'food_quality_detection.py': 'Training script',
        'requirements.txt': 'Dependencies file',
        'templates/index.html': 'Web interface',
        'static/js/script.js': 'JavaScript file',
    }
    
    for file_path, description in required_files.items():
        exists = Path(file_path).exists()
        all_checks.append(
            check_item(
                f"{file_path} ({description})",
                exists,
                "File missing"
            )
        )
    
    # Check dataset
    print("\n📊 Dataset:")
    dataset_dir = Path("dataset_food_quality/train")
    dataset_exists = dataset_dir.exists()
    all_checks.append(
        check_item(
            "Dataset directory (dataset_food_quality/train/)",
            dataset_exists,
            "Dataset folder not found - required for training"
        )
    )
    
    if dataset_exists:
        subdirs = [d for d in dataset_dir.iterdir() if d.is_dir()]
        all_checks.append(
            check_item(
                f"Dataset subdirectories ({len(subdirs)} found)",
                len(subdirs) > 0,
                "No class folders found in dataset"
            )
        )
    
    # Check model files
    print("\n🤖 Model Files:")
    model_checkpoint = Path("vit_checkpoints/vit_food_quality.h5")
    model_exists = model_checkpoint.exists()
    
    if model_exists:
        size_mb = model_checkpoint.stat().st_size / (1024 * 1024)
        all_checks.append(
            check_item(
                f"Model checkpoint ({size_mb:.1f} MB)",
                True
            )
        )
    else:
        all_checks.append(
            check_item(
                "Model checkpoint (vit_checkpoints/vit_food_quality.h5)",
                False,
                "Train model first: python food_quality_detection.py"
            )
        )
    
    model_assets_dir = Path("model_assets")
    assets_exist = model_assets_dir.exists()
    
    if assets_exist:
        required_assets = ['class_info.pkl', 'model_config.pkl', 'preprocess_params.pkl']
        assets_found = [asset for asset in required_assets if (model_assets_dir / asset).exists()]
        all_checks.append(
            check_item(
                f"Model assets ({len(assets_found)}/{len(required_assets)})",
                len(assets_found) == len(required_assets),
                "Some asset files missing"
            )
        )
    else:
        all_checks.append(
            check_item(
                "Model assets directory",
                False,
                "Train model first: python food_quality_detection.py"
            )
        )
    
    # Summary
    print_header("SUMMARY")
    passed = sum(all_checks)
    total = len(all_checks)
    percentage = (passed / total) * 100
    
    print(f"\nPassed: {passed}/{total} ({percentage:.1f}%)")
    
    if percentage == 100:
        print("\n🎉 All checks passed! You're ready to run the application!")
        print("\nTo start the Flask server, run:")
        print("  python app.py")
    elif model_exists:
        print("\n✅ Model is trained and ready!")
        print("\nTo start the Flask server, run:")
        print("  python app.py")
    else:
        print("\n⚠️ Setup incomplete!")
        print("\nNext steps:")
        if not all([packages]):
            print("  1. Install dependencies: pip install -r requirements.txt")
        if not model_exists:
            print("  2. Train the model: python food_quality_detection.py")
            print("     (This will take 1-3 hours)")
        print("  3. Run the application: python app.py")
    
    print("\n" + "="*60 + "\n")
    
    return percentage == 100

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Error during setup check: {e}\n")
        sys.exit(1)

