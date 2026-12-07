import image_blur as ib
import numpy as np

def img_miniature(img):
    mini = img.copy()

    rps = mini.shape[0] // 4
    
    #chose 4 sections as I am using the keys picture and would like to blur all but a bit of the water and the beginnning of the bridge
    #So one to blur the beach, the clear water bridge section, and then the sky and sea, as well as the bridge blurring at two different levels
    sec1 = mini[:rps]
    sec2 = mini[rps:2* rps]
    sec3 = mini[2 * rps:3*rps]
    sec4 = mini[3*rps:]
    
    sec1[0:] = ib.img_blur(sec1, np.ones((5, 5)))
    sec2[0:] = ib.img_blur(sec2, np.ones((4, 4)))
    sec3[0:] = ib.img_blur(sec3, np.ones((1, 1)))
    sec4[0:] = ib.img_blur(sec4, np.ones((3, 3)))

    return mini



def main():
    mini_img = img_miniature(ib.image_load("florida-keys-800-480.jpg"))
    
    ib.image_save("mini_keys.jpg", mini_img)

main()