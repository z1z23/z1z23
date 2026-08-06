import pyautogui
import pytesseract as ts

#from PIL import Image
import time 
from PIL import Image,ImageDraw

win = pyautogui.getWindowsWithTitle('Turing Complete')[0]  # win是title是'Untitled'的窗口对象
#win.activate() # 激活窗口,将窗口最前化
#win.maximize()   # 窗口最大化

width,height=win.size  #（132,100）返回元组，窗口大小

############################################
reg_s=(0,int(height*3/4), int(width*2/3),int(height/4))#Down-Screen
opt_pos=[]
photo_pos=pyautogui.locateOnScreen("128off.png",confidence=0.8, region=reg_s,grayscale=True)
#print(photo_pos)
gotu_pos=pyautogui.center(photo_pos)
opt_pos.append(gotu_pos)
photo_pos=pyautogui.locateOnScreen("64off.png",confidence=0.8, region=reg_s,grayscale=True)
#print(photo_pos)
gotu_pos=pyautogui.center(photo_pos)
opt_pos.append(gotu_pos)
photo_pos=pyautogui.locateOnScreen("32off.png",confidence=0.8, region=reg_s,grayscale=True)
#print(photo_pos)
gotu_pos=pyautogui.center(photo_pos)
opt_pos.append(gotu_pos)
#################################
sep=int((opt_pos[2][0]-opt_pos[0][0])/2)
y=int((opt_pos[0][1]+opt_pos[1][1]+opt_pos[2][1])/3)
for i in range(1,6):
    opt_pos.append((opt_pos[2][0]+i*sep,y))
#################################
reg_=(0,int(height/3), int(width/3),int(height/3))#Left-Screen

photo_pos=pyautogui.locateOnScreen("start.png",confidence=0.3, region=reg_,grayscale=True)
print(photo_pos)
gotu_pos=pyautogui.center(photo_pos)
pyautogui.moveTo(gotu_pos,duration=0.1)
pyautogui.click()
#txt_range=pyautogui.screenshot("tmp.png",region=reg_)
in2_pos=pyautogui.locateOnScreen("in2_.png",confidence=0.3,region=reg_,grayscale=True)
how_pos=pyautogui.locateOnScreen("how.png",confidence=0.3, region=reg_,grayscale=True)

#####################################

tmp=pyautogui.screenshot()
num_range=(in2_pos[0]+in2_pos[2]-5,in2_pos[1]-15,how_pos[0]+5,how_pos[1]+how_pos[3]+5)
region = tmp.crop(num_range)  

lang = 'osd'
config = r'-c tessedit_char_whitelist=0123456789 --psm 7'
text_pre = ts.image_to_string(region,lang="eng",config=config)

s=str(text_pre)
s = s.replace('\n','').replace('\r','')
num=int(s)
print(num)#1?
num1_bin=str(bin(num))[2:].rjust(8,"0")

for i in range(len(num1_bin)):
    if num1_bin[i]=="0":
        pass
    else:
        pyautogui.moveTo(opt_pos[i],duration=0.1)
        pyautogui.click()
photo_pos=pyautogui.locateOnScreen("submit.png",confidence=0.8, region=reg_s,grayscale=True)
#print(photo_pos)
submit_pos=pyautogui.center(photo_pos)
pyautogui.moveTo(submit_pos,duration=0.1)
pyautogui.click()



while True:
    try:
    #in2_pos=pyautogui.locateOnScreen("in2_.png",confidence=0.3,region=reg_,grayscale=True)
    #how_pos=pyautogui.locateOnScreen("how.png",confidence=0.3, region=reg_,grayscale=True)
    #num_range=(in2_pos[0]+in2_pos[2]-10,in2_pos[1]-10,how_pos[0]+10,how_pos[1]+how_pos[3]+10)
        tmp=pyautogui.screenshot()
        region = tmp.crop(num_range)
        text_pre = ts.image_to_string(region,lang="eng",config=config)
        s=str(text_pre)
        s = s.replace('\n','').replace('\r','')
        num=int(s)
        print(num)
        num1_bin=str(bin(num))[2:].rjust(8,"0")
        for i in range(len(num1_bin)):
            if num1_bin[i]=="0":
                pass
            else:
                pyautogui.moveTo(opt_pos[i],duration=0)
                pyautogui.click()  
        pyautogui.moveTo(submit_pos,duration=0)
        pyautogui.click() 
        time.sleep(0.5)
    except:
        break
