import os
import sys
from warnings import filterwarnings
filterwarnings('ignore')
import cv2
import telepot

# Set these two before starting. Never write the real values in the code.
bot = telepot.Bot(os.environ['TELEGRAM_BOT_TOKEN'])
CHAT_ID = os.environ['TELEGRAM_CHAT_ID']

from robot import *

def recheck():
    RoboMove()
    pp()
    img()
def analysis():
    import cv2  # working with, mainly resizing, images
    import numpy as np  # dealing with arrays
    import os  # dealing with directories
    from random import shuffle  # mixing up or currently ordered data that might lead our network astray in training.
    from tqdm import \
        tqdm  # a nice pretty percentage bar for tasks. Thanks to viewer Daniel BA1/4hler for this suggestion
    verify_dir = 'testpicture'
    print("path " + verify_dir)
    IMG_SIZE = 50
    LR = 1e-3
    MODEL_NAME = os.path.join('model', 'LeafDisease-{}-{}.model'.format(LR, '2conv-basic'))

    def process_verify_data():
        verifying_data = []
        for img in tqdm(os.listdir(verify_dir)):
            path = os.path.join(verify_dir, img)
            img_num = img.split('.')[0]
            img = cv2.imread(path, cv2.IMREAD_COLOR)
            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
            verifying_data.append([np.array(img), img_num])
        np.save('verify_data.npy', verifying_data)
        return verifying_data
    verify_data = process_verify_data()

    import tflearn
    from tflearn.layers.conv import conv_2d, max_pool_2d
    from tflearn.layers.core import input_data, dropout, fully_connected
    from tflearn.layers.estimator import regression
    import tensorflow as tf
    tf.compat.v1.reset_default_graph()

    convnet = input_data(shape=[None, IMG_SIZE, IMG_SIZE, 3], name='input')

    convnet = conv_2d(convnet, 32, 3, activation='relu')
    convnet = max_pool_2d(convnet, 3)

    convnet = conv_2d(convnet, 64, 3, activation='relu')
    convnet = max_pool_2d(convnet, 3)

    convnet = conv_2d(convnet, 128, 3, activation='relu')
    convnet = max_pool_2d(convnet, 3)

    convnet = conv_2d(convnet, 32, 3, activation='relu')
    convnet = max_pool_2d(convnet, 3)

    convnet = conv_2d(convnet, 64, 3, activation='relu')
    convnet = max_pool_2d(convnet, 3)

    convnet = fully_connected(convnet, 1024, activation='relu')
    convnet = dropout(convnet, 0.8)

    convnet = fully_connected(convnet, 6, activation='softmax')
    convnet = regression(convnet, optimizer='adam', learning_rate=LR, loss='categorical_crossentropy', name='targets')

    model = tflearn.DNN(convnet, tensorboard_dir='log')

    if not os.path.exists('{}.meta'.format(MODEL_NAME)):
        raise FileNotFoundError('Trained model not found: ' + MODEL_NAME)
    model.load(MODEL_NAME)
    print('model loaded!')

    for num, data in enumerate(verify_data):

        img_num = data[1]
        img_data = data[0]

        orig = img_data
        data = img_data.reshape(IMG_SIZE, IMG_SIZE, 3)
        model_out = model.predict([data])[0]
        print(model_out)
        print('model {}'.format(np.argmax(model_out)))
        
        if np.argmax(model_out) == 0:
            str_label = 'healthy'
            print(str_label)
            bot.sendMessage(CHAT_ID,str('location 0 https://www.google.com/maps/dir//Dayananda+Sagar+College+of+Engineering,+Shavige+Malleshwara+Hills,+91st+Main+Rd,+Kumaraswamy+Layout,+Bengaluru,+Karnataka+560078/data=!4m6!4m5!1m1!4e2!1m2!1m1!1s0x3bae156310100001:0x71be53da4480fbbe?sa=X&ved=1t:57443&ictx=111, Healthy '))
            recheck()
        if np.argmax(model_out) == 1:
            RELAY1()
            str_label = 'Bacterial Spot '
            rem = "The remedies for Bacterial Spot are:\n\n "
            rem1 = " Discard or destroy any affected plants. \n  Do not compost them. \n  Rotate your tomato plants yearly to prevent re-infection next year. \n Use copper fungicites"
            print(str_label)
            print(rem)
            print(rem1)
            bot.sendMessage(CHAT_ID,str('location 1 https://www.google.com/maps/dir//Dayananda+Sagar+College+of+Engineering,+Shavige+Malleshwara+Hills,+91st+Main+Rd,+Kumaraswamy+Layout,+Bengaluru,+Karnataka+560078/data=!4m6!4m5!1m1!4e2!1m2!1m1!1s0x3bae156310100001:0x71be53da4480fbbe?sa=X&ved=1t:57443&ictx=111, Bacterial Spot'))
            recheck()
        if np.argmax(model_out) == 2:
            RELAY1()
            str_label = 'mosaic_virus'
            rem = "The remedies for mosaic_virus are: "
            rem1 = " Monitor the field, handpick diseased plants and bury them. \n  Use sticky yellow plastic traps. \n  Spray insecticides such as organophosphates, carbametes during the seedliing stage. \n Use copper fungicites"
            print(str_label)
            print(rem)
            print(rem1)
            bot.sendMessage(CHAT_ID,str('location 2 https://www.google.com/maps/dir//Dayananda+Sagar+College+of+Engineering,+Shavige+Malleshwara+Hills,+91st+Main+Rd,+Kumaraswamy+Layout,+Bengaluru,+Karnataka+560078/data=!4m6!4m5!1m1!4e2!1m2!1m1!1s0x3bae156310100001:0x71be53da4480fbbe?sa=X&ved=1t:57443&ictx=111, mosaic_virus'))
            recheck()
        if np.argmax(model_out) == 3:
            RELAY2()
            str_label = 'Spectoria'
            rem = "The remedies for Spectoria are: "
            rem1 = " Monitor the field, handpick diseased plants and bury them. \n  Use sticky yellow plastic traps. \n  Spray insecticides such as organophosphates, carbametes during the seedliing stage. \n Use copper fungicites"
            print(str_label)
            print(rem)
            print(rem1)
            bot.sendMessage(CHAT_ID,str('location 3 https://www.google.com/maps/dir//Dayananda+Sagar+College+of+Engineering,+Shavige+Malleshwara+Hills,+91st+Main+Rd,+Kumaraswamy+Layout,+Bengaluru,+Karnataka+560078/data=!4m6!4m5!1m1!4e2!1m2!1m1!1s0x3bae156310100001:0x71be53da4480fbbe?sa=X&ved=1t:57443&ictx=111, Spectoria'))
            recheck()
        if np.argmax(model_out) == 4:
            RELAY2()
            str_label = 'leafmold'
            rem = "The remedies for leafmold are: "
            rem1 = " Monitor the field, handpick diseased plants and bury them. \n  Use sticky yellow plastic traps. \n  Spray insecticides such as organophosphates, carbametes during the seedliing stage. \n Use copper fungicites"
            print(str_label)
            print(rem)
            print(rem1)
            bot.sendMessage(CHAT_ID,str('location 4 https://www.google.com/maps/dir//Dayananda+Sagar+College+of+Engineering,+Shavige+Malleshwara+Hills,+91st+Main+Rd,+Kumaraswamy+Layout,+Bengaluru,+Karnataka+560078/data=!4m6!4m5!1m1!4e2!1m2!1m1!1s0x3bae156310100001:0x71be53da4480fbbe?sa=X&ved=1t:57443&ictx=111, leafmold'))
            recheck()
        if np.argmax(model_out) == 5:
            RELAY3()
            str_label = 'curl_virus'
            rem = "The remedies for curl_virus are: "
            rem1 = " Monitor the field, remove and destroy infected leaves. \n  Treat organically with copper spray. \n  Use chemical fungicides,the best of which for tomatoes is chlorothalonil."
            print(str_label)
            print(rem)
            print(rem1)
            bot.sendMessage(CHAT_ID,str('location 5 https://www.google.com/maps/dir//Dayananda+Sagar+College+of+Engineering,+Shavige+Malleshwara+Hills,+91st+Main+Rd,+Kumaraswamy+Layout,+Bengaluru,+Karnataka+560078/data=!4m6!4m5!1m1!4e2!1m2!1m1!1s0x3bae156310100001:0x71be53da4480fbbe?sa=X&ved=1t:57443&ictx=111, curl_virus'))
            recheck()
        
            
os.makedirs("testpicture", exist_ok=True)

for i in range(5):
    FORWARD()
    getAxes()
STOP()
def RoboMove():
    print('Movement of robot ')
    for i in range(5):
        FORWARD()
        getAxes()
    STOP()
def pp():
    vs = cv2.VideoCapture(0)
    counts = 0
    
    while True:
        ret, frame = vs.read()
        frame = cv2.resize(frame, (640, 480))
        counts += 1
        cv2.imshow('aggribot', frame)
        cv2.imwrite(os.path.join('testpicture', 'leaf.jpg'), frame)
        if cv2.waitKey(100) & 0xFF == ord('q'):
            break
        if counts > 50:
            break
        

    vs.release()
    cv2.destroyAllWindows()

def img():
    analysis()
    


if __name__=="__main__":
    pp()
    img()
