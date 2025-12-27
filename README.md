🎨 Studio Quality Portrait Enhancer
📌 Overview

This project converts raw human portrait images captured in uncontrolled conditions into studio-quality portraits using computer vision techniques.

It improves image quality while preserving natural skin texture and facial identity.

✨ Features

Background blur (portrait / bokeh effect)

Face clarity enhancement

Contrast and sharpness improvement

Natural skin preservation

Fast CPU inference

🛠️ Tech Stack

Python 3.10

OpenCV

MediaPipe

NumPy

scikit-image

📁 Project Structure
studio_portrait_enhancer/
├── input_images/raw.jpg
├── output_images/enhanced.jpg
├── src/
│   ├── main.py
│   ├── background_blur.py
│   ├── face_enhancement.py
│   └── image_enhancement.py
└── README.md

⚙️ Setup & Run
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
cd src
python main.py

🖼️ Input / Output

Input: Raw portrait image

Output: Studio-quality enhanced portrait

🎯 Key Techniques

Person segmentation (MediaPipe)

Gaussian background blur

CLAHE contrast enhancement

Bilateral filtering

Image sharpening
