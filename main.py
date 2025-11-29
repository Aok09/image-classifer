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
            i = self.ImageList.pop(random.randint(0, len(self.ImageList)-1))
            try:
                print("loading images", self.LoadedImageCount)

                NewImage = Image.open(i)

                MaxImageWidth = 1200
                MaxImageHight = 800

                if NewImage.height > MaxImageHight:
                    ScaleFactor = MaxImageHight / NewImage.height
                    NewImage = ImageTk.PhotoImage(
                        NewImage.resize((int(NewImage.width * ScaleFactor), MaxImageHight))
                    )

                elif NewImage.width > MaxImageWidth:
                    ScaleFactor = MaxImageWidth / NewImage.width
                    NewImage = ImageTk.PhotoImage(
                        NewImage.resize((MaxImageWidth, int(NewImage.height * ScaleFactor)))
                    )

                else:
                    NewImage = ImageTk.PhotoImage(NewImage)

                self.OpneImageList[self.LoadedImageCount] = NewImage
                self.LoadedImageCount+= 1
            except Exception as e:
                print(e)

            if self.LoadedImageCount-oldCount == wanted:
                break
        

    def forward(self, ViewedImageNum):

        self.label.pack_forget()

        try:
            self.label = Label(self.root, image=self.OpneImageList[ViewedImageNum-1])
            self.label.pack(anchor="center")
        except Exception as e:
            print (e)
            print(self.OpneImageList[ViewedImageNum-1])


        self.BaseButtonFrame.pack_forget()
        self.BaseButtonFrame = Frame(self.root)
        self.BaseButtonFrame.pack(side=BOTTOM, fill=X) 
        
        self.FWDButton = Button(self.BaseButtonFrame, text="Forward", command=lambda: self.forward(ViewedImageNum+1), state=DISABLED if ViewedImageNum == len(self.OpneImageList) else NORMAL )
        self.ExitButton = Button(self.BaseButtonFrame, text="Exit", command=self.root.quit)
        self.BackButton = Button(self.BaseButtonFrame, text="Back", command=lambda: self.back(ViewedImageNum-1), state=DISABLED if ViewedImageNum == 1 else NORMAL)

        self.BackButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.ExitButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.FWDButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)

        self.GetMoreImages(1)

    def back(self, ViewedImageNum):


        self.label.pack_forget()

        self.BaseButtonFrame.pack_forget()
        self.BaseButtonFrame = Frame(self.root)
        self.BaseButtonFrame.pack(side=BOTTOM, fill=X) 
        
        self.label = Label(image=self.OpneImageList[ViewedImageNum - 1])
        self.label.pack(anchor="center")


        self.FWDButton = Button(self.BaseButtonFrame, text="Forward", command=lambda: self.forward(ViewedImageNum+1), state=DISABLED if ViewedImageNum == len(self.OpneImageList) else NORMAL )
        self.ExitButton = Button(self.BaseButtonFrame, text="Exit", command=self.root.quit)
        self.BackButton = Button(self.BaseButtonFrame, text="Back", command=lambda: self.back(ViewedImageNum-1), state=DISABLED if ViewedImageNum == 1 else NORMAL)


        self.BackButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.ExitButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.FWDButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)


    def start(self):
        self.GetMoreImages(5)
        print (self.LoadedImageCount)
        self.label = Label(self.root, image=self.OpneImageList[0])
        self.label.pack(anchor="center")

        self.BackButton = Button(self.BaseButtonFrame, text="Back", command=lambda: self.back(1))
        self.ExitButton = Button(self.BaseButtonFrame, text="Exit", command=self.root.quit)
        self.FWDButton = Button(self.BaseButtonFrame, text="Forward", command=lambda: self.forward(1))

        self.BackButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.ExitButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        self.FWDButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)


def main():
    app = ImageViewer()
    app.start()

    app.root.mainloop()


if __name__ == "__main__":
    main()
