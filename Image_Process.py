from PIL import Image,ImageFilter
import sys
import os

def apply_filter(image,choice):
    if choice == "blur":
        image.filter(ImageFilter.BLUR).save('Outputs/blur.png')
        print("Image blurred!")
    elif choice=="emboss":
        image.filter(ImageFilter.EMBOSS).save('Outputs/emboss.png')
        print("Image embossed!")
    elif choice=="contour":
        image.filter(ImageFilter.CONTOUR).save('Outputs/contour.png')
        print("Image contoured!")
    elif choice=="custom":
        kernal=[-1, -1, -1,
            -1,  8, -1,
            -1, -1, -1]
        custom=ImageFilter.Kernel((3,3),kernal,scale=None)
        image.filter(custom).save('Outputs/custom.png')
        print("Applyed custom edge detection filter!")
    elif choice=="all":
        image.filter(ImageFilter.BLUR).save('Outputs/blur.png')
        image.filter(ImageFilter.EMBOSS).save('Outputs/emboss.png')
        image.filter(ImageFilter.CONTOUR).save('Outputs/contour.png')
        kernal = [-1, -1, -1,
                  -1, 8, -1,
                  -1, -1, -1]
        custom = ImageFilter.Kernel((3, 3), kernal, scale=None)
        image.filter(custom).save('Outputs/custom.png')
        print("Applyed All filters!")
    else:
        print("Unknown filter!")

if __name__ == '__main__':
    if len(sys.argv)<3:
        print("Usage: python Image_Process.py <image path> <filter>")
        print("Filters:blur, emboss, contour, custom, all")
    else:
        image_path = sys.argv[1]
        filter=sys.argv[2]
        image=Image.open(image_path)
        apply_filter(image,filter)


