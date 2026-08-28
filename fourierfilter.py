# Giovana Meloni Craveiro
# 9791264
# SCC0251_Turma01_1Sem_2020 - Image Processing 
# Short Assignment 1 - Filtering in Fourier Domain (attendance)
#

import numpy as np
import imageio
import warnings

imagename = str(input()).rstrip()

image = imageio.imread(imagename)

T = float(input())

#DFT2D

F = np.zeros(image.shape,dtype=np.complex64)
n,m = image.shape[0:2]

x = np.arange(n) # transforms x in an array with all n values so as x is ready and no loop is necessary

for u in np.arange(n):
	for v in np.arange(m):
		for y in np.arange(m):
		    F[u,v] += np.sum ( image[:,y] * np.exp ( (-1j*2*np.pi) * (((u*x)/n) + ((v*y)/m)) ))

F = F/np.sqrt(n*m)
peak2 = 0

#FIND THE SECOND PEAK

for u in np.arange(n):
	for v in np.arange(m):
		if abs(F[u,v]) > peak2 and (u!=0 or v!=0):
			peak2 = abs(F[u,v])

limit = peak2*T
counter = 0

for u in np.arange(n):
	for v in np.arange(m):
		if abs(F[u,v]) < limit:
			F[u,v] = 0
			counter = counter + 1

#INVERSE -- INPUT IS FOURIER TRANSFORM OF THE IMAGE AND SIGNAL IS POSITIVE

InvF = np.zeros(F.shape,dtype=np.complex64)
n,m = F.shape[0:2]

x = np.arange(n) # transforms x in an array with all n values so as x is ready and no loop is necessary

for u in np.arange(n):
	for v in np.arange(m):
		for y in np.arange(m):
		    InvF[u,v] += np.sum ( F[:,y] * np.exp ( (1j*2*np.pi) * (((u*x)/n) + ((v*y)/m)) ))

InvF = abs(InvF/np.sqrt(n*m))

warnings.filterwarnings("ignore")

print("Threshold=""%.4f" % limit)
print("Filtered Coefficients=""%d" % counter)
print("Original Mean=""%.2f" % np.mean(image) )
print("New Mean=""%.2f" % np.mean(InvF))