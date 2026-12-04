## EcoVision AI

A smart system for waste detection and reusability suggestion.

## Overview
This system employs AI to detect types of waste within an image and advise on how this waste can be reused and recycled.

This system utilises both a specifically trained YOLO11 object detection model alongside Google Gemini AI to further encourage effective waste disposal and environmental responsibility.

## Features
Multi-object detection.
Waste type detection (six classes).
Automatic box drawing around objects.
OpenCV – object sectioning.
Gemini AI – object detection.
Automatic visual inspection.
Reusable, Waste and Unknown object identification.
Streamlit GUI.
Detection and inspection output.

## Classes
Class ID | Class Name
--- | ---
0 | Biodegradable
1 | Cardboard
2 | Glass
3 | Metal
4 | Paper
5 | Plastic

## Tools
Python
YOLO11n
PyTorch
OpenCV
Gemini AI API
Streamlit
Pandas
NumPy
Google Colab

## Datasets
This project analyses data from:
[Roboflow ‘Garbage Classification’ Dataset ](https://universe.roboflow.com/material-identification/garbage-classification-3/dataset/2)
[TACO — Trash Annotations in Context ](https://github.com/pedropro/TACO)
The TACO dataset was firstly adapted from COCO to YOLO and then assigned to one of the six waste classes. This was merged with the original dataset and used to further train the model.

## Process
1. User uploads a waste image.
2. Objects are detected and their waste type identified by YOLO11.
3. Objects are sectioned by OpenCV.
4. Non-biodegradable objects are detected and visually inspected by Gemini AI.
5. Gemini AI advises on how objects can be reused and suggests reusability methods.
6. Python assesses whether an object is reusable.
7. Streamlit presents the detection, suggestions and overall waste information.

## Visual Inspection Classes
Clean and Unbroken.
Damaged or Broken.
Dirty or Contaminated.
Unknown.

## Project Files
File | Function
--- | ---
app.py | Streamlit GUI
detection.py | Detection and sectioning
condition.py | Gemini AI
recommendation.py | Reusability assessment
best.pt | YOLO11 trained model file
TACO_Preprocessing.ipynb | Data preparation
EcoVision_FineTuning.ipynb | Model further training
requirements.txt | Python package specification
.env.example | Example file for setting up API keys
.gitignore | Ignores confidential and superfluous files

## Installation and setup
1. Access and download this GitHub project. Next, access the folder containing the project files.
2. Establish a virtual environment.
```bash
python -m venv venv
```
3. On Windows, activate the environment by typing:
```powershell
.\venv\Scripts\activate
```
4. Install packages.
```bash
pip install -r requirements.txt
```
5. Set-up Gemini AI API key
Within the project folder, establish a new `.env` file and follow the format shown in `.env.example`.
```text
GEMINI_API_KEY=your_api_key_here
```
Produce your own API key via [Google’s AI Studio](https://aistudio.google.com/).
6. Execute the programme.
```bash
streamlit run app.py
```
## Image Upload Guidelines
To enhance detection:
- Space objects apart.
- Prevent object intersection.
- Fully view all objects.
- Capture images under suitable lighting.
- Avoid taking poor quality images.

## Limitations
The system’s detection capability will be influenced by the image and training data quality.
Intersecting objects can result in erroneous, or no, detection.
Misclassification can occur for certain objects.
Gemini AI needs an internet link and valid API key.
Whilst visual inspection can be undertaken, this does not always confirm whether it is safe to reuse an object.
AI suggested solutions should be examined prior to being applied.
The model may occasionally fail to detect some objects in multi-object images due to limited training data diversity and class imbalance.

## Futures Improvement
Further train the system with additional and varied data to boost detection capabilities.
Enhance the system’s ability to detect intersecting waste items.
Reduce multi-object processing time.
Enable live waste detection.
Design a mobile responsive application.
Improve the model's detection capability to reduce missed object detections in multi-object images.

## Developer

Rishav Raj

B.Tech – Computer Science and Information Technology

## Conclusion

Computer vision and generative AI can effectively collaborate to facilitate Smart Waste Detection and to raise understanding of recycling. It can also encourage environmentally friendly reusability.