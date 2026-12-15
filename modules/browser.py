#!/usr/bin/env python
# coding: utf-8

# In[1]:


import sys
from PyQt5.QtCore import QUrl
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QPushButton, QLabel, QFrame, QLineEdit, QHBoxLayout
from PyQt5.QtWebEngineWidgets import QWebEngineView
import requests
from urllib.parse import quote_plus
from .paths import asset

class BrowserApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Privacy Browser")
        self.setGeometry(100, 100, 1280, 720)  # Adjust window size

        # Set the application icon
        self.setWindowIcon(QIcon(str(asset("ico/icons8-internet-100.png"))))

        layout = QVBoxLayout()

        # Set the background image using a QLabel
        background_image = QPixmap(str(asset("img/ui_br_bg.jpg")))
        background_label = QLabel(self)
        background_label.setPixmap(background_image)
        background_label.setGeometry(0, 0, 1280, 720)  # Adjust to the window size
        background_label.lower()

        # Title and Privacy labels with custom fonts
        title_layout = QHBoxLayout()
        title_label = QLabel("DARKSearch")
        title_font = title_label.font()
        title_font.setFamily("Pulpen Snowman")
        title_font.setPointSize(28)
        title_label.setFont(title_font)
        title_label.setStyleSheet("color: white;")
        title_layout.addWidget(title_label)

        title_layout.addSpacing(10)  # Add some spacing between title and privacy label

        privacy_label = QLabel("Privacy Browser")
        privacy_font = privacy_label.font()
        privacy_font.setPointSize(10)
        privacy_label.setFont(privacy_font)
        privacy_label.setStyleSheet("color: gray;")
        title_layout.addWidget(privacy_label)

        layout.addLayout(title_layout)

        # Search bar
        self.search_bar = QLineEdit()
        self.search_bar.returnPressed.connect(self.search)
        layout.addWidget(self.search_bar)

        # Location label
        self.location_label = QLabel("Location hidden")
        self.location_label.setStyleSheet("color: white;")
        layout.addWidget(self.location_label)
        location_button = QPushButton("Show approximate location")
        location_button.clicked.connect(self.update_location)
        layout.addWidget(location_button)

        # Web rendering widget
        self.web_view = QWebEngineView()
        layout.addWidget(self.web_view)

        # Navigation buttons
        button_frame = QFrame()
        button_layout = QHBoxLayout()

        back_button = QPushButton("←")
        back_button.clicked.connect(self.web_view.back)
        button_layout.addWidget(back_button)

        forward_button = QPushButton("→")
        forward_button.clicked.connect(self.web_view.forward)
        button_layout.addWidget(forward_button)

        home_button = QPushButton("Home")
        home_button.clicked.connect(self.load_home)
        button_layout.addWidget(home_button)

        exit_button = QPushButton("Exit")
        exit_button.clicked.connect(self.close)
        button_layout.addWidget(exit_button)

        button_frame.setLayout(button_layout)
        layout.addWidget(button_frame)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.load_home()  # Load the home page on startup


    def get_user_location(self):
        try:
            response = requests.get("https://ipinfo.io/json", timeout=5)
            response.raise_for_status()
            data = response.json()
            location = f"{data['city']}, {data['region']}, {data['country']}"
            return location
        except Exception as e:
            print("Error retrieving location:", e)
            return "Location Not Available"

    def update_location(self):
        user_location = self.get_user_location()
        self.location_label.setText(user_location)

    def load_home(self):
        self.web_view.setUrl(QUrl("https://duckduckgo.com"))

    def search(self):
        search_query = self.search_bar.text()
        search_url = "https://duckduckgo.com/?q=" + quote_plus(search_query)
        self.web_view.setUrl(QUrl(search_url))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    browser_app = BrowserApp()
    browser_app.show()
    sys.exit(app.exec_())


# In[ ]:


# In[ ]:


