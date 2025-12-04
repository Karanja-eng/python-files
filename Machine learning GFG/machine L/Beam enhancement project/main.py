from preprocessing import load_image, preprocess_image
from feature_detection import detect_lines, draw_lines
from reinforcement import add_reinforcement_lines
from utils import save_image, log_message  

def main():
    #step 1 : Load and preprocess the input image
    input_path = "machine L/Beam enhancement project/output/test1.jpg"
    processed_path = "machine L/Beam enhancement project/output/detected_lines.jpg"
    enhanced_path = "machine L/Beam enhancement project/output/enhanced_drawing.jpg"

    log_message("Loading input image.....")
    image = load_image(input_path)
    preprocessed_image = preprocess_image(image)

    #detect lines in the drawing
    log_message("detecting lines...")
    lines = detect_lines(preprocessed_image)
    output_with_lines = draw_lines(preprocessed_image, lines)

    #save detected lines
    save_image(output_with_lines, processed_path)
    log_message(f"Detected lines saved to {processed_path}")

    #Add reinforcements to the drawing
    log_message("Adding reinforcement lines...")
    reinforcement_specs = [((50, 50), (150, 50)), ((100, 100), (200, 100))]
    enhanced_image = add_reinforcement_lines(output_with_lines, reinforcement_specs)
    #saved final enhanced drawing
    save_image(enhanced_image, enhanced_path)
    log_message(f"Enhanced drawing saved to {enhanced_path}")
if __name__ == '__main__':
    main()
