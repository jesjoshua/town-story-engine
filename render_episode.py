import os, math, subprocess, asyncio
from PIL import Image, ImageDraw, ImageFont
import edge_tts
from pydub import AudioSegment

W,H,FPS,DURATION=720,1280,12,90
OUT="output"; os.makedirs(OUT,exist_ok=True)
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font=ImageFont.truetype(FONT,27)
scenes=[
(0,7,"The house knew his name.","Ethan approaches the abandoned house. A silhouette watches from upstairs."),
(7,14,"Ethan, don't go in.","Mia runs in front of him and warns him to stay away."),
(14,21,"I just want to look.","Ethan turns away from Mia and walks toward the entrance."),
(21,28,"The door opened by itself.","The front door swings open. Ethan pauses, then steps inside."),
(28,35,"Someone was waiting.","Ethan walks down a dark hallway as the lights flicker."),
(35,42,"I've been waiting, son.","An old man steps from the shadows and raises one hand."),
(42,49,"Do I know you?","Ethan recoils while the old man slowly approaches."),
(49,56,"Look at the pictures.","The old man points to framed family photographs."),
(56,63,"That's me...","Ethan recognizes his own face in every photograph."),
(63,70,"I'm your father.","The old man reveals the truth, then vanishes."),
(70,80,"Welcome home.","Ethan faces a mirror. His reflection smiles and moves independently."),
(80,90,"To be continued.","A second Ethan appears upstairs as the camera pulls away.")
]
def draw_avatar(d,x,y,kind,t,s=1):
    skin=(222,174,130)
    if kind=="Ethan": shirt,pants,hair=(42,105,190),(28,34,52),(25,22,24)
    elif kind=="Mia": shirt,pants,hair=(178,48,57),(34,35,43),(91,54,35)
    else: shirt,pants,hair=(76,56,44),(42,35,31),(145,145,145)
    bob=math.sin(t*5)*3*s; swing=math.sin(t*7)*13*s
    def r(a,b,c,e,col,outline=(12,12,18)):
        d.rectangle((int(a),int(b),int(c),int(e)),fill=col,outline=outline,width=max(1,int(2*s)))
    r(x-27*s,y-112*s+bob,x+27*s,y-57*s+bob,skin)
    r(x-30*s,y-123*s+bob,x+30*s,y-108*s+bob,hair)
    r(x-27*s,y-57*s+bob,x+27*s,y+18*s+bob,shirt)
    r(x-16*s,y-91*s+bob,x-9*s,y-84*s,(18,18,20),None); r(x+9*s,y-91*s+bob,x+16*s,y-84*s,(18,18,20),None)
    r(x-23*s,y+18*s+bob,x-5*s,y+83*s,pants); r(x+5*s,y+18*s+bob,x+23*s,y+83*s,pants)
    d.line((x-23*s,y-45*s+bob,x-45*s,y-4*s+bob+swing),fill=skin,width=max(4,int(12*s)))
    d.line((x+23*s,y-45*s+bob,x+45*s,y-4*s+bob-swing),fill=skin,width=max(4,int(12*s)))
