🎨 Color Detector
Ever looked at a color in a photo and wondered --what exactly is that color called?
That's exactly what this app solves.
Upload any image, click on any spot, and it instantly tells you the color name, HEX code, RGB values, and more. No more guessing. No more eyeballing. Just click and know.
What it does
- You upload a photo — any photo
- You hover your mouse around and watch colors update in real time at the bottom
- You click on any pixel you're curious about
- It tells you everything — the color name, the HEX code, RGB, HSL
- You can copy the HEX code instantly with one click
- It remembers the last 12 colors you picked so you can go back anytime
That's it. Simple, fast, and actually useful.
🖼️ Example
Imagine you're looking at a sunset photo and you see that perfect orange-pink color in the sky.  
You click on it → app says *Coral · #FF7F50 · rgb(255, 127, 80)*  
Now you can use that exact color anywhere  in your design, your code, your art.
 🧰 What's used to build this 
| Python | The language everything is written in |
| OpenCV | Opens the image and reads pixel colors |
| NumPy | Does the math to find the nearest color name |
| Pandas | Holds the list of 120+ named colors |
| Pillow | Shows the image nicely inside the window |
| Tkinter | Creates the actual app window and buttons |
Don't worry if you don't know all of these — you just need to install them once and they work in the background.
🚀 How to run it on your computer
       1. Download or clone this project
             ```bash
                git clone https://github.com/nmahendra-git/color-detector.git
                  cd color-detector
       2. Install the required libraries(only once)
            ```bash
                  pip install opencv-python numpy pandas pillow

       3. Start the app**
            ```bash
                  python color_detector.py
                A window will open and you're good to go!
 🎮 How to use it
1. Click 📂 Open Image and pick any photo from your computer
2. Move your mouse over the image — watch the bottom bar show live color info
3. Click anywhere on the image to lock in that color
4. The panel on the right shows you the full color details
5. Hit Copy HEX if you need the code for something
6. The little colored dots at the bottom are your history — click any of them to go back
📂 Files in this project
color-detector/
│
├── color_detector.py   ← the whole app lives here
└── README.md           ← you're reading this right now
 💬 Who is this for?
      Honestly, anyone.
      A designer who needs exact color codes from a reference image
      A student learning about how colors work (RGB, HEX, HSL)
      A developer building a UI and trying to match colors
     Or just someone who's curious about colors in their photos
     🙌 A note from the developer
     This is one of my first Python projects and I'm really proud of how it turned out.  
     It started as a simple idea — "I want to know what color that is" — and became a fully working desktop app.

If you find it useful, feel free to star ⭐ the repo. It means a lot!  
And if you want to improve it or build on top of it — go for it. That's what open source is for.
📄 License
Open source under the MIT License — use it, share it, build on it freely.


