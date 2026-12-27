# Agrobot: greenhouse robot that detects leaf diseases

Agrobot drives through a greenhouse, photographs tomato leaves, classifies the disease with
a convolutional neural network (CNN) and switches on the matching pesticide pump. It reports
each result on Telegram. A separate Bluetooth mode lets a person drive it by hand.

Bachelor's thesis, Dayananda Sagar College of Engineering, Bengaluru, 2024. Team of 4.

![The Agrobot robot](images/agrobot.jpg)

## My part

- Python code for the sensors and the motor control
- Hardware: robot design, assembly, wiring and soldering, and getting the parts to work together
- Support with the CNN integration, mainly the theory behind it

## How it works

1. The robot drives forward and reads its accelerometer to detect a fall.
2. It stops, and the camera takes a picture.
3. The CNN sorts the picture into one of six classes.
4. If the leaf is diseased, a relay switches a pump on for 2 seconds.
5. A Telegram message reports the result, and the cycle repeats.

| Class | Relay |
|---|---|
| Healthy | none |
| Bacterial spot, mosaic virus | 1 |
| Septoria leaf spot, leaf mold | 2 |
| Leaf curl virus | 3 |

## Hardware

| Part | Raspberry Pi connection (BCM numbers) |
|---|---|
| Right wheel motors | GPIO 26, 19, 22, 27 |
| Left wheel motors | GPIO 17, 4, 6, 5 |
| Pump relays 1, 2, 3 | GPIO 21, 20, 16 |
| Servo | GPIO 12 |
| Accelerometer | I2C, address 0x53 |
| Bluetooth module | Serial `/dev/ttyS0`, 9600 baud |
| Camera | OpenCV device 0 |

## CNN and results

Input is a 50 x 50 colour image. The network has five convolution and pooling stages, one
fully connected layer with 1024 units and dropout, and a softmax output with six classes.
It was trained on 6000 images, 1000 per class.

On the 600 images in the project's test folder, 100 per class, the saved model classifies
**95.5 %** correctly:

| Class | Correct out of 100 |
|---|---|
| Mosaic virus | 100 |
| Leaf curl virus | 99 |
| Bacterial spot | 98 |
| Healthy | 96 |
| Septoria leaf spot | 93 |
| Leaf mold | 87 |

Leaf mold is most often confused with Septoria leaf spot.

## Files

| File | Purpose |
|---|---|
| `agrobot.py` | Main program: drive, photograph, classify, spray, report |
| `robot.py` | Motors, relays and accelerometer |
| `bluetooth_control.py` | Manual driving over Bluetooth, run on its own |
| `desktop_test.py` | Window for testing the CNN on a chosen picture |
| `servo_test.py` | Servo test |
| `train.py` | CNN training |
| `model/` | Trained model |

## Run it

On the Raspberry Pi, with I2C, serial and the camera enabled:

    pip install -r requirements.txt
    export TELEGRAM_BOT_TOKEN="your token"
    export TELEGRAM_CHAT_ID="your chat id"
    python agrobot.py

## Limitations

- These are results on dataset pictures. Accuracy on live greenhouse pictures was not measured.
- The location in the Telegram message is a fixed link, not a GPS position.
- `train.py` validates on its own training pictures, so only the test result above is meaningful.
- Automatic and Bluetooth mode are two separate programs.

## Dataset

About 70 % of the images came from the public PlantVillage dataset. Another 20 % were our
own photos, taken in a friend's small tomato greenhouse. The remaining 10 % were made by
data augmentation such as rotation and brightness changes. Augmented copies may appear in
both the training and test images, which could make the test result look better than it is.

## Credits

Team: Karthik B C, KIRAN K C, ANIRUDH NARAHARITHEERTHA, DEVENDRA SUBHASH NILAJAGI.

We wrote the code and trained the CNN together as a team. The CNN code follows the public
"Dogs vs Cats with TFLearn" tutorial by sentdex (pythonprogramming.net), adapted to six
leaf classes.
