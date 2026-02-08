# MindTrack – Daily Stress & Lifestyle Tracker

MindTrack is a simple Python command-line application that helps users track their daily lifestyle habits such as sleep, work hours, mood, and stress level.

The program stores data in a CSV file and provides useful insights about stress patterns.

## Features

* Add daily sleep, work, and mood data
* Automatic stress calculation
* View all past records
* Average stress calculation
* Last 7 days stress average
* Highest stress day detection
* Text-based stress graph
* Reset all stored data

## Stress Formula

```
stress = (10 - sleep) + work + (5 - mood)
```

## Technologies Used

* Python
* File handling
* Command Line Interface (CLI)

## How to Run

1. Install Python 3
2. Download this project
3. Open terminal in the project folder
4. Run:

```
python main.py
```

## Future Improvements

* GUI version
* Data visualization
* Web app using Flask
