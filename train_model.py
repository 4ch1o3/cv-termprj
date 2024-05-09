import os
import tensorflow as tensorflow
from mediapipe_model_maker import gesture_recognizer

# import image data from path
dataset_path = "./rock-scissor-paper-data"

# check labels of data by name of folder
labels = []
for i in os.listdir(dataset_path):
  if os.path.isdir(os.path.join(dataset_path, i)):
    labels.append(i)
print(labels)

# set data
data = gesture_recognizer.Dataset.from_folder(
    dirname = dataset_path,
    hparams = gesture_recognizer.HandDataPreprocessingParams()
)

# seperate train/test/validation data
train_data, rest_data = data.split(0.8)
validation_data, test_data = rest_data.split(0.5)

# set parameters and create model
hparams = gesture_recognizer.HParams(export_dir="exported model")
options = gesture_recognizer.GestureRecognizerOptions(hparams=hparams)
model = gesture_recognizer.GestureRecognizer.create(
    train_data=train_data,
    validation_data=validation_data,
    options=options
)

# report loss and accuracy of created model
loss, acc = model.evaluate(test_data, batch_size=1)
print(f"Test loss:{loss}, Test Accuracy:{acc}")

# export model as task file
trained_model = model.export_model(model_name='rps_recognizer.task')