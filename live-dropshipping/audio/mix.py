# Voix (découpée par scène) + musique en boucle + effets -> sortie/mix.wav ; volume de la voix -> audio/env.js
import json, os, subprocess, sys, wave
import numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,"audio")
import sfxlib as L
SR=48000; D=80; DEBUT=72;  # scènes 1 à 10 ; la vidéo démarre à DEBUT (l'intro est la scène 10)
N=SR*D
def load(p,ch): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac",str(ch),"-ar",str(SR),"-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).astype(float)
PRIX="prix" in sys.argv  # python3 audio/mix.py prix -> version avec le tarif
CUT=json.load(open("audio/coupes-prix.json" if PRIX else "audio/coupes.json")); vx=load("audio/voix.mp3",1)[:,0]; v=np.zeros(N)
for k,(a,b,*src) in enumerate(CUT):
    s=(load(src[0],1)[:,0] if src else vx)[int(a*SR):int(b*SR)].copy(); f=int(.02*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    i=int((k*8+.2)*SR); assert s.size<7.6*SR,(k,s.size/SR); v[i:i+s.size]+=s
v/=abs(v).max()
env=np.array([np.sqrt(np.mean(v[int(i/30*SR):int((i+1)/30*SR)]**2)) for i in range(D*30)]); env/=np.percentile(env[env>.02],92)
open("audio/env.js","w").write("window.ENV="+json.dumps([round(float(min(1,e)),2) for e in env]))
sp=np.convolve(np.r_[env[-8:],env,env[:8]]>.08,np.ones(9)/9,"same")[8:-8]; sp=np.interp(np.arange(N)/SR,np.arange(D*30)/30,np.clip(sp*2,0,1))
mu=load("sortie/fond.wav",2); fx=np.zeros(N)
def stamp():
    s=L.thud()*.8; c=L.band_noise(.05,lambda t:1800,1.4)*L.env(.05,.001,tau=.01); s[:c.size]+=c*.7; return s
S=dict(pop=L.pop,stamp=stamp,ding=lambda:L.ding(2),notif=L.notif,whoosh=lambda:L.whoosh(.7),tick=L.tick,card=L.card,reveal=L.reveal)
CUES=[("whoosh",k*8+7.05,-24) for k in range(10)]+[("stamp",2.85,-13),("pop",3.95,-19),("pop",4.4,-19),("pop",4.85,-19),("tick",10.35,-12),("ding",10.45,-20),("notif",12.5,-18),
 ("card",16.5,-19),("whoosh",19.3,-20),("pop",20.5,-19),("whoosh",25.1,-20),("ding",28.8,-19)]+([("card",34.35,-20),("pop",35.55,-19),("stamp",36.7,-15),("ding",36.8,-19)] if PRIX else [("pop",t,-21) for t in (33.3,33.95,34.85,35.65)]+[("stamp",38.2,-15)])+[("notif",40.6,-20),("notif",41.5,-20),("notif",42.4,-20),("stamp",43.55,-15),
 ("ding",49.75,-20),("ding",51.3,-20),("ding",52.55,-20)]+[("pop",56.85+i*.16,-21) for i in range(5)]+([("stamp",58.8,-15),("ding",58.95,-19)] if PRIX else [("reveal",57.8,-22)])+[("pop",t,-18) for t in (65.35,65.75,66.15)]+[("card",66.3,-18),("stamp",67.85,-15),("ding",68,-19),("notif",73.4,-20),("pop",74.6,-19),("ding",76.7,-18)]
for n,t,g in CUES:
    s=np.asarray(S[n](),float); s=L.lowpass(s,6000); s=s/abs(s).max()*10**(g/20); np.add.at(fx,(int(t*SR)+np.arange(s.size))%N,s)
r=lambda x:np.sqrt(np.mean(x**2)); vr=r(v[abs(v)>.05])
mix=v[:,None]+fx[:,None]*1.0+mu*(vr/r(mu))*10**(-17/20)*(1-.45*sp)[:,None]
mix=np.roll(mix,-DEBUT*SR,axis=0)
with wave.open("sortie/mix.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix/abs(mix).max()*.95,-1,1)*32767).astype("<i2").tobytes())
