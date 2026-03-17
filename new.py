import os
import shutil
from pathlib import Path

# DESTROY everything first
shutil.rmtree('datasets', ignore_errors=True)

# Create CORRECT structure
os.makedirs('datasets/images/train', exist_ok=True)
os.makedirs('datasets/images/val', exist_ok=True) 
os.makedirs('datasets/labels/train', exist_ok=True)
os.makedirs('datasets/labels/val', exist_ok=True)

print("✅ Structure created correctly")
print("📁 Expected paths:")
print("  ✓ datasets/images/train/")
print("  ✓ datasets/images/val/")
print("  ✓ datasets/labels/train/") 
print("  ✓ datasets/labels/val/")