def make_frame(t,idx):
    im=Image.new("RGB",(W,H),(10,14,25)); d=ImageDraw.Draw(im)
    # Moving star field and moon create subtle camera/parallax movement.
    d.ellipse((520-int(t*0.3),75,615-int(t*0.3),170),fill=(185,197,214))
    for k in range(32):
        x=(k*83+int(t*5))%W; y=(k*47)%400
        d.ellipse((x,y,x+3,y+3),fill=(170,180,205))
    d.rectangle((0,850,W,H),fill=(20,33,31))
    if idx<4:
        d.polygon([(105,480),(350,285),(600,480)],fill=(30,31,43),outline=(105,110,125))
        d.rectangle((145,475,555,850),fill=(48,48,60),outline=(120,120,135),width=5)
        d.rectangle((315,650,410,850),fill=(22,20,25),outline=(125,105,85),width=4)
        d.rectangle((425,510,500,610),fill=(17,29,45),outline=(140,145,155),width=4)
        local=t-scenes[idx][0]; ex=min(300,80+local*29)
        draw_avatar(d,ex,930,"Ethan",t,1.1)
        if idx in (1,2): draw_avatar(d,440,930,"Mia",t,1.0)
        if idx==0: d.rectangle((450,520,478,595),fill=(4,5,10))
        if idx==3: d.rectangle((315,650,410,850),fill=(92,72,48))
    else:
        d.rectangle((0,0,W,H),fill=(13,15,24))
        d.polygon([(0,0),(720,0),(570,1280),(150,1280)],fill=(37,35,43))
        for k in range(5):
            yy=230+k*190
            d.line((80,yy,640,yy),fill=(68,61,64),width=4)
            d.rectangle((95,yy-70,175,yy+20),fill=(65,48,43),outline=(150,125,96),width=3)
        draw_avatar(d,205+min(95,(t-scenes[idx][0])*5),1010,"Ethan",t,1)
        if idx in (5,6,7,9): draw_avatar(d,520,850,"Old",t,1)
        if idx in (7,8):
            for k in range(3):
                x=340+k*95
                d.rectangle((x,330,x+65,435),fill=(87,69,54),outline=(204,180,135),width=4)
                d.rectangle((x+9,340,x+56,425),fill=(26,36,49))
        if idx==10:
            d.rectangle((385,280,650,930),fill=(68,84,96),outline=(190,195,205),width=7)
            draw_avatar(d,515,850,"Ethan",t+2.4,.9)
        if idx==11:
            d.rectangle((430,180,540,380),fill=(4,5,11),outline=(130,130,145),width=5)
            draw_avatar(d,485,390,"Ethan",t,.68)
    # Caption title panel, cinematic letterbox and progress bar.
    d.rectangle((0,0,W,78),fill=(0,0,0))
    d.rectangle((0,H-165,W,H),fill=(0,0,0))
    title=scenes[idx][2].upper()
    box=d.textbbox((0,0),title,font=font); d.text(((W-(box[2]-box[0]))//2,H-137),title,font=font,fill=(255,242,218),stroke_width=2,stroke_fill=(0,0,0))
    d.rectangle((0,H-9,W,H),fill=(45,45,55)); d.rectangle((0,H-9,int(W*t/DURATION),H),fill=(210,170,105))
    return im
async def tts_all():
    for i,(_,_,line,_) in enumerate(scenes):
        await edge_tts.Communicate(line,"en-US-GuyNeural",rate="-3%").save(f"{OUT}/line_{i:02}.mp3")
asyncio.run(tts_all())
# Fit each natural neural line to its scene slot with trailing silence.
audio=AudioSegment.silent(duration=0)
for i,(start,end,line,_) in enumerate(scenes):
    clip=AudioSegment.from_file(f"{OUT}/line_{i:02}.mp3")
    slot=(end-start)*1000
    if len(clip)>slot: clip=clip.speedup(playback_speed=min(1.25,len(clip)/slot))
    audio += clip + AudioSegment.silent(duration=max(0,slot-len(clip)))
audio=audio[:DURATION*1000]
audio.export(f"{OUT}/narration.mp3",format="mp3",bitrate="160k")
def stamp(sec): return f"00:{sec//60:02}:{sec%60:02},000"
with open(f"{OUT}/captions.srt","w") as f:
    for n,(a,b,line,_) in enumerate(scenes,1):
        f.write(f"{n}\n{stamp(a)} --> {stamp(b)}\n{line}\n\n")
cmd=["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",f"{OUT}/narration.mp3",
"-vf",f"scale=1080:1920:flags=lanczos,subtitles={OUT}/captions.srt:force_style='FontName=DejaVu Sans,FontSize=24,Outline=2,Shadow=1,Alignment=2,MarginV=90'",
"-t",str(DURATION),"-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k",f"{OUT}/episode_001_90s.mp4"]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
try:
    for n in range(DURATION*FPS):
        t=n/FPS; idx=max(i for i,x in enumerate(scenes) if x[0]<=t)
        p.stdin.write(make_frame(t,idx).tobytes())
finally: p.stdin.close()
if p.wait()!=0: raise SystemExit("FFmpeg render failed")
