---
title: Selection Sort Visualizer
emoji: 🧮
colorFrom: indigo
colorTo: blue
sdk: gradio
sdk_version: "6.0.2"
app_file: app.py
pinned: false
---
Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference


# README Outline

# Algorithm Name:
- Selection Sort 

# Demo video/gif/screenshot of test:
- https://youtu.be/iPDE7SKHp6U 

# Problem Breakdown & Computational Thinking:
- **Problem Breakdown**
- Goal: Build an app that helps user understand and visualize selection sort algorithm
- **Tasks:**
  - Get user input on list size and value range  
  - Generate a random list based on user settings  
  - Run the Selection Sort algorithm  
  - Record each pass of the algorithm  
  - Display results step-by-step  
  - Provide Previous and Next navigation  
  - Manage edge cases and invalid inputs 

- ![Project Flowchart-2](https://cdn-uploads.huggingface.co/production/uploads/691cf23836d26facdcb93f8c/TLiVTMsApOwa_oybaYDr0.jpeg)
  

- **Decomposition:**
  - Data generation — random list creation  
  - Input handling — parsing string → Python list  
  - Core algorithm — Selection Sort implementation  
  - Step formatting — readable text for each pass  
  - Walkthrough control — next & previous step logic  
  - User interface — Gradio layout with buttons, sliders, and outputs 

- **Pattern Recognition:**
  - Selection Sort repeats the same pattern for each index:
    - Assume `min_index = i`
    - Scan remaining list
    - Swap into position  
  - The walkthrough mirrors this:
    - Each "step" shows before/after swap  
    - Same structure for all passes  

- **Abstraction:**
  - Hide internal Python list operations  
  - Do not expose index values `i` and `j` directly  
  - Present only:
    - Current pass number  
    - Minimum element index  
    - List before and after swap  
  - Show a progress bar instead of raw step counters

- **Algorithmic Thinking:**
  - Selection sort:
    1. For each position `i`, assume the smallest element is at `min_index = i`  
    2. Scan the rest of the list to find the actual smallest element  
    3. Swap values at `i` and `min_index`  
    4. Repeat until all positions are sorted 
  - App logic:
    - User adjusts sliders  
    - App generates list  
    - Algorithm runs and records steps  
    - User navigates steps with Previous/Next buttons  
    - App updates output dynamically and shows progress 

# Steps to Run:
1. Adjust the settings to choose how many numbers you want and their range.
2. Click Generate Random List until you're happy with the list.
3. Click Run Selection Sort to compute all steps.
4. Use Previous Step and Next Step to walk through the algorithm one step at a time.

# Hugging Face Link: 
- https://huggingface.co/spaces/Ayanuuu/Selection_Sort 

# Author & Acknowledgment:
- Created by **Ayan Ashfaq**  
- Developed using **Python** and **Gradio** and help with **AI**