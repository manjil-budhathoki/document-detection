# perfect_dataset.py - Copy, paste, RUN → Training works instantly
import os
import shutil
import random
from pathlib import Path

def create_perfect_dataset():
    """NUKES everything + builds PERFECT YOLO structure"""
    
    # === 1. TOTAL DESTRUCTION ===
    print("💥 NUKING old datasets...")
    shutil.rmtree('datasets', ignore_errors=True)
    
    # === 2. PERFECT FOLDER STRUCTURE ===
    os.makedirs('datasets/images/train', exist_ok=True)
    os.makedirs('datasets/images/val', exist_ok=True)
    os.makedirs('datasets/labels/train', exist_ok=True)
    os.makedirs('datasets/labels/val', exist_ok=True)
    
    # === 3. COLLECT ALL FILES ===
    all_data = []
    
    for folder_name in ['citizenship', 'demat', 'not_id']:
        folder = Path(folder_name)
        if not folder.exists():
            print(f"⚠️  {folder_name}/ not found - skipping")
            continue
            
        images = list(folder.glob('*.jpg')) + list(folder.glob('*.png'))
        for img in images:
            all_data.append({
                'img_path': img,
                'label_path': img.with_suffix('.txt'),
                'source': folder_name
            })
    
    print(f"📊 Found {len(all_data)} image-label pairs")
    
    # === 4. SHUFFLE + SPLIT 90/10 ===
    random.shuffle(all_data)
    split = int(len(all_data) * 0.9)
    
    # === 5. COPY TO TRAIN/VAL ===
    for i, split_name in enumerate(['train', 'val']):
        split_data = all_data[i*split:(i+1)*split]
        
        for data in split_data:
            img_name = data['img_path'].name
            label_name = data['img_path'].with_suffix('.txt').name
            
            # Copy image
            shutil.copy2(data['img_path'], f'datasets/images/{split_name}/{img_name}')
            
            # Handle label (create empty for not_id)
            label_path = data['label_path']
            target_label = f'datasets/labels/{split_name}/{label_name}'
            
            if label_path.exists():
                shutil.copy2(label_path, target_label)
            else:
                Path(target_label).touch()  # Empty file
        
        print(f"✅ {split_name}: {len(split_data)} files")
    
    # === 6. PERFECT data.yaml ===
    Path('datasets/data.yaml').write_text('''train: ./datasets/images/train
val: ./datasets/images/val

nc: 7
names: 
  0: CitizenshipID
  1: Photo
  2: Fingerprint
  3: Demat
  4: demat_header
  5: demat_table
  6: Not_Citizenship
''')
    
    print("\n🎉" + "="*50)
    print("✅ DATASET READY! Structure:")
    print("datasets/")
    print("├── images/train/    ✓")
    print("├── images/val/      ✓") 
    print("├── labels/train/    ✓")
    print("├── labels/val/      ✓")
    print("└── data.yaml        ✓")
    print("="*50)
    print("🚀 NOW RUN TRAINING:")
    print("python train.py")
    print("="*50)

if __name__ == '__main__':
    create_perfect_dataset()
