import cv2
import os
import time
import numpy as np
import argparse

def convert_frame_to_ascii(frame, width=80):
    """
    Convert a frame to ASCII art using character set based on brightness
    """
    ascii_chars = " .:-=+*#%@"
    height = int(frame.shape[0] * width / frame.shape[1] / 2)
    if height <= 0:
        height = 1
    if width <= 0:
        width = 1
    resized_frame = cv2.resize(frame, (width, height))
    if len(resized_frame.shape) > 2:
        gray_frame = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2GRAY)
    else:
        gray_frame = resized_frame
    
    normalized = gray_frame / 255.0
    ascii_frame = ""
    for row in normalized:
        for pixel in row:
            index = int(pixel * (len(ascii_chars) - 1))
            ascii_frame += ascii_chars[index]
        ascii_frame += "\n"
    return ascii_frame

def play_video_in_terminal(video_path, width=80, fps=30):
    """
    Play a video in the terminal using ASCII characters
    """
    if not os.path.exists(video_path):
        print(f"Error: Video path '{video_path}' not found.")
        return

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video file '{video_path}'.")
        return

    original_fps = cap.get(cv2.CAP_PROP_FPS)
    if fps is None:
        fps = original_fps
    
    delay = 1 / fps

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        ascii_frame = convert_frame_to_ascii(frame, width)
        
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print(ascii_frame, end='')
        
        time.sleep(delay)

    cap.release()

def main():
    """Main entry point for the terminal video player."""
    parser = argparse.ArgumentParser(description="Play a video in the terminal as ASCII art.")
    parser.add_argument("video_path", help="Path to the video file.")
    parser.add_argument("-w", "--width", type=int, default=100, help="Width of the ASCII output in characters.")
    parser.add_argument("-f", "--fps", type=int, default=30, help="Frames per second for playback.")
    
    args = parser.parse_args()
    
    try:
        play_video_in_terminal(args.video_path, args.width, args.fps)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
