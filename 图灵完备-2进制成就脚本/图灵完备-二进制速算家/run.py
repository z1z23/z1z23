import pyautogui
#import pytesseract as ts#按不上就不用这个库

#from PIL import Image
import time 
#from PIL import Image,ImageDraw
import requests
import base64
import urllib
###########
#建议用ipynb格式的，哪里错了就从哪里继续调试，
#.py格式调起来麻烦，


##################################################
#把百度的token放access_token里
#大概长这样↓（这个示例token用不了）
access_token="24.c7be6412121212d1e.21212121.1121221.211212-1212121212"
url = "https://aip.baidubce.com/rest/2.0/ocr/v1/numbers?access_token="+access_token
headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
        'Accept': 'application/json'
    }  


win = pyautogui.getWindowsWithTitle('Turing Complete')[0]  
#win.activate() # 激活窗口,将窗口最前化
#win.maximize()   # 窗口最大化

width,height=win.size  #返回元组，窗口大小


reg_s=(0,int(height*3/4), int(width*2/3),int(height/4))#Down-Screen
#reg_s=(int(width/5),int(height*3/4), int(width*4/5),int(height))#Full-Down-Screen


###########################
#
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
##########################################

sep=int((opt_pos[2][0]-opt_pos[0][0])/2)
y=int((opt_pos[0][1]+opt_pos[1][1]+opt_pos[2][1])/3)
for i in range(1,6):
    opt_pos.append((opt_pos[2][0]+i*sep,y))


###################################
def get_file_content_as_base64(path, urlencoded=False):
    """
    获取文件base64编码
    :param path: 文件路径
    :param urlencoded: 是否对结果进行urlencoded 
    :return: base64编码信息
    """
    with open(path, "rb") as f:
        content = base64.b64encode(f.read()).decode("utf-8")
        if urlencoded:
            content = urllib.parse.quote_plus(content)
    return content

##################################

reg_=(0,int(height/3), int(width/3),int(height/3))#Left-Screen
#reg_=(int(width/3),int(height/3), int(width*2/3),int(height*2/3))#Full-Center-Screen

photo_pos=pyautogui.locateOnScreen("start.png",confidence=0.3, region=reg_,grayscale=True)
print(photo_pos)
gotu_pos=pyautogui.center(photo_pos)
pyautogui.moveTo(gotu_pos,duration=0.1)
pyautogui.click()
#txt_range=pyautogui.screenshot("tmp.png",region=reg_)
###########################################
in2_pos=pyautogui.locateOnScreen("in2_.png",confidence=0.2,region=reg_,grayscale=True)
how_pos=pyautogui.locateOnScreen("how.png",confidence=0.2, region=reg_,grayscale=True)
####################################
######################
#调试图像范围代码
#num_range2=(in2_pos[0],in2_pos[1]-10,how_pos[0]+how_pos[2],how_pos[1]+how_pos[3]+15)#Left
#tmp=pyautogui.screenshot("tmp.png")#截屏
#region2 = tmp.crop(num_range2)     #取num_range范围内图像
#region.save("abc.png")
##########################
#############################

#num_range=(in2_pos[0],in2_pos[1]-10,how_pos[0]+how_pos[2],how_pos[1]+how_pos[3])
#num_range2=(in2_pos[0]+in2_pos[2],in2_pos[1]-10,how_pos[0]+5,how_pos[1]+how_pos[3]+5)
#num_range2=(in2_pos[0]+in2_pos[2]-5,in2_pos[1]-12,how_pos[0]+12,how_pos[1]+how_pos[3]+10)
num_range=(in2_pos[0],in2_pos[1]-10,how_pos[0]+how_pos[2],how_pos[1]+how_pos[3]+15)#Left
num_range2=(in2_pos[0]+in2_pos[2],in2_pos[1]-10,how_pos[0],how_pos[1]+how_pos[3]+10)#Left
#lang = 'osd'
config = r'-c tessedit_char_whitelist=0123456789 --psm 7'
#text_pre = ts.image_to_string(region,lang="eng",config=config)




#tmp=pyautogui.screenshot()
#region = tmp.crop(num_range)  
#region.save("tmp.png")
#payload=get_file_content_as_base64("tmp.png",True)
#payload+='&recognize_granularity=big&detect_direction=false'
#payload="image="+payload
#response=requests.request("POST", url, headers=headers, data=payload)
#num=int(eval(response.text)["words_result"][0]["words"])

#s=str(text_pre)
#s = s.replace('\n','').replace('\r','')
#num=int(s)
num=1   #第一题都是1
print(num)

num1_bin=str(bin(num))[2:].rjust(8,"0")#00000001
####################################

for i in range(len(num1_bin)):
    if num1_bin[i]=="0":
        pass
    else:
        pyautogui.moveTo(opt_pos[i],duration=0.1)
        pyautogui.click()
#################################
photo_pos=pyautogui.locateOnScreen("submit.png",confidence=0.8, region=reg_s,grayscale=True)
#print(photo_pos)
submit_pos=pyautogui.center(photo_pos)
pyautogui.moveTo(submit_pos,duration=0.1)
pyautogui.click()
time.sleep(0.5)
##################################################

numl=[]
while True:
    try:
    #in2_pos=pyautogui.locateOnScreen("in2_.png",confidence=0.3,region=reg_,grayscale=True)
    #how_pos=pyautogui.locateOnScreen("how.png",confidence=0.3, region=reg_,grayscale=True)
    #num_range=(in2_pos[0]+in2_pos[2]-10,in2_pos[1]-10,how_pos[0]+10,how_pos[1]+how_pos[3]+10)

        
        tmp=pyautogui.screenshot()
        region = tmp.crop(num_range)  
        region.save("tmp.png")
        payload=get_file_content_as_base64("tmp.png",True)
        payload+='&recognize_granularity=big&detect_direction=false'
        payload="image="+payload
        response=requests.request("POST", url, headers=headers, data=payload)
        print(response.text)
        #num=eval(response.text)['words_result_num']
        num=int(eval(response.text)["words_result"][0]["words"])
        numl.append(num)
        if numl[-1]==0 and numl[-2]==0:
            break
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
        time.sleep(0.6)
    except:
        #pytesseract按不上就不用这个库,反正就看百度的准确率了
        """
        tmp=pyautogui.screenshot()
        region = tmp.crop(num_range2)
        text_pre = ts.image_to_string(region,lang="eng",config=config)
        s=str(text_pre)
        s = s.replace('\n','').replace('\r','')
        num=int(s)
        if numl[-1]==0 and numl[-2]==0:
            break        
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
        """
        time.sleep(0.6)
        




























