import time

import cv2
import streamlit as st
from ultralytics import YOLO

from signal_logic import count_vehicles, green_time

DIRECTIONS = ["North", "East", "South", "West"]

st.set_page_config(page_title="Adaptive Traffic Signal", layout="wide")
st.title("Adaptive Traffic Signal with YOLOv8")


@st.cache_resource
def load_model():
    return YOLO("yolov8n.pt")


def read_frame(source):
    cap = cv2.VideoCapture(int(source) if source.isdigit() else source)
    try:
        ok, frame = cap.read()
        return frame if ok else None
    finally:
        cap.release()


st.sidebar.header("Video sources")
st.sidebar.caption("Camera index, video file path or RTSP URL for each direction.")
sources = {d: st.sidebar.text_input(d, value="0") for d in DIRECTIONS}

if st.sidebar.button("Run one signal cycle"):
    model = load_model()
    for direction in DIRECTIONS:
        st.subheader(direction)
        frame = read_frame(sources[direction])
        if frame is None:
            st.error("Could not read from this source.")
            continue

        result = model(frame, verbose=False)[0]
        count = count_vehicles(result.names[int(c)] for c in result.boxes.cls)
        seconds = green_time(count)

        st.image(result.plot(), channels="BGR", caption=f"Vehicles detected: {count}")
        timer = st.empty()
        for remaining in range(seconds, 0, -1):
            timer.info(f"Green: {remaining}s")
            time.sleep(1)
        timer.warning("Red")
