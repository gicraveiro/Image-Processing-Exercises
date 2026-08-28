import imageio 
from PIL import Image
import numpy as np

def resize_background2(background, M, N, C):
    #background_resized = Image.open(background)
    background_resized = np.zeros((N, M, C))
    #for i in range(C):
    #    background_resized[:, :, i] = np.resize(background[:, :, i], (N, M))
         #background_resized[:,:,i] = background.resize(background[:,:,i],(N,M))
         #background_resized = background.thumbnail((N,M))
    background_resized = background.resize((N,M))
    #background_resized = background.thumbnail((N,M))


    return background_resized

def resize_thumbnail(background, N, M, C):

    background_resized = np.zeros((N,M,C))
    background_resized = background.resize((N,M))
    
    return background_resized

filename = str(input()).rstrip()#reads Image File
bg_name = str(input()).rstrip()#reads Image File

img = imageio.imread(filename)
bg = Image.open(bg_name)
#bg = imageio.imread(filename)

N,M,C = img.shape

bg_changed = resize_background(bg, M, N, C)
#bg_changed2 = resize_thumbnail(bg, M, N, C)

imageio.imwrite("bg_teste.jpg",bg_changed)
#imageio.imwrite("bg_test_thumb",bg_changed2)