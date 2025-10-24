import cv2
import numpy as np
from collections import deque#bu fonksiyon sayesinde listeleme işlemi yapacağız

vid=cv2.VideoCapture(0)

kernel = np.ones((5,5), np.uint8)

lower_blue=np.array([100,60,60])
upper_blue=np.array([140,255,255])

#her bir renk için bir nokta tanınmlayacağım bu noktalar bir list olacak

blue_points=[deque(maxlen=512)]#en fazla 512 uzunluğunda olsun
green_points=[deque(maxlen=512)]
red_points=[deque(maxlen=512)]
yellow_points=[deque(maxlen=512)]

blue_index=0
green_index=0
red_index=0
yellow_index=0

#renk değerlerini tutucaz birazdan çekicez o renk değerlerini
colors=[(255,0,0),(0,255,0),(0,0,255),(0,255,255)]
color_index=0

paintwindow=np.zeros((471,636,3))+255 #3 kanala sahip ekran 
#bununüzerinde çizimler yapıcam
paintwindow = cv2.rectangle(paintwindow, (40,1), (140,65), (0,0,0), 2)
paintwindow = cv2.rectangle(paintwindow, (160,1), (255,65), colors[0], -1)
paintwindow = cv2.rectangle(paintwindow, (275,1), (370,65),  colors[1], -1)
paintwindow = cv2.rectangle(paintwindow, (390,1), (485,65),  colors[2], -1)
paintwindow = cv2.rectangle(paintwindow, (505,1), (600,65),  colors[3], -1)

#düğmelerin üsütüe ne döğmesi olduğunu yazıyoruz
font=cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(paintwindow,"clear all",(49,33),font,0.5,(0,0,0),2,cv2.LINE_AA)
cv2.putText(paintwindow,"blue",(185,53),font,0.5,(255,255,255),2,cv2.LINE_AA)
cv2.putText(paintwindow,"green",(298,33),font,0.5,(255,255,255),2,cv2.LINE_AA)
cv2.putText(paintwindow,"red",(420,33),font,0.5,(255,255,255),2,cv2.LINE_AA)
cv2.putText(paintwindow,"yellow",(520,33),font,0.5,(255,255,255),2,cv2.LINE_AA)

#şimdi pencere oluşrucam
"""
oluşturduğum butonları pencere içine yerleştiricem
"""
cv2.namedWindow("paint")


while 1:
    ret,frame=vid.read()
    frame=cv2.flip(frame,1)


    #whilenin içinde yapacağımız ilk şey nesneyi yakalamak olacak
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
                    #bununüzerinde çizimler yapıcam
    frame = cv2.rectangle(frame, (40,1), (140,65), (0,0,0), 2)
    frame = cv2.rectangle(frame, (160,1), (255,65), colors[0], -1)
    frame = cv2.rectangle(frame, (275,1), (370,65),  colors[1], -1)
    frame = cv2.rectangle(frame, (390,1), (485,65),  colors[2], -1)
    frame = cv2.rectangle(frame, (505,1), (600,65),  colors[3], -1)

     #düğmelerin üsütüe ne döğmesi olduğunu yazıyoruz
    font=cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(frame,"clear all",(49,33),font,0.5,(0,0,0),2,cv2.LINE_AA)
    cv2.putText(frame,"blue",(185,53),font,0.5,(255,255,255),2,cv2.LINE_AA)
    cv2.putText(frame,"green",(298,33),font,0.5,(255,255,255),2,cv2.LINE_AA)
    cv2.putText(frame,"red",(420,33),font,0.5,(255,255,255),2,cv2.LINE_AA)
    cv2.putText(frame,"yellow",(520,33),font,0.5,(255,255,255),2,cv2.LINE_AA)
    

    if ret is False:
        break

    mask=cv2.inRange(hsv,lower_blue,upper_blue)
    mask=cv2.erode(mask,kernel,iterations=1)
    mask=cv2.morphologyEx(mask,cv2.MORPH_OPEN,kernel)
    mask=cv2.dilate(mask,kernel,iterations=1)


    #şimdi konturları uygulama aşamasına geldik
    contours,_=cv2.findContours(mask,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    #diğer renklerde ayırdığım nesneye bir çember çizicem
    center=None

    if len(contours)>0:#contoursun içinde bir değer varsa bunu yap
        max_contors=sorted(contours,key=cv2.contourArea,reverse=True)[0]#en baştaki kontur alanaını
        ((x,y),radius)=cv2.minEnclosingCircle(max_contors)
        cv2.circle(frame,(int(x),int(y)),int(radius),(255,0,255),3)
        
        M=cv2.moments(max_contors)
        center = (int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"]))

        
        if center[1]<=65:#artık düğmelerin olduğu kızma gelmiş bulundun
            if 40<=center[0]<=140:
                #her bir renk için bir nokta tanınmlayacağım bu noktalar bir list olacak

                blue_points=[deque(maxlen=512)]#en fazla 512 uzunluğunda olsun
                green_points=[deque(maxlen=512)]
                red_points=[deque(maxlen=512)]
                yellow_points=[deque(maxlen=512)]

                blue_index=0
                green_index=0
                red_index=0
                yellow_index=0

                paintwindow[67,:,:,:]=255
            
            elif 160<=center[0]<=255:
                color_index=0
            
            elif 275<=center[0]<=370:
                color_index=1

            elif 390<=center[0]<=485:
                color_index=2

            elif 505<=center[0]<=600:
                color_index=3

        else:#65 ten büykse
            #artık çizim yapacağım kısma geldik
            if color_index==0:
                blue_points[blue_index].appendleft(center)
            if color_index==1:
                green_points[green_index].appendleft(center)
            if color_index==2:
                red_points[red_index].appendleft(center)
            if color_index==3:
                yellow_points[yellow_index].appendleft(center)

    else:
        blue_points.append(deque(maxlen=512))
        blue_index+=1
        green_points.append(deque(maxlen=512))
        green_index+=1
        red_points.append(deque(maxlen=512))
        red_index+=1
        yellow_points.append(deque(maxlen=512))
        yellow_index+=1

    points=[blue_points,green_points,red_points,yellow_points]
    for i in range(len(points)):
        for j in range(len(points[i])):
            for k in range(len(points[i][j])):
                if points[i][j][k-1] is None or points[i][j][k] is None:
                    continue
                cv2.line(frame,points[i][j][k-1],points[i][j][k],colors[i],2)
                cv2.line(paintwindow,points[i][j][k-1],points[i][j][k],colors[i],2)






    cv2.imshow("frame",frame)
    cv2.imshow("paint window",paintwindow)
    

    if cv2.waitKey(3)& 0xFF==ord("q"):
        break

vid.release()
cv2.destroyAllWindows()


