# Data Dictionary C:/Users/benro/OneDrive/School/Spring 2026/CIS3680 - Programming Software Solutions/Group Coding Project/two_airport_ontime_data_dictionary.txt
# Data C:/Users/benro/OneDrive/School/Spring 2026/CIS3680 - Programming Software Solutions/Group Coding Project/two_airport_ontime_data.txt
# Error log C:/Users/benro/OneDrive/School/Spring 2026/CIS3680 - Programming Software Solutions/Group Coding Project/error_log.txt

from breezypythongui import EasyFrame

class FileDialog(EasyFrame):
    """Demonstrates the use of a file dialog."""
    
    def __init__(self):
        """Sets up the window and widgets."""
        EasyFrame.__init__(self, title="Results Tab")
        self.outputArea = self.addTextArea("", row = 0, column = 0, width = 80, height = 15)
        self.addButton(text = "Open Error Log", row = 1, column = 0, command = self.openErrorLog)

    # Event handling method.
    def openErrorLog(self):
        fileErrorLog = "C:/Users/benro/OneDrive/School/Spring 2026/CIS3680 - Programming Software Solutions/Group Coding Project/error_log.txt"
        
        if fileErrorLog != "":
            file = open(fileErrorLog, 'r')
            text = file.read()
            file.close()
            self.outputArea.setText(text)
            self.setTitle("Error Log")

def main():
    """Instantiate and pop up the window."""
    FileDialog().mainloop()

if __name__ == "__main__":
 main()
   

