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
        self.root.state("zoomed")
        self.BaseButtonFrame = Frame(self.root)
        self.BaseButtonFrame.pack(side=BOTTOM, fill=X) 

        # Adding the images using the pillow module which
        # has a class ImageTk We can directly add the
        # photos in the tkinter folder or we have to
        # give a proper path for the images
        with open("JsonDump\\images.json", "r") as f:
            self.ImageList = json.load(f)

        self.ReadIgnoredFiles()
        self.LoadedImageCount = 0
        self.OpneImageList = [False]*len(self.ImageList)
        print(len(self.OpneImageList))

    def ReadIgnoredFiles(self):
        try:
            with open("JsonDump\\IgnoredFiles.json", "r") as f:
                self.ignoreFileList = json.load(f)
                print (self.ignoreFileList)
        except:
            with open("JsonDump\\IgnoredFiles.json", "w") as f:
                json.dump([], f)

    def AddIgnoredFiles(self, file):
        FileDir = self.OpneImageList[file][1]
        print ("adding ignore file", FileDir)
        self.ignoreFileList.append(FileDir)

        # print (self.ignoreFileList)
        with open("JsonDump\\IgnoredFiles.json", "w") as f:
            json.dump(self.ignoreFileList, f)
        
        oldCount = self.LoadedImageCount
        self.LoadedImageCount = 0
        self.GetMoreImages(oldCount)
        self.ButtonPress(file)

    def GetMoreImages(self, wanted):
        oldCount = self.LoadedImageCount
        while len(self.ImageList) != 0:
            i = self.ImageList.pop(0)
            if i not in self.ignoreFileList:
                # print (i)
                self.LoadImage(i)

            if self.LoadedImageCount-oldCount == wanted:
                break


    def LoadImage(self, i):
        try:
            # print("loading images", self.LoadedImageCount)
            
            NewImage = Image.open(i)

            MaxImageWidth = 1200
            MaxImageHight = 800

            if NewImage.height > MaxImageHight:
                ScaleFactor = MaxImageHight / NewImage.height # dont remove this im not sure why but it wont work if you condence it 
                NewImage = ImageTk.PhotoImage(
                    NewImage.resize((int(NewImage.width * ScaleFactor), MaxImageHight))
                )

            elif NewImage.width > MaxImageWidth:
                ScaleFactor = MaxImageWidth / NewImage.width # dont remove this im not sure why but it wont work if you condence it 
                NewImage = ImageTk.PhotoImage(
                    NewImage.resize((MaxImageWidth, int(NewImage.height * ScaleFactor)))
                )

            else:
                NewImage = ImageTk.PhotoImage(NewImage)

            self.OpneImageList[self.LoadedImageCount] = [NewImage, i]
            self.LoadedImageCount += 1

        except:
            pass


    def ButtonPress(self, ViewedImageNum):

        try:
            self.ActiveImage.place_forget()
            self.LabelButtons.pack_forget()
            self.ControlButtons.pack_forget()
            self.ActiveImageText.place_forget()
        except:
            pass


        try:
            self.ActiveImage = Label(self.root, image=self.OpneImageList[ViewedImageNum-1][0])
            self.ActiveImage.place(relx=0.0, rely=0.0, anchor="nw")
            self.ActiveImageText = Label(self.root, text=self.OpneImageList[ViewedImageNum-1][1])
            self.ActiveImageText.place(relx=0.0, rely=0.0, anchor="nw")
            print ("viewing", self.OpneImageList[ViewedImageNum-1][1])
        except Exception as e:
            print ("unable to find image", e)
            # print(self.OpneImageList[ViewedImageNum-1])



        self.LabelButtons = Frame(self.root, width=500)
        self.LabelButtons.pack(side="right",  anchor="ne") 
        
        self.Ignore = Button(self.LabelButtons, text="Ignore", command=lambda: self.AddIgnoredFiles(ViewedImageNum-1))
        self.Ignore.pack(side=TOP, anchor=N)
        

        self.ControlButtons = Frame(self.root)
        self.ControlButtons.pack(side=BOTTOM, fill=X) 
        
        self.BackButton = Button(self.ControlButtons, text="Back", command=lambda: self.ButtonPress(ViewedImageNum-1), state=DISABLED if ViewedImageNum == 1 else NORMAL)
        self.BackButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)
        
        self.ExitButton = Button(self.ControlButtons, text="Exit", command=self.root.quit)
        self.ExitButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)

        self.FWDButton = Button(self.ControlButtons, text="Forward", command=lambda: self.ButtonPress(ViewedImageNum+1), state=DISABLED if ViewedImageNum == len(self.OpneImageList) else NORMAL )
        self.FWDButton.pack(side=LEFT, padx=5, pady=5, expand=True, fill=X)


        self.GetMoreImages(1)


    def start(self):
        self.GetMoreImages(5)
        print (self.LoadedImageCount)

        self.ButtonPress(1)


def main():
    app = ImageViewer()
    app.start()

    app.root.mainloop()


if __name__ == "__main__":
    main()
