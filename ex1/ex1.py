# Giovana Meloni Craveiro
# 9791264
# SCC0251_Turma01_1Sem_2020 - Image Processing 
# Assignment1 - Intensity Transformations
#
#

import numpy as np 
import imageio
import matplotlib.pyplot as plt

filename1 = str(input())

img1 = imageio.imread(filename1)

plt.imshow(img1, cmap="gray")