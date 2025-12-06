import random
import gradio as gr


def selection_sort(arr):
    """
    Perform selection sort and record each significant step.
    Returns:
        sorted_list (list[int]): the sorted list
        steps (list[dict]): info about each pass for visualization
    """
    a = arr.copy()
    n = len(a)
    steps = []

    for i in range(n):
        min_index = i

        # Find index of smallest element in the unsorted part
        for j in range(i + 1, n):
            if a[j] < a[min_index]:
                min_index = j

        # Record state before the swap
        steps.append({
            "pass": i,
            "min_index": min_index,
            "list_before": a.copy()
        })

        # Swap smallest element into correct position
        a[i], a[min_index] = a[min_index], a[i]

        # Record state after the swap
        steps[-1]["list_after"] = a.copy()

    return a, steps


def parse_input_list(user_input: str):
    """Convert '7, 3, 9' into [7, 3, 9]."""
    try:
        nums = [int(x.strip()) for x in user_input.split(",") if x.strip() != ""]
        if not nums:
            return None, "Please generate a list first."
        return nums, ""
    except ValueError:
        return None, "There was a problem reading the generated list."


def format_step(step_dict, step_number, total_steps):
    """Format one selection sort pass as readable text."""
    return (
        f"Step {step_number} of {total_steps}\n"
        f"Pass {step_dict['pass'] + 1}: Minimum found at index {step_dict['min_index']}\n"
        f"  Before swap: {step_dict['list_before']}\n"
        f"  After swap:  {step_dict['list_after']}\n"
        "-------------------------------------------------------------------------------------------------------"
    )


def start_selection_sort_walkthrough(user_input: str):
    """
    Called when the user clicks 'Run Selection Sort'.
    Returns:
        - result_text
        - first_step_text
        - steps list (State)
        - next_index integer (State)
        - progress_percent (0–100)
    """
    if not user_input:
        return "Please generate a list before running Selection Sort.", "", [], 0, 0

    if user_input.startswith("Error"):
        return user_input, "", [], 0, 0

    nums, error = parse_input_list(user_input)
    if error:
        return error, "", [], 0, 0

    sorted_list, steps = selection_sort(nums)

    result_text = (
        f"Original list: {nums}\n"
        f"Sorted list:   {sorted_list}"
    )

    total_steps = len(steps)
    if total_steps == 0:
        return result_text, "No steps to display.", steps, 0, 0

    # Show the first step (index 0)
    first_step_text = format_step(steps[0], 1, total_steps)
    next_index = 1  # next step index to show on "Next"
    progress_percent = int(100 * 1 / total_steps)

    return result_text, first_step_text, steps, next_index, progress_percent


def show_next_step(steps, current_index):
    """
    Called when the user clicks 'Next Step'.
    Returns:
        - step_text
        - steps (unchanged)
        - new_index
        - progress_percent
    """
    if not steps:
        return "No steps available. Please run Selection Sort first.", steps, current_index, 0

    total_steps = len(steps)

    # Already at or past last step
    if current_index >= total_steps:
        return "✅ Algorithm complete. No more steps to show.", steps, current_index, 100

    # Show the step at current_index
    step_dict = steps[current_index]
    step_number = current_index + 1
    step_text = format_step(step_dict, step_number, total_steps)
    progress_percent = int(100 * step_number / total_steps)

    new_index = current_index + 1
    return step_text, steps, new_index, progress_percent


def show_previous_step(steps, current_index):
    """
    Called when the user clicks 'Previous Step'.
    Uses current_index (the index of the next step to show)
    to infer the currently displayed step and go backwards.
    """
    if not steps:
        return "No steps available. Please run Selection Sort first.", steps, current_index, 0

    total_steps = len(steps)

    # If we're at or before the first step, stay at first
    if current_index <= 1:
        # Show first step again
        step_dict = steps[0]
        step_text = format_step(step_dict, 1, total_steps)
        progress_percent = int(100 * 1 / total_steps)
        new_index = 1  # next step index remains 1
        return step_text, steps, new_index, progress_percent

    # Otherwise, go back one step
    prev_index = current_index - 2  # index of previous step
    step_dict = steps[prev_index]
    step_number = prev_index + 1
    step_text = format_step(step_dict, step_number, total_steps)
    progress_percent = int(100 * step_number / total_steps)
    new_index = prev_index + 1  # next index to show on "Next"
    return step_text, steps, new_index, progress_percent


def generate_random_list(size: int, min_val: int, max_val: int):
    """Generate a comma-separated list of random integers."""
    if min_val > max_val:
        return "Error: Minimum value cannot be greater than maximum value."

    nums = [random.randint(min_val, max_val) for _ in range(size)]
    return ", ".join(str(n) for n in nums)


with gr.Blocks() as demo:
    gr.Markdown(
        """
# 🧮 Selection Sort Visualizer

This app demonstrates how the **Selection Sort** algorithm works.

**How to use:**
1. Adjust the settings to choose how many numbers you want and their range.  
2. Click **Generate Random List** until you're happy with the list.  
3. Click **Run Selection Sort** to compute all steps.  
4. Use **Previous Step** and **Next Step** to walk through the algorithm one step at a time.
        """
    )

    gr.Markdown("## 🔧 Settings")

    size_slider = gr.Slider(2, 20, value=5, step=1, label="Number of elements")
    min_slider = gr.Slider(-100, 100, value=0, step=1, label="Minimum value")
    max_slider = gr.Slider(-100, 100, value=10, step=1, label="Maximum value")

    gr.Markdown("---")

    gr.Markdown("## 🎲 Generate & ▶️ Run")

    with gr.Row():
        generate_button = gr.Button("🎲 Generate Random List")
        run_button = gr.Button("▶️ Run Selection Sort")

    generated_box = gr.Textbox(
        label="📋 Generated random list",
        interactive=False,
        lines=2
    )

    gr.Markdown("## 📊 Result")

    result_output = gr.Textbox(
        label="Original list vs sorted list",
        lines=4
    )

    gr.Markdown("## 🪜 Step-by-step explanation (one step at a time)")

    # Progress bar (non-interactive slider)
    progress_bar = gr.Slider(
        minimum=0,
        maximum=100,
        value=0,
        step=1,
        label="Progress through steps (%)",
        interactive=False
    )

    steps_output = gr.Textbox(
        label="Current step",
        lines=10
    )

    # Previous / Next buttons under the explanation
    with gr.Row():
        prev_button = gr.Button("⏮️ Previous Step")
        next_button = gr.Button("⏭️ Next Step")

    # States to store step data
    steps_state = gr.State([])
    step_index_state = gr.State(0)

    # Wiring
    generate_button.click(
        fn=generate_random_list,
        inputs=[size_slider, min_slider, max_slider],
        outputs=generated_box
    )

    run_button.click(
        fn=start_selection_sort_walkthrough,
        inputs=generated_box,
        outputs=[result_output, steps_output, steps_state, step_index_state, progress_bar]
    )

    next_button.click(
        fn=show_next_step,
        inputs=[steps_state, step_index_state],
        outputs=[steps_output, steps_state, step_index_state, progress_bar]
    )

    prev_button.click(
        fn=show_previous_step,
        inputs=[steps_state, step_index_state],
        outputs=[steps_output, steps_state, step_index_state, progress_bar]
    )


if __name__ == "__main__":
    demo.launch(theme=gr.themes.Base())

