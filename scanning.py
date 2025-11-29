import os, json, string
class scanner():
    def __init__(self):

        drives = []
        for letter in string.ascii_uppercase:
            drive = f"{letter}:\\"
            if os.path.exists(drive):
                drives.append(drive)

        self.ToBeScanned = drives
        self.Scanned = []
        self.Files = []

        self.Scanning()

    def Scanning(self):
        while len(self.ToBeScanned) != 0:


            ItemBeingScanned = self.ToBeScanned.pop(0)
            self.CanAppend()



            folders = os.listdir(ItemBeingScanned)
            SortedFiles = self.Sorter(ItemBeingScanned, folders) # folders[0] files[1]
            try:
                print (ItemBeingScanned, len(SortedFiles[0]), len(SortedFiles[1]))
                self.MoreFolders(ItemBeingScanned, SortedFiles[0])
                self.MoreFiles(ItemBeingScanned, SortedFiles[1])
                self.Scanned.append(ItemBeingScanned)
            except:
                pass
            self.CanAppend()

        self.SaveToFile()
        self.print()

    def MoreFolders(self, HeadDir, FoldersNames):

        while len(FoldersNames) != 0:
            Folder = FoldersNames.pop(0)
            path = os.path.join(HeadDir, Folder)

            self.CanAppend()
            self.ToBeScanned.append(path)

    def MoreFiles(self, HeadDir, FilesNames):
        while len(FilesNames) != 0:
            File = FilesNames.pop(0)
            path = os.path.join(HeadDir, File)
            self.Files.append(path)

    def Sorter(self, HeadDir, SortList): # gives a list of the folders then files
        folders = []
        files = []
        while len(SortList) != 0:
            item = SortList.pop(0)
            itemTest = os.path.join(HeadDir, item)
            try:
                os.listdir(itemTest)
                folders.append(item)
                
            except Exception as e:
                files.append(item)

        return [folders, files] 

    def CanAppend(self):
        return
        if self.ToBeScanned:
            pass
        else:
            self.ToBeScanned = []

    def print(self):
        for i in self.Files :
            print (i)

    def SaveToFile(self):
        with open("JsonDump\\folders.json", "w") as f:
            import json
            json.dump(self.Scanned, f)

        with open("JsonDump\\files.json", "w") as f:
            import json
            json.dump(self.Files, f)

scanner()




