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
        self.button_frame = Frame(self.root)
        # self.button_frame.pack(side=BOTTOM, fill=X) 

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


        self.label.grid_forget()

        self.label = Label(self.root, image=self.OpneImageList[img_no-1])
        self.label.grid(row=1, column=0, columnspan=3)

        if img_no == len(self.OpneImageList):
            button_forward = Button(self.root, text="Forward", state=DISABLED)
        else:
            button_forward = Button(self.root, text="forward", command=lambda: self.forward(img_no+1))

        self.button_back = Button(self.root, text="Back",
                         command=lambda: self.back(img_no-1))

        self.button_exit = Button(self.root, text="Exit",
                     command=self.root.quit)

        if img_no == 1:
            self.button_back = Button(self.root, text="Back", state=DISABLED)

        self.button_back.grid(row=5, column=0)
        button_forward.grid(row=5, column=2)
        self.button_exit.grid(row=5, column=1)

        self.GetMoreImages(1)

    def back(self, img_no):


        self.label.grid_forget()

        self.label = Label(image=self.OpneImageList[img_no - 1])
        self.label.grid(row=1, column=0, columnspan=3)

        if img_no == 1:
            self.button_back = Button(self.root, text="Back", state=DISABLED)
        else:
            self.button_back = Button(self.root, text="Back",
                         command=lambda: self.back(img_no - 1))

        self.button_forward = Button(self.root, text="forward",
                            command=lambda: self.forward(img_no + 1))
        self.button_exit = Button(self.root, text="Exit",
                     command=self.root.quit)

        self.button_back.grid(row=5, column=0)
        button_forward.grid(row=5, column=2)
        self.button_exit.grid(row=5, column=1)


    def start(self):
        self.GetMoreImages(5)
        self.label = Label(self.root, image=self.OpneImageList[0])
        self.label.grid(row=1, column=0, columnspan=3)
        # self.label.pack()

        button_back = Button(self.root, text="Back",
                         command=lambda: self.back(1))
        button_exit = Button(self.root, text="Exit",
                     command=self.root.quit)
        button_forward = Button(self.root, text="Forward",
                        command=lambda: self.forward(1))

        button_back.grid(row=5, column=0)
        button_exit.grid(row=5, column=1)
        button_forward.grid(row=5, column=2)


def main():
    app = ImageViewer()
    app.start()

    app.root.mainloop()


if __name__ == "__main__":
    main()
