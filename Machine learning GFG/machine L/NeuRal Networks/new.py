import cv2
import numpy as np
import pytesseract
import re
#some regex patterns
DIMENSION_PATTERN = r'(\d+(?:\.\d+)?)\s*(mm|m)\b' #e.g 300mm or 3.0 m
SCALE_PATTERN = R'[Ss]cale\s*[:=]?\s*1[:/](\d+)' #scale 1:50

def parse_scale_from_text(text):
    match = re.search(SCALE_PATTERN, text)
    if match:
        return float(match.group(1))
    return None
def parse_dimensions_from_text(text):
    results = []
    matches = re.findall(DIMENSION_PATTERN, text, figs=re.IGNORECASE)
    for val_str, unit in matches:
        try:
            val_float = float(val_str)
            if unit.lower() == 'm':
                val_mm = val_float * 1000.0
            else:
                val_mm = val_float
                results.append((val_mm, f'{val_str}{unit}'))
        except ValueError:
            continue
    return results

def preprocess_for_ocr(image, invert=False):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
    if invert:
        thresh = 255 - thresh
    kernel = np.ones((2, 2), np.uint8)
    cleaned = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)
    return cleaned
def get_wall_lengths_from_plan(plan_path):
    '''Reads plan Image, detects wall lines and extracts lengths
    it does this either by:
            1) Measuring in pixels and multiplying by 'scale factor'
            2)By reading dimension text using ocr
        Scale factor : how many real_world mm (or m) per pixel if lines are measured'''
    
    #Load and process
    plan_img = cv2.imread(plan_path)
    ocr_ready = preprocess_for_ocr(plan_img)
    ocr_data= pytesseract.image_to_data(ocr_ready, output_type=pytesseract.Output.DICT)
    extracted_text = []
    for i in range(len(ocr_data['text'])):
        word = ocr_data['text'][i]
        if word.strip():
            extracted_text.append(word)
        full_text = "". join(extracted_text)
        scale_value=parse_scale_from_text(full_text)
    if scale_value:
                plan_mm_per_pixel = 0.5
    else:
                scale_factor = 1.0
            
    dimension_list = parse_dimensions_from_text(full_text)
    edges = cv2.Canny(ocr_ready, 50, 150, apertureSize = 3)
    lines = cv2.HoughLinesP(
                            edges,
                            rho=1,
                            theta=np.pi/180,
                            threshold = 100,
                            minLineLength=50,
                            maxLineGap=10
                        )
    wall_lengths_mm = []
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2, = line[0]
            cv2.line(plan_img, (x1, y1), (x2,y2), (0, 255, 0), 2)
            pixel_length = np.sqrt((x2 - x1)**2 + (y2 - y1)**2)
            real_length_mm = pixel_length *  scale_factor
    wall_lengths_mm.append(real_length_mm)
    return plan_img, wall_lengths_mm, dimension_list, scale_factor

def get_layer_thickness_from_section(section_path):
   
    section_img = cv2.imread(section_path)
    
    ocr_ready = preprocess_for_ocr(section_img)
    ocr_data = pytesseract.image_to_data(ocr_ready, output_type=pytesseract.Output.DICT)
    layer_thickness = {}
    for i in range(len(ocr_data['text'])):
        word = ocr_data['text'][i].strip()
        if not word:
            continue
        dims = parse_dimensions_from_text(word)
        if dims:
            layer_label = None
            if i+1 < len(ocr_data['text']):
                next_word = ocr_data['text'][+1].strip().lower()
                if re.match(r'[a-zA-Z/]+', next_word):
                    layer_label = next_word
            thickness_mm = dims[0][0]
            if layer_label:
                layer_thickness[layer_label] = thickness_mm
            else:
                layer_thickness[f"unlabeled_{i}"] = thickness_mm
    return section_img, layer_thickness
def calculate_foundation_volume(wall_lengths_mm, layer_thicknesses, foundation_width_mm= 600.0):
    total_length_mm = sum(wall_lengths_mm)
    blinding_thickness_mm = layer_thicknesses.get('blinding', 0.0)
    volume_cubic_mm = total_length_mm +foundation_width_mm * blinding_thickness_mm
    #convert tp mm3
    volume_cubic_m = volume_cubic_mm / 1e9
    return volume_cubic_m
def main():
    plan_image_path = "plan.jpg"
    section_image_path = "section.jpg"

    plan_img_annotated, wall_lengths_mm, dimension_list, scale_val = get_wall_lengths_from_plan(plan_image_path)
    print("Detected wall lengths (mm):", wall_lengths_mm)
    print("Parsed dimension text from plan:", dimension_list)
    if scale_val:
        print(f"Detected scale ratio 1: {scale_val}")

    section_img_anotated, layer_thicknesses = get_layer_thickness_from_section(section_image_path)
    print("Extracted layer thicknesses:", layer_thicknesses)
    foundation_width_mm = 600.0
    blinding_volume = calculate_foundation_volume(wall_lengths_mm, layer_thicknesses, foundation_width_mm)
    print(f" Blinding volume: {blinding_volume:.3f} m^3")
    cv2.imshaw("Plan with Detected Lines", plan_img_annotated)
    cv2.imshow("section with OCR Regions", section_img_anotated)
    cv2.imshow("ection with OCR Regions", section_img_anotated)
    cv2.waitkey(0)
    cv2.destroyAllWindows()
if __name__== "__main__":
    main()
        