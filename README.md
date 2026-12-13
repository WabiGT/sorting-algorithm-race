# Sorting Algorithm Race Visualizer

**Demo Video:** [Watch the Demo Video Here](https://drive.google.com/file/d/1U58ASsK9eqPct4cCshqwarwsZUvgVGp9/view?usp=sharing)

## Description
This is an interactive Python app built with Gradio and Matplotlib that lets you watch **Bubble Sort** and **Insertion Sort** race side-by-side on the exact same list of numbers. Instead of just printing text in the console, it turns every comparison and swap into a visual frame you can scrub through to see how each algorithm works.

## Features
- **Side-by-Side Race:** Runs both sorting algorithms on identical data so you can compare their total comparisons and swaps directly.
- **Interactive Step Controls:** Drag the timeline slider or use the **Previous Step**, **Next Step**, and **Jump +5 Steps** buttons to inspect individual passes.
- **Color-Coded Bars:** Highlights active comparisons in yellow, swaps in red, and finished/sorted numbers in green.
- **Custom & Preset Inputs:** Test random lists, reversed (worst-case) lists, nearly sorted lists, or enter your own comma-separated numbers.

## How to Run Locally
1. Clone or download this repository:
   ```bash
   git clone https://github.com/WabiGT/sorting-algorithm-race.git
   
   cd sorting-algorithm-race
   ```
2. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the app:
   ```bash
   python app.py
   ```
4. Open the local link shown in your terminal (usually `http://127.0.0.1:7860`) in your browser.

## Lessons Learned
- **Saving States for UI Scrubbing:** At first, sorting a list in a normal loop only shows the final result. I learned how to save a snapshot of the array and highlighted indices at every single step so the Gradio slider can move backward and forward cleanly.
- **Edge-Case Testing:** When I tested custom inputs with negative numbers (like `15, -4, 8, 2`), the chart's y-axis originally started at `0` and cut off the negative bars. Updating the chart height calculation to check `min(0, min(arr))` fixed the display, and adding `try/except` checks prevented crashes when letters or empty strings were entered.

## Opportunities
- Add a third algorithm like **Selection Sort** or **Merge Sort** to make it a three-way race.
- Add an **Auto-Play** toggle button so the bars animate automatically without needing to drag the slider manually.
- Include sound effects or pitch tones based on bar height as numbers get swapped.

## Wins
- Getting both algorithms to stay synced on the same step slider—even when Insertion Sort finishes way earlier than Bubble Sort—by padding the finished state so the comparison stays visible until the end.
- Making the custom input box handle duplicates, negative numbers, and invalid text cleanly without breaking the interface.
