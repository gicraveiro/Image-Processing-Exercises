import imageio
import matplotlib.pyplot as plt
#from PIL import Image
import numpy as np
#from resizeimage import resizeimage

def resizeBackground(background,N,M):
	background_resized = np.resize(background,(N,M))
	#background_resized = resizeimage.resize_contain(background,[N,M])
	return background_resized

background = imageio.imread("bg_fogo.jpg")
artist = imageio.imread("girl1.jpg")
N, M, color = artist.shape
a, b, color2 = background.shape
print (N,M,a,b)

new_background = resizeBackground(background,N,M)
#lorde = resizeBackground(artist,N,M)

N_new, M_new, color = artist.shape

print(new_background.shape)
a_new, b_new = new_background.shape

print (N_new,M_new,a_new,b_new)



#def resizeBackground(background,N,M):
#    background_resized = np.resize(background,(N,M))
#    return background_resized

#        N, M = img.shape
#    background = resizeBackground(background,N,M)