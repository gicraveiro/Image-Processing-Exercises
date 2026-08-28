
import numpy as np
import imageio
import matplotlib.pyplot as plt

A = np.zeros(10)

print (A)

A[0] = 3

A[5] = 1

print(A)

for element in A:
	print (element)

A[:4] = 6
print(A)

filename1 = str(input())
filename2 = str(input())

img1 = imageio.imread(filename1)
img2 = imageio.imread(filename2)

print(type(img1))
print(img1.shape)
print(img2.shape)

plt.show(img1), cmap="gray")

plt.show(img2), cmap="gray")

size1 = img1.shape
size2 = img2.shape
assert size1 == size2

img_sub = np.zeros(size1, dtype=float)

for x in range(size1[0]):
	for y in range(size1[1]):
		img_sub[x,y] = float(img1[x,y]) - float(img2[x,y])

plt.imshow(img_sub, cmap="gray")
plt.colorbar()

print("Min value", np.min(img_sub))
print("Max value", np.max(img_sub))

imax = np.max(img_sub)
imin = np.min(img_sub)

img_sub_norm = (img_sub - imin)/(imax-imin)

plt.imshow(img_sub_norm, cmap="gray")
plt.colorbar()

img_sub_norm = (img_sub_norm*255).astype(np.uint8)

plt.imshow(img_sub_norm, cmap="gray")
plt.colorbar()

imageio.imwrite("diff_nums.jpg", img_sub_norm)