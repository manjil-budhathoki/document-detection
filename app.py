import streamlit as st
import cv2
import numpy as np
from PIL import Image
from ultralytics import YOLO

st.title("Document Detection System")

uploaded_file = st.file_uploader("Upload Image...", type=["jpg", "png"])
if uploaded_file is not None:
    # Load model
    model = YOLO('runs/detect/runs/detect/doc_detection_v1/weights/best.pt')
    
    # Process Image
    img = Image.open(uploaded_file)
    img_array = np.array(img)
    results = model.predict(img_array, conf=0.5)
    
    # Show Detection
    res_plotted = results[0].plot()
    st.image(res_plotted, caption='Detected Documents')
    
    # Show JSON
    st.write("Detection Data:")
    st.json([{"label": model.names[int(box.cls[0])], "box": box.xyxy[0].tolist()} for r in results for box in r.boxes])