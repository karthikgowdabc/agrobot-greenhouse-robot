import tkinter as tk
from tkinter import *
from tkinter.filedialog import askopenfilename
import shutil
import os
import sys
from PIL import Image, ImageTk
from warnings import filterwarnings
filterwarnings('ignore')
from robot import *
window =  Tk()

window.title("Dr. Plant")

window.geometry('1550x850')

img=Image.open("demo.jpeg")
img=img.resize((1550,850))
bg=ImageTk.PhotoImage(img)
a= Label(window,image=bg)
a.place(x=0,y=0)

title =  Label(text="Click below to choose picture for testing disease....", background = "lightgreen", fg="Brown", font=("", 15))
title.grid()
def remedies_fun(rem,rem1):
    remedies =  Label(text=rem, background="lightgreen",
                      fg="Brown", font=("", 15))
    remedies.place(x=800,y=350)
    
    remedies1 =  Label(text=rem1, background="lightgreen",
                        fg="Black", font=("", 12))
    remedies1.place(x=800,y=450)

    button =  Button(text="Exit", command=lambda:window.destroy())
    button.place(x=800,y=550)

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
    #verify_data = np.load('verify_data.npy')

    import tflearn
    from tflearn.layers.conv import conv_2d, max_pool_2d
    from tflearn.layers.core import input_data, dropout, fully_connected
    from tflearn.layers.estimator import regression
    import tensorflow as tf
    tf.compat.v1.reset_default_graph()
    #tf.reset_default_graph()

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

    import matplotlib.pyplot as plt

    fig = plt.figure()

    for num, data in enumerate(verify_data):

        img_num = data[1]
        img_data = data[0]

        y = fig.add_subplot(3, 4, num + 1)
        orig = img_data
        data = img_data.reshape(IMG_SIZE, IMG_SIZE, 3)
        model_out = model.predict([data])[0]
        print(model_out)
        print('model {}'.format(np.argmax(model_out)))
        
        if np.argmax(model_out) == 0:
            str_label = 'healthy'
            
        elif np.argmax(model_out) == 1:
            RELAY1()
            str_label = 'Bacterial Spot '
            rem = "The remedies for Bacterial Spot are:\n\n "
            rem1 = " Discard or destroy any affected plants. \n  Do not compost them. \n  Rotate your tomato plants yearly to prevent re-infection next year. \n Use copper fungicites"
            button3 =  Button(text="Remedies", command=lambda:remedies_fun(rem,rem1),background = "black", fg="white", font=("times", 18))
            button3.place(x=470,y=470)
            
        elif np.argmax(model_out) == 2:
            RELAY1()
            str_label = 'mosaic_virus'
            rem = "The remedies for mosaic_virus are: "
            rem1 = " Monitor the field, handpick diseased plants and bury them. \n  Use sticky yellow plastic traps. \n  Spray insecticides such as organophosphates, carbametes during the seedliing stage. \n Use copper fungicites"
            button3 =  Button(text="Remedies", command=lambda:remedies_fun(rem,rem1),background = "black", fg="white", font=("times", 18))
            button3.place(x=470,y=470)
        elif np.argmax(model_out) == 3:
            RELAY2()
            str_label = 'Spectoria'
            rem = "The remedies for Spectoria are: "
            rem1 = " Monitor the field, handpick diseased plants and bury them. \n  Use sticky yellow plastic traps. \n  Spray insecticides such as organophosphates, carbametes during the seedliing stage. \n Use copper fungicites"
            button3 =  Button(text="Remedies", command=lambda:remedies_fun(rem,rem1),background = "black", fg="white", font=("times", 18))
            button3.place(x=470,y=470)
        elif np.argmax(model_out) == 4:
            RELAY2()
            str_label = 'leafmold'
            rem = "The remedies for leafmold are: "
            rem1 = " Monitor the field, handpick diseased plants and bury them. \n  Use sticky yellow plastic traps. \n  Spray insecticides such as organophosphates, carbametes during the seedliing stage. \n Use copper fungicites"
            button3 =  Button(text="Remedies", command=lambda:remedies_fun(rem,rem1),background = "black", fg="white", font=("times", 18))
            button3.place(x=470,y=470)
        elif np.argmax(model_out) == 5:
            RELAY3()
            str_label = 'curl_virus'
            rem = "The remedies for curl_virus are: "
            rem1 = " Monitor the field, remove and destroy infected leaves. \n  Treat organically with copper spray. \n  Use chemical fungicides,the best of which for tomatoes is chlorothalonil."
            button3 =  Button(text="Remedies", command=lambda:remedies_fun(rem,rem1),background = "black", fg="white", font=("times", 18))
            button3.place(x=470,y=470)
        if np.argmax(model_out) != 0:
            Label(text='Click below for remedies...', background="lightgreen", fg="Brown", font=("", 15)).place(x=200,y=470) 

        message =  Label(text='Status: '+str_label, background="lightgreen",fg="Brown", font=("", 15))
        message.place(x=200,y=400)

def openphoto():
    dirPath = "testpicture"
    os.makedirs(dirPath, exist_ok=True)
    fileList = os.listdir(dirPath)
    for fileName in fileList:
        os.remove(dirPath + "/" + fileName)
    
    fileName = askopenfilename(initialdir='test/', title='Select image for analysis ',filetypes=[('image files', '.*')])
    dst = "testpicture"
    print(fileName)
    print (os.path.split(fileName)[-1])
    shutil.copy(fileName, dst)
    from PIL import Image, ImageTk
    load = Image.open(fileName)
    load=load.resize((300,300))
    render = ImageTk.PhotoImage(load)
    img =  Label(image=render, height="300", width="300")
    img.image = render
    img.place(x=150, y=30)
##    img.grid(column=0, row=1, padx=10, pady = 10)
    title.destroy()
##    button1.destroy()
    button2 =  Button(text="Analyse Image", command=analysis, background = "black", fg="white", font=("times", 18))
    button2.place(x=400,y=550)
button1 =  Button(text="Get Photo", command = openphoto, background = "black", fg="white", font=("times", 18))
button1.place(x=200,y=550)
window.mainloop()
