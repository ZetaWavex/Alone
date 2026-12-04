import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout
import pygame
import os

def clean():
    os.system("cls")

pygame.mixer.init()
clean()
print("Hello Mashmello piano!")

def play_wav(filename):
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

def mix(note):
    def play_note():
        play_wav(f"{note}.wav")
    return play_note

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = QWidget()
    window.setWindowTitle("Piano")
    main_layout = QVBoxLayout()
    white_keys_layout = QHBoxLayout()
    black_keys_layout = QHBoxLayout()

    notes = ['C4', 'D4', 'E4', 'F4', 'G4', 'A4', 'B4', 'C5', 'D5', 'E5', 'F5', 'G5', 'A5', 'B5', 'C6']

    for i, note in enumerate(notes):
        btn = QPushButton(note)
        btn.setFixedSize(50, 150)
        btn.setStyleSheet("background-color: white; border: 1px solid black;")
        btn.clicked.connect(mix(note))
        white_keys_layout.addWidget(btn)

    main_layout.addLayout(white_keys_layout)
    main_layout.addLayout(black_keys_layout)
    window.setLayout(main_layout)
    window.show()
    sys.exit(app.exec())
