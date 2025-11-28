# importing the tkinter module and PIL that
# is pillow module
from tkinter import *

from PIL import ImageTk, Image
import json, random

class ImageViewer:
    def __init__(self):
        # Calling the Tk (The initial constructor of tkinter)
        self.root = Tk()

        # We will make the title of our app as Image Viewer
        self.root.title("Image Viewer")

        # The geometry of the box which will be displayed
        # on the screen
        self.root.geometry("700x700")
        self.BaseButtonFrame = Frame(self.root)
        self.BaseButtonFrame.pack(side=BOTTOM, fill=X) 

        # Adding the images using the pillow module which
        # has a class ImageTk We can directly add the
        # photos in the tkinter folder or we have to
        # give a proper path for the images
        with open("JsonDump\\images.json", "r") as f:
            self.ImageList = json.load(f)

        self.LoadedImageCount = 0
        self.OpneImageList = [False]*len(self.ImageList)
        print(len(self.OpneImageList))

    def GetMoreImages(self, wanted):
        oldCount = self.LoadedImageCount
        while len(self.ImageList) != 0:
            i = self.ImageList.pop(random.randint(0, len(self.ImageList)))
            try:
                print("loading images", self.LoadedImageCount)
                NewImage = Image.open(i)

                NewImage = ImageTk.PhotoImage(NewImage.resize((700, int(700 * NewImage.height / NewImage.width))))

                self.OpneImageList[self.LoadedImageCount] = NewImage
                self.LoadedImageCount+= 1
            except Exception as e:
                print(e)

            if self.LoadedImageCount-oldCount == wanted:
                break
        
        


    def forward(self, img_no):


        self.label.pack_forget()

        self.label = Label(self.root, image=self.OpneImageList[img_no-1])
        self.label.pack(anchor="center")


        self.BaseButtonFrame.pack_forget()
        self.BaseButtonFrame = Frame(self.root)
        self.BaseButtonFrame.pack(side=BOTTOM, fill=X) 
        self.button_forward = Button(self.BaseButtonFrame, text="Forward", command=lambda: self.forward(img_no+1), state=DISABLED if img_no == len(self.OpneImageList) else NORMAL )
        self.button_exit = Button(self.BaseButtonFrame, text="Exit", command=self.root.quit)
        self.button_back = Button(self.BaseButtonFrame, text="Back", command=lambda: self.back(img_no-1), state=DISABLED if img_no == 1 else NORMAL)
        self.button_back.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.button_exit.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.button_forward.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)

        self.GetMoreImages(1)

    def back(self, img_no):


        self.label.pack_forget()

        self.BaseButtonFrame.pack_forget()
        self.BaseButtonFrame = Frame(self.root)
        self.BaseButtonFrame.pack(side=BOTTOM, fill=X) 
        
        self.label = Label(image=self.OpneImageList[img_no - 1])
        self.label.pack(anchor="center")


        self.button_forward = Button(self.BaseButtonFrame, text="Forward", command=lambda: self.forward(img_no+1), state=DISABLED if img_no == len(self.OpneImageList) else NORMAL )
        self.button_exit = Button(self.BaseButtonFrame, text="Exit", command=self.root.quit)
        self.button_back = Button(self.BaseButtonFrame, text="Back", command=lambda: self.back(img_no-1), state=DISABLED if img_no == 1 else NORMAL)


        self.button_back.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.button_exit.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.button_forward.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)


    def start(self):
        self.GetMoreImages(5)
        self.label = Label(self.root, image=self.OpneImageList[0])
        self.label.pack(anchor="center")

        self.button_back = Button(self.BaseButtonFrame, text="Back", command=lambda: self.back(1))
        self.button_exit = Button(self.BaseButtonFrame, text="Exit", command=self.root.quit)
        self.button_forward = Button(self.BaseButtonFrame, text="Forward", command=lambda: self.forward(1))

        self.button_back.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.button_exit.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.button_forward.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)


def main():
    app = ImageViewer()
    app.start()

    app.root.mainloop()


if __name__ == "__main__":
    main()
