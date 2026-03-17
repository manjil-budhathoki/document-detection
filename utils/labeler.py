import os
from pathlib import Path
import shutil

def batch_generate_demat_labels(image_dir='not_id', template='notid.txt'):
    """Generate 159 identical labels from 1 template"""
    
    # Read template once
    with open(template, 'r') as f:
        template_content = f.read()
    
    # Find all demat images
    images = list(Path(image_dir).glob('*.jpg')) + list(Path(image_dir).glob('*.png'))
    print(f"Found {len(images)} demat images")
    
    # Generate label for each
    for img_path in images:
        label_path = img_path.with_suffix('.txt')
        
        # Write exact same labels (class=1 for demat)
        with open(label_path, 'w') as f:
            f.write(template_content)
        
        print(f"✅ Created {label_path.name}")
    
    print(f"🎉 Generated {len(images)} demat labels from 1 template!")

# Run it
batch_generate_demat_labels('not_id')
