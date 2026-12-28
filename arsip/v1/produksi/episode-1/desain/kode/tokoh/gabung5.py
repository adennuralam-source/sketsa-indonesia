"""Gabungkan Lembar 5a sampai 5d jadi satu gambar"""
import cv2,numpy as np
P='lembar/Lembar-'; a,b,c,d=[cv2.imread(P+n+'.png') for n in('5a-Pose-Adegan-6-11','5b-Pose-Adegan-12-17','5c-Pose-Adegan-18-20','5d-Tempat-Baru')]
k3=np.vstack([c,d]); H=max(a.shape[0],b.shape[0],k3.shape[0]); f=lambda i:cv2.copyMakeBorder(i,0,H-i.shape[0],0,0,cv2.BORDER_CONSTANT,value=a[2,2].tolist()); g=np.hstack([f(a),f(b),f(k3)]); cv2.imwrite(P+'5-Pose-dan-Tempat-Adegan-6-20.png',g); print(g.shape,[i.shape[0] for i in(a,b,k3)])
