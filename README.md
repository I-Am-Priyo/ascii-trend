# ASCII Trend

Turn any photo into a picture made of text characters.

**Try it now:** https://asciitrend.netlify.app/

No installation and no account needed. It works on phones, tablets and computers.

## What is ASCII art?

ASCII art is a picture drawn with letters, numbers and symbols. Dark parts of the photo get light-looking characters such as `.` and `:`, and bright parts get heavy ones such as `@` and `W`. Each character also takes its color from the photo.

## How to use the website

1. Open https://asciitrend.netlify.app/
2. Tap **Select photo** and choose a JPG, PNG or WebP image.
3. Tap **Create ASCII Trend** and watch it sparkle into characters.
4. Zoom with the **+** and **−** buttons, by pinching, or with the mouse wheel.
5. Tap **Save** to download the picture. **Replay** plays the animation again.

Your photo is processed inside your browser. It is not uploaded anywhere.

## What is in this repository

| File | What it does |
|---|---|
| `index.html` | The whole website: design and code in one file |
| `photo_ascii.py` | Python script that turns a photo into an ASCII **image** (PNG) |
| `photo_web.py` | Python script that turns a photo into an **animated** web page |
| `README.md` | This guide |

You only need `index.html` for the website. The two Python scripts are optional tools for a computer.

## Run the website on your computer

1. Click the green **Code** button above, then **Download ZIP**.
2. Unzip the folder.
3. Double-click `index.html`. It opens in your browser.

There is nothing to build or install. An internet connection is only needed to load the fonts.

## Use the Python scripts

### 1. Install what you need

- Install [Python 3](https://www.python.org/downloads/). On Windows, tick **Add Python to PATH** during setup.
- Open a terminal (Command Prompt on Windows) and run:

```
python -m pip install pillow
```

### 2. Add your photo

Copy your photo into the same folder as the scripts and name it `photo.jpg`. Open the terminal in that folder.

### 3. Make an image

```
python photo_ascii.py photo.jpg
```

This saves `photo_ascii.png`. On Windows it also opens automatically.

### 4. Or make an animation

```
python photo_web.py photo.jpg
```

This saves `photo_ascii.html` and opens it in your browser. The HTML file contains a copy of your picture, so share it only with people who may see the photo.

### Options

| Option | Meaning | Default | Works with |
|---|---|---|---|
| `--cols 320` | Characters across. Higher means more detail | 240 | Both scripts |
| `--seconds 8` | Length of the animation | 6 | `photo_web.py` |

## Common problems

| Problem | Fix |
|---|---|
| `python` is not recognized | Try `py` instead of `python`, or reinstall Python with **Add Python to PATH** ticked |
| `No module named 'PIL'` | Run `python -m pip install pillow` |
| `No such file or directory` | Check the photo's name and that the terminal is open in the right folder |
| A photo will not open | Convert it to JPG or PNG |

## How it works

1. The photo is shrunk so that one pixel matches one character.
2. Contrast and edges are sharpened so that details such as eyes stay clear.
3. Each pixel's brightness picks a character from ` .:-=+*oxOX#%MW@`.
4. The characters are drawn in the photo's colors.

## Author

Made by **An_P** © 2026
