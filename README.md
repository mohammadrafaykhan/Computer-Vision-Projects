# Computer Vision Projects

Computer vision projects by Mohammad Rafay Khan, from a production-style inspection system to deep
learning and robot localisation.

## Projects

| Project | What it shows |
|---------|---------------|
| [**Visual Defect Detection**](https://github.com/mohammadrafaykhan/visual-defect-detection) | Finds and localises defects after training only on good parts: PatchCore with 0.982 image AUROC on VisA `pcb3`; settings and thresholds chosen without the test set; ONNX and OpenVINO INT8, 3.3 times as fast as PyTorch on a laptop CPU; FastAPI service with a heatmap demo, tests, CI, and Docker |
| [**Image Captioning**](Project%202_Image%20Captioning) | Describes a photo in a sentence: a pretrained ResNet-50 encoder and an LSTM decoder, trained on COCO captions in PyTorch |
| [**Facial Keypoint Detection**](Project%201_Facial%20Keypoint%20Detection) | Locates 68 points on each face: Haar cascade face detection in OpenCV, then a convolutional network in PyTorch; used to place face filters |
| [**Landmark Detection and Tracking**](Project%203_Landmark%20Detection) | Graph SLAM in NumPy: recovers a robot's path and the landmarks around it from noisy motion and distance measurements |

Visual Defect Detection has its own repo. The other three are in this one, and were built for the
Udacity Computer Vision Nanodegree.

## Skills demonstrated

PyTorch · OpenCV · convolutional networks · LSTM sequence models · transfer learning ·
anomaly detection · evaluation and error analysis · graph SLAM · ONNX Runtime · OpenVINO ·
INT8 quantisation · FastAPI · Docker · NumPy · GitHub Actions
