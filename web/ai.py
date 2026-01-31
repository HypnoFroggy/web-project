import cv2 as cv
from ultralytics import YOLO
from moviepy import VideoFileClip
import os

def process_video(input_filename):
    model = YOLO("./web/ai/best.pt")
    cap = cv.VideoCapture(input_filename)
    fps = int(cap.get(cv.CAP_PROP_FPS))
    width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
    tmp_filename = 'media/videos/detect.mp4'
    output_filename = 'media/videos/detect1.mp4'
    fourcc = cv.VideoWriter_fourcc(*'mp4v')
    writer = cv.VideoWriter(tmp_filename, fourcc, fps, (width, height))
    while cap.isOpened():
        success, frame = cap.read()
        if success:
            results = model.track(frame, persist=True, conf=0.5, verbose=False)
            frame = results[0].plot()
            writer.write(frame)
        else:
            break
    cap.release()
    writer.release()
    video_with_audio = VideoFileClip(input_filename)
    audio = video_with_audio.audio
    target_video = VideoFileClip(tmp_filename)
    target_video = target_video.with_audio(audio)
    target_video.write_videofile(output_filename, codec='libx264')
    target_video.close()
    video_with_audio.close()
    os.remove(tmp_filename)
    os.remove(input_filename)
    os.rename(output_filename, input_filename)

