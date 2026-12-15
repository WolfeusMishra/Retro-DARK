#!/usr/bin/env python
# coding: utf-8

# In[1]:


import os
import shutil
import tkinter as tk
from tkinter import filedialog

def organize_files(source_folder):
    file_types = {
        'Audio': ['.mp3', '.wav', '.flac'],
        'Video': ['.mp4', '.mkv', '.avi'],
        'Documents': ['.pdf', '.docx', '.txt'],
        'Images': ['.jpg', '.jpeg', '.png', '.gif'],
        'Spreadsheets': ['.xlsx', '.csv'],
        'Presentations': ['.pptx'],
        'Archives': ['.zip', '.rar', '.7z'],
        'Code': ['.py', '.java', '.cpp', '.h', '.c', '.html', '.css', '.js'],
        'Executable': ['.exe', '.dll'],
        'Fonts': ['.ttf', '.otf'],
        'Backup': ['.bak'],
        'Databases': ['.db', '.sqlite', '.sql'],
        'Torrents': ['.torrent'],
        'Ebooks': ['.epub', '.mobi'],
        'Fonts': ['.ttf', '.otf'],
        'Logs': ['.log'],
        'Scripts': ['.sh', '.bash'],
        'Documents': ['.doc', '.docx'],
        'PDFs': ['.pdf'],
        'Compressed': ['.zip', '.rar'],
        'Text Files': ['.txt'],
        'Web Files': ['.html', '.css', '.js'],
        'XML Files': ['.xml'],
        'JSON Files': ['.json'],
        'Data Files': ['.csv', '.dat'],
        'Spreadsheets': ['.xlsx', '.xls'],
        'Presentations': ['.pptx', '.ppt'],
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
        'Videos': ['.mp4', '.avi', '.mkv'],
        'Audio': ['.mp3', '.wav', '.ogg'],
        'Code': ['.py', '.java', '.cpp'],
        'Archives': ['.zip', '.rar', '.7z'],
        'Fonts': ['.ttf', '.otf'],
        'Web Development': ['.html', '.css', '.js'],
        'Documents': ['.doc', '.docx', '.pdf'],
        'Excel Files': ['.xlsx', '.xls'],
        'PowerPoint Files': ['.pptx', '.ppt'],
        'Text Files': ['.txt'],
        'Config Files': ['.ini', '.cfg'],
        'Scripts': ['.sh', '.bat'],
        'Batch Files': ['.bat', '.cmd'],
        'Shell Scripts': ['.sh'],
        'Database Files': ['.db', '.sql'],
        'Torrents': ['.torrent'],
        'Ebooks': ['.pdf', '.epub', '.mobi'],
        'Installers': ['.exe', '.msi'],
        'Logs': ['.log'],
        'Temp Files': ['.tmp'],
        'Images': ['.jpg', '.jpeg', '.png'],
        'Videos': ['.mp4', '.mkv', '.avi'],
        'Audio': ['.mp3', '.wav'],
        'Compressed Files': ['.zip', '.rar', '.tar', '.gz'],
        'Virtual Machines': ['.vdi', '.vmwarevm', '.vbox'],
        'CAD Files': ['.dwg', '.dxf'],
        'Gaming': ['.exe', '.iso'],
        'Spreadsheets': ['.xlsx', '.csv'],
        'Vector Graphics': ['.svg', '.ai'],
        '3D Models': ['.obj', '.stl'],
        'Source Code': ['.py', '.cpp', '.java'],
        
    }

    for filename in os.listdir(source_folder):
        if os.path.isfile(os.path.join(source_folder, filename)):
            file_extension = os.path.splitext(filename)[1].lower()

            destination_folder = None
            for category, extensions in file_types.items():
                if file_extension in extensions:
                    destination_folder = os.path.join(source_folder, category)
                    break

            if destination_folder:
                if not os.path.exists(destination_folder):
                    os.makedirs(destination_folder)
                destination = os.path.join(destination_folder, filename)
                if not os.path.exists(destination):
                    shutil.move(os.path.join(source_folder, filename), destination)

    return "Files organized successfully!"

def organize_button_clicked():
    source_folder = filedialog.askdirectory(
        title='Select a folder to organize',
        mustexist=True
    )

    if source_folder:
        result_label.config(text="Organizing...")
        result_message = organize_files(source_folder)
        result_label.config(text=result_message)



def main():
    global result_label
    root = tk.Tk()
    root.title("DARK File Organizer")
    root.geometry("996x664")
    root.configure(bg="black")


    title_label = tk.Label(root, text="DARK File Organizer", font=("Helvetica", 24), fg="white", bg="black")
    title_label.pack(pady=20)

    organize_button = tk.Button(root, text="Organize Files", command=organize_button_clicked, font=("Helvetica", 18))
    organize_button.pack()

    result_label = tk.Label(root, text="", font=("Helvetica", 14), fg="white", bg="black")
    result_label.pack(pady=20)


    root.mainloop()


if __name__ == "__main__":
    main()
