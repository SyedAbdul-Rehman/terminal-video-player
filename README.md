# Terminal Video Player

A Python-based terminal video player that converts video files into ASCII art and plays them directly in your terminal/command prompt. Watch your favorite videos in a retro, text-based format!

## Features

- 🎬 Play video files in terminal as ASCII art
- 🎨 Adjustable output width for different terminal sizes
- ⚡ Customizable playback FPS
- 🖥️ Cross-platform support (Windows, macOS, Linux)
- 📦 Simple command-line interface
- 🎯 Real-time frame conversion and display

## Demo

*A demo GIF showing the terminal video player in action would go here*

## Requirements

- Python 3.6+
- OpenCV (cv2)
- NumPy

## Installation

1. Clone this repository:
```bash
git clone https://github.com/SyedAbdul-Rehman/terminal-video-player.git
cd terminal-video-player
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python terminal_video_player.py path/to/your/video.mp4
```

### Advanced Usage

```bash
python terminal_video_player.py path/to/your/video.mp4 -w 120 -f 24
```

### Command Line Arguments

- `video_path`: Path to the video file (required)
- `-w, --width`: Width of ASCII output in characters (default: 100)
- `-f, --fps`: Frames per second for playback (default: 30)

### Examples

```bash
# Play video with default settings
python terminal_video_player.py my_video.mp4

# Play with custom width (good for smaller terminals)
python terminal_video_player.py my_video.mp4 --width 80

# Play with custom FPS (slower playback)
python terminal_video_player.py my_video.mp4 --fps 15

# Combine custom width and FPS
python terminal_video_player.py my_video.mp4 -w 150 -f 25
```

## How It Works

1. **Frame Extraction**: Uses OpenCV to read video frames
2. **Resizing**: Resizes frames to fit the specified terminal width
3. **Grayscale Conversion**: Converts colored frames to grayscale
4. **ASCII Mapping**: Maps pixel brightness to ASCII characters: ` .:-=+*#%@`
5. **Display**: Clears terminal and displays the ASCII frame
6. **Timing**: Controls playback speed using time delays

## Supported Video Formats

The player supports any video format that OpenCV can handle, including:
- MP4
- AVI
- MOV
- MKV
- WebM
- And many more!

## Tips for Best Experience

- **Terminal Size**: Use a maximized terminal window for better detail
- **Font**: Monospace fonts work best for ASCII art
- **Width Setting**: Adjust width based on your terminal size and desired detail level
- **FPS**: Lower FPS for complex videos or slower machines

## Performance Notes

- Larger width values require more processing power
- Higher FPS values need faster hardware
- Video resolution affects processing time
- For best performance, use videos with moderate resolution

## Troubleshooting

**Video not found error**: Check the file path and ensure the video file exists.

**Video won't open**: Make sure the video format is supported by OpenCV.

**Playback too fast/slow**: Adjust the FPS parameter using `-f` flag.

**ASCII output too wide/narrow**: Adjust the width parameter using `-w` flag.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Future Enhancements

- [ ] Add color support for terminals that support it
- [ ] Add audio playback synchronization
- [ ] Implement video controls (pause, resume, seek)
- [ ] Add support for live camera feed
- [ ] Create GUI version
- [ ] Add video filters and effects

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- OpenCV community for the excellent computer vision library
- ASCII art community for inspiration
- All contributors who help improve this project

---

**Note**: This is a fun project for educational and entertainment purposes. For serious video playback, please use dedicated video players.# Terminal Video Player

A Python-based terminal video player that converts video files into ASCII art and plays them directly in your terminal/command prompt. Watch your favorite videos in a retro, text-based format!

## Features

- 🎬 Play video files in terminal as ASCII art
- 🎨 Adjustable output width for different terminal sizes
- ⚡ Customizable playback FPS
- 🖥️ Cross-platform support (Windows, macOS, Linux)
- 📦 Simple command-line interface
- 🎯 Real-time frame conversion and display

## Demo

*A demo GIF showing the terminal video player in action would go here*

## Requirements

- Python 3.6+
- OpenCV (cv2)
- NumPy

## Installation

1. Clone this repository:
```bash
git clone https://github.com/SyedAbdul-Rehman/terminal-video-player.git
cd terminal-video-player
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python terminal_video_player.py path/to/your/video.mp4
```

### Advanced Usage

```bash
python terminal_video_player.py path/to/your/video.mp4 -w 120 -f 24
```

### Command Line Arguments

- `video_path`: Path to the video file (required)
- `-w, --width`: Width of ASCII output in characters (default: 100)
- `-f, --fps`: Frames per second for playback (default: 30)

### Examples

```bash
# Play video with default settings
python terminal_video_player.py my_video.mp4

# Play with custom width (good for smaller terminals)
python terminal_video_player.py my_video.mp4 --width 80

# Play with custom FPS (slower playback)
python terminal_video_player.py my_video.mp4 --fps 15

# Combine custom width and FPS
python terminal_video_player.py my_video.mp4 -w 150 -f 25
```

## How It Works

1. **Frame Extraction**: Uses OpenCV to read video frames
2. **Resizing**: Resizes frames to fit the specified terminal width
3. **Grayscale Conversion**: Converts colored frames to grayscale
4. **ASCII Mapping**: Maps pixel brightness to ASCII characters: ` .:-=+*#%@`
5. **Display**: Clears terminal and displays the ASCII frame
6. **Timing**: Controls playback speed using time delays

## Supported Video Formats

The player supports any video format that OpenCV can handle, including:
- MP4
- AVI
- MOV
- MKV
- WebM
- And many more!

## Tips for Best Experience

- **Terminal Size**: Use a maximized terminal window for better detail
- **Font**: Monospace fonts work best for ASCII art
- **Width Setting**: Adjust width based on your terminal size and desired detail level
- **FPS**: Lower FPS for complex videos or slower machines

## Performance Notes

- Larger width values require more processing power
- Higher FPS values need faster hardware
- Video resolution affects processing time
- For best performance, use videos with moderate resolution

## Troubleshooting

**Video not found error**: Check the file path and ensure the video file exists.

**Video won't open**: Make sure the video format is supported by OpenCV.

**Playback too fast/slow**: Adjust the FPS parameter using `-f` flag.

**ASCII output too wide/narrow**: Adjust the width parameter using `-w` flag.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Future Enhancements

- [ ] Add color support for terminals that support it
- [ ] Add audio playback synchronization
- [ ] Implement video controls (pause, resume, seek)
- [ ] Add support for live camera feed
- [ ] Create GUI version
- [ ] Add video filters and effects

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- OpenCV community for the excellent computer vision library
- ASCII art community for inspiration
- All contributors who help improve this project

---

**Note**: This is a fun project for educational and entertainment purposes. For serious video playback, please use dedicated video players.