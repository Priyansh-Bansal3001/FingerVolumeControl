import cv2
import time
import math

import numpy as np

import Hand_Module as htm
from pycaw.pycaw import AudioUtilities
import numpy



cap = cv2.VideoCapture(0)
detector = htm.HandDetector()
ptime = 0

from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# Get default speaker device
device = AudioUtilities.GetSpeakers()

# Get volume interface
interface = device.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))

# Get friendly name via property store (no manual PKEY)
props = device.OpenPropertyStore(0)

for i in range(props.GetCount()):
    key = props.GetAt(i)
    name = props.GetValue(key)
    if name:
        try:
            if name.vt == 31:  # VT_LPWSTR (Unicode string)
                print(f"Property {i}: {name.value}")
        except:
            pass

# Print volume info
#print(f"- Muted: {bool(volume.GetMute())}")
#print(f"- Volume level: {volume.GetMasterVolumeLevel()} dB")
vol_range = volume.GetVolumeRange()
#print(f"- Volume range: {vol_range[0]} dB - {vol_range[1]} dB")

# Set volume level (example)

minvol = vol_range[0]
maxvol = vol_range[1]
vol = 0
volbar = 400
volper = 0


while True:
    success, img = cap.read()
    if not success:
        continue

    img = detector.findHands(img)
    lmList = detector.findPosition(img)

    if lmList:
        #print(lmList[4],lmList[8])
        x1,y1 = lmList[4][1],lmList[4][2]
        x2,y2 = lmList[8][1],lmList[8][2]
        cx,cy = (x1+x2)//2 , (y1+y2)//2

        cv2.circle(img , (x1,y1),15,(255,0,255),cv2.FILLED)
        cv2.circle(img, (x2, y2), 15, (255, 0, 255), cv2.FILLED)
        cv2.line(img,(x1,y1),(x2,y2),(255,0,255),3)
        cv2.circle(img,(cx,cy),15,(255,0,255),cv2.FILLED)

        length = math.hypot(x2-x1,y2-y1)
        #print(length)

        vol = np.interp(length,[100,250],[minvol,maxvol])
        volbar = np.interp(length, [100, 250], [400, 150])
        volper = np.interp(length, [100, 250], [0, 100])
        print(int(length),vol)
        volume.SetMasterVolumeLevel(vol, None)

        if length<50:
            cv2.circle(img,(cx,cy),15,(0,255,0),cv2.FILLED)

    cv2.rectangle(img, (50,150),(85,400),(0,255,0),3)
    cv2.rectangle(img, (50, int(volbar)), (85, 400), (0, 255, 0), cv2.FILLED)
    cv2.putText(img, f'VOL: {int(volper)}', (40, 450), cv2.FONT_HERSHEY_PLAIN,
                2, (0, 255, 0), 3)
    ctime = time.time()
    fps = 1/(ctime-ptime)
    ptime = ctime
    cv2.putText(img,f'FPS: {int(fps)}', (40,50), cv2.FONT_HERSHEY_PLAIN,
                2,(255,0,0),3)

    cv2.imshow("Image", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
