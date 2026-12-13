import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import gradio as gr

def make_list(size, pattern, custom_text):
    if custom_text and custom_text.strip():
        try:
            nums = [int(x.strip()) for x in custom_text.split(",") if x.strip()]
            if len(nums) < 2:
                return None, "Enter at least 2 numbers separated by commas."
            if len(nums) > 25:
                return None, "Keep it to 25 numbers or less so the bars are easy to read."
            return nums, f"Using your custom list ({len(nums)} numbers)."
        except ValueError:
            return None, "Please enter whole numbers separated by commas (example: 12, 5, 8)."

    nums = random.sample(range(5, 100), int(size))
    if pattern == "Reversed":
        nums.sort(reverse=True)
    elif pattern == "Nearly Sorted":
        nums.sort()
        if len(nums) >= 4:
            nums[1], nums[2] = nums[2], nums[1]
    return nums, f"Created a {pattern.lower()} list of {len(nums)} numbers."

def get_bubble_steps(arr):
    a = arr.copy()
    n = len(a)
    steps = []
    comps = 0
    swaps = 0
    done = set()

    steps.append((a.copy(), [], [], set(), 0, 0, "Ready to start Bubble Sort"))

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            comps += 1
            steps.append((a.copy(), [j, j + 1], [], done.copy(), comps, swaps, f"Comparing {a[j]} and {a[j+1]}"))
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
                steps.append((a.copy(), [], [j, j + 1], done.copy(), comps, swaps, f"Swapped {a[j]} and {a[j+1]}"))
        done.add(n - i - 1)
        if not swapped:
            done = set(range(n))
            break

    steps.append((a.copy(), [], [], set(range(n)), comps, swaps, "Finished!"))
    return steps

def get_insertion_steps(arr):
    a = arr.copy()
    n = len(a)
    steps = []
    comps = 0
    swaps = 0

    steps.append((a.copy(), [], [], {0}, 0, 0, "Ready to start Insertion Sort"))

    for i in range(1, n):
        j = i
        while j > 0:
            comps += 1
            checked = set(range(i + 1))
            steps.append((a.copy(), [j - 1, j], [], checked, comps, swaps, f"Comparing {a[j]} with {a[j-1]}"))
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
                swaps += 1
                steps.append((a.copy(), [], [j - 1, j], checked, comps, swaps, f"Moved {a[j-1]} left"))
                j -= 1
            else:
                break

    steps.append((a.copy(), [], [], set(range(n)), comps, swaps, "Finished!"))
    return steps

def draw_charts(bubble_state, insertion_state, step_num, total_steps):
    plt.close("all")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

    charts = [
        ("Bubble Sort", bubble_state, ax1),
        ("Insertion Sort", insertion_state, ax2)
    ]

    for name, state, ax in charts:
        arr, comparing, swapped, finished, comps, swps, message = state
        bar_colors = []

        for idx in range(len(arr)):
            if idx in swapped:
                bar_colors.append("salmon")
            elif idx in comparing:
                bar_colors.append("gold")
            elif idx in finished:
                bar_colors.append("lightgreen")
            else:
                bar_colors.append("skyblue")

        bars = ax.bar(range(len(arr)), arr, color=bar_colors, edgecolor="black")
        ax.set_title(f"{name}\nComparisons: {comps} | Swaps: {swps}")

        low = min(0, min(arr))
        high = max(10, max(arr))
        padding = (high - low) * 0.15
        ax.set_ylim(low - padding if low < 0 else 0, high + padding)

        ax.set_xticks(range(len(arr)))
        ax.set_xticklabels([str(x) for x in arr])
        ax.set_xlabel(message)

        for bar, val in zip(bars, arr):
            y_pos = bar.get_height() + (padding * 0.15) if val >= 0 else bar.get_height() - (padding * 0.45)
            ax.text(bar.get_x() + bar.get_width() / 2, y_pos, str(val), ha="center", fontsize=8)

    fig.suptitle(f"Step {step_num} of {total_steps}  (Yellow = Comparing, Red = Swapping, Green = Sorted)")
    plt.tight_layout()
    return fig

def start_race(size, pattern, custom_text):
    arr, msg = make_list(size, pattern, custom_text)
    if arr is None:
        return None, msg, gr.update(maximum=1, value=0), None

    b_steps = get_bubble_steps(arr)
    i_steps = get_insertion_steps(arr)

    longest = max(len(b_steps), len(i_steps))
    while len(b_steps) < longest:
        b_steps.append(b_steps[-1])
    while len(i_steps) < longest:
        i_steps.append(i_steps[-1])

    saved_data = {"bubble": b_steps, "insertion": i_steps}
    chart = draw_charts(b_steps[0], i_steps[0], 0, longest - 1)
    return saved_data, msg, gr.update(minimum=0, maximum=longest - 1, value=0), chart

def update_slider(saved_data, step_num):
    if not saved_data:
        return None
    idx = int(step_num)
    b_steps = saved_data["bubble"]
    i_steps = saved_data["insertion"]
    return draw_charts(b_steps[idx], i_steps[idx], idx, len(b_steps) - 1)

def step_back(saved_data, current_step):
    if not saved_data:
        return current_step, None
    new_step = max(0, int(current_step) - 1)
    return new_step, update_slider(saved_data, new_step)

def step_forward(saved_data, current_step):
    if not saved_data:
        return current_step, None
    max_step = len(saved_data["bubble"]) - 1
    new_step = min(max_step, int(current_step) + 1)
    return new_step, update_slider(saved_data, new_step)

def skip_forward(saved_data, current_step):
    if not saved_data:
        return current_step, None
    max_step = len(saved_data["bubble"]) - 1
    new_step = min(max_step, int(current_step) + 5)
    return new_step, update_slider(saved_data, new_step)

with gr.Blocks(title="Sorting Race Visualizer") as demo:
    gr.Markdown("# Sorting Algorithm Race\nWatch **Bubble Sort** and **Insertion Sort** sort the same list side-by-side.")

    race_data = gr.State()

    with gr.Row():
        size_input = gr.Slider(5, 20, value=10, step=1, label="List Size")
        pattern_input = gr.Dropdown(["Random", "Reversed", "Nearly Sorted"], value="Random", label="List Type")
        custom_input = gr.Textbox(placeholder="e.g. 25, 10, 42, 7, 19", label="Custom Numbers (Optional)")

    with gr.Row():
        run_btn = gr.Button("New Race", variant="primary")
        back_btn = gr.Button("Previous Step")
        next_btn = gr.Button("Next Step")
        skip_btn = gr.Button("Jump +5 Steps")

    status_label = gr.Markdown("Click **New Race** to begin.")
    step_slider = gr.Slider(0, 1, value=0, step=1, label="Step Scrubber")
    chart_display = gr.Plot()

    run_btn.click(start_race, [size_input, pattern_input, custom_input], [race_data, status_label, step_slider, chart_display])
    step_slider.change(update_slider, [race_data, step_slider], chart_display)
    back_btn.click(step_back, [race_data, step_slider], [step_slider, chart_display])
    next_btn.click(step_forward, [race_data, step_slider], [step_slider, chart_display])
    skip_btn.click(skip_forward, [race_data, step_slider], [step_slider, chart_display])

    demo.load(start_race, [size_input, pattern_input, custom_input], [race_data, status_label, step_slider, chart_display])

if __name__ == "__main__":
    demo.launch()
