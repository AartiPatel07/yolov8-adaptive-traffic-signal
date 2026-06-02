
import cv2
import time
import streamlit as st
from ultralytics import YOLO
from PIL import Image

# Load YOLOv8 model
model = YOLO("yolov8n.pt")
vehicle_classes = ['car', 'bus', 'truck', 'motorbike']

# Streamlit config
st.set_page_config(page_title="Smart Traffic Signal", layout="wide")
st.title(" Smart Traffic Signal Controller with YOLOv8")
st.markdown("---")

# Directions with camera index (change to same if you have only one camera)
directions = {
    "North": 0,
    "East": 0,
    "South": 0,
    "West": 0
}

# Signal timing logic
def calculate_signal_time(vehicle_count, min_time=5, max_time=50):
    return min(max(min_time, vehicle_count * 2), max_time)

# UI placeholders
placeholders = {}
for direction in directions:
    with st.container():
        st.subheader(f"Direction: {direction}")
        placeholders[direction] = {
            "image": st.empty(),
            "count": st.empty(),
            "timer": st.empty()
        }

# Function to process a direction
def process_direction(direction, cam_source):
    cap = cv2.VideoCapture(cam_source)
    time.sleep(1)  # allow camera to warm up
    ret, frame = cap.read()
    cap.release()

    if not ret:
        placeholders[direction]["count"].error(" Camera read error.")
        return

    results = model(frame)[0]
    vehicle_count = sum(1 for cls in results.boxes.cls if model.names[int(cls)] in vehicle_classes)
    green_time = calculate_signal_time(vehicle_count)

    annotated_frame = results.plot()
    annotated_pil = Image.fromarray(annotated_frame)

    # Update UI
    placeholders[direction]["image"].image(annotated_pil, caption=f"{direction} Camera View")
    placeholders[direction]["count"].success(f"Vehicles Detected: {vehicle_count}")
    
    # Green signal timer countdown
    for i in range(green_time, 0, -1):
        placeholders[direction]["timer"].info(f" Green Signal for {i} seconds")
        time.sleep(1)

    placeholders[direction]["timer"].info(" Red Signal")

#  Main Loop (Auto Refresh via Streamlit)
while True:
    for direction, cam_source in directions.items():
        process_direction(direction, cam_source)
    st.rerun()  # Streamlit auto-refresh to repeat cycle

