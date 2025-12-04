import cv2
import pytesseract
import numpy as np
import ezdxf  # For processing DXF files
import os
import sys

# If needed, specify the path to your tesseract executable
# pytesseract.pytesseract.tesseract_cmd = r'/usr/bin/tesseract'

############################################################
# IMAGE ANALYSIS FUNCTIONS
############################################################

def preprocess_image(image_path):
    """
    Load an image from disk, convert to grayscale, apply Gaussian blur,
    and then threshold the image to obtain a binary representation.
    
    Parameters:
        image_path (str): The file path to the image.
        
    Returns:
        image (np.array): The original image (in color) for later visualization.
        gray (np.array): Grayscale version of the image.
        thresh (np.array): Binary (thresholded) image.
    """
    # Read the image from the file
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError("Error loading image. Check the file path.")
    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # Apply Gaussian blur to reduce noise and smooth the image
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    # Apply thresholding: invert binary image so that structural elements appear white
    ret, thresh = cv2.threshold(blurred, 180, 255, cv2.THRESH_BINARY_INV)
    return image, gray, thresh

def classify_structure(contour):
    """
    Classify a given contour as a potential column, beam, or slab using simple heuristics.
    
    The heuristic used:
      - If the contour's bounding box is roughly square (aspect ratio near 1), it is assumed to be a column.
      - If it is much longer in width than height, it is assumed to be a beam.
      - Otherwise, classify it as a slab.
    
    Parameters:
        contour (np.array): The contour points obtained from OpenCV.
        
    Returns:
        structure (str): 'column', 'beam', 'slab', or None if the contour is too small.
    """
    # Get the bounding rectangle of the contour (x, y, width, height)
    x, y, w, h = cv2.boundingRect(contour)
    # Compute the aspect ratio
    aspect_ratio = float(w) / h if h != 0 else 0
    # Compute the area of the contour
    area = cv2.contourArea(contour)
    
    # Filter out small contours that may be noise
    if area < 100:
        return None

    # Heuristics:
    if 0.8 < aspect_ratio < 1.2:
        return 'column'
    elif aspect_ratio > 2.0:
        return 'beam'
    else:
        return 'slab'

def extract_text_from_roi(gray_img, bbox):
    """
    Extract text from a given region of interest in the grayscale image using PyTesseract.
    
    Parameters:
        gray_img (np.array): The grayscale image.
        bbox (tuple): Bounding box (x, y, w, h) for the region to extract text from.
        
    Returns:
        text (str): The text string recognized by pytesseract.
    """
    x, y, w, h = bbox
    roi = gray_img[y:y+h, x:x+w]
    # Use pytesseract to extract text; psm 6 treats the image as a uniform block of text.
    text = pytesseract.image_to_string(roi, config='--psm 6')
    return text.strip()

def determine_interaction(element, image_shape, end_threshold=10):
    """
    Determine additional information for beams based on their position in the image.
    For example, if a beam touches the edge of the plan, it might be classified as an 'end beam'.
    
    Parameters:
        element (dict): A dictionary containing details about the detected element (including its bounding box).
        image_shape (tuple): The shape of the image (height, width, channels).
        end_threshold (int): The threshold (in pixels) to consider an element as touching the image edge.
        
    Returns:
        position (str): A string label, such as 'end beam' or 'interior beam'.
    """
    x, y, w, h = element['bbox']
    height, width = image_shape[:2]
    
    # Check if the element is near any of the image boundaries
    if x < end_threshold or y < end_threshold or (width - (x + w)) < end_threshold or (height - (y + h)) < end_threshold:
        return 'end beam'
    else:
        return 'interior beam'

def analyze_plan_image(image_path):
    """
    Analyze a structural plan provided as an image. This function preprocesses the image,
    detects contours, classifies each detected element, extracts any nearby text (e.g., dimensions),
    and then determines extra details (e.g., beam interactions).
    
    Parameters:
        image_path (str): The file path to the image.
        
    Returns:
        elements (list): A list of dictionaries representing detected structural elements.
    """
    # Preprocess the image to obtain grayscale and binary versions
    image, gray, thresh = preprocess_image(image_path)
    
    # Find external contours in the thresholded image
    contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    elements = []  # List to store detected structural elements
    
    # Iterate over each contour found in the image
    for cnt in contours:
        structure_type = classify_structure(cnt)
        if structure_type is None:
            continue  # Skip small or irrelevant contours
        
        # Get the bounding box for the contour
        x, y, w, h = cv2.boundingRect(cnt)
        center = (x + w // 2, y + h // 2)
        # Attempt to extract any text within this region (could be dimensions or labels)
        text = extract_text_from_roi(gray, (x, y, w, h))
        
        # Create a dictionary for the element with its type, bounding box, center, and text
        element = {
            'type': structure_type,
            'bbox': (x, y, w, h),
            'center': center,
            'text': text
        }
        elements.append(element)
        
        # Draw the bounding box and label on the image for visualization purposes
        cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(image, structure_type, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
    
    # Example enhancement: Provide additional feedback for beams (determine if they are end or interior)
    for element in elements:
        if element['type'] == 'beam':
            position = determine_interaction(element, image.shape)
            element['position'] = position
            cv2.putText(image, position, (element['bbox'][0], element['bbox'][1] - 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
    
    # Display the processed image with annotations (for debugging/visualization)
    cv2.imshow("Analyzed Plan - Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    # Print the analysis results to the console
    for elem in elements:
        print(f"Detected {elem['type']} at {elem['bbox']} with text '{elem['text']}'", end='')
        if 'position' in elem:
            print(f" classified as {elem['position']}")
        else:
            print()
    
    return elements

############################################################
# DXF ANALYSIS FUNCTIONS
############################################################

def get_entity_bbox(entity):
    """
    Calculate a bounding box for a DXF entity. Currently supports LWPOLYLINE, POLYLINE, and LINE.
    For other entity types (like ARC or CIRCLE), more sophisticated logic would be required.
    
    Parameters:
        entity: A DXF entity from ezdxf.
        
    Returns:
        bbox (tuple): (x, y, width, height) of the entity's bounding box.
                      Returns None if unable to compute.
    """
    etype = entity.dxftype()
    # Process polylines (both lightweight and standard)
    if etype in ['LWPOLYLINE', 'POLYLINE']:
        # Extract points; for POLYLINE, the API may vary so adjust if needed.
        try:
            points = list(entity.get_points())
        except AttributeError:
            # For some POLYLINE entities, use the 'points()' method
            points = list(entity.points())
        if not points:
            return None
        xs = [pt[0] for pt in points]
        ys = [pt[1] for pt in points]
    elif etype == 'LINE':
        # For a line, use start and end points
        start = entity.dxf.start
        end = entity.dxf.end
        xs = [start[0], end[0]]
        ys = [start[1], end[1]]
    else:
        # For unsupported entity types, return None
        return None

    # Calculate the bounding box values
    x = min(xs)
    y = min(ys)
    w = max(xs) - x
    h = max(ys) - y
    return (x, y, w, h)

def classify_dxf_structure(bbox):
    """
    Classify a DXF element (using its bounding box) as a column, beam, or slab using similar heuristics as with images.
    
    Parameters:
        bbox (tuple): Bounding box in the format (x, y, width, height).
        
    Returns:
        structure (str): 'column', 'beam', or 'slab'.
    """
    x, y, w, h = bbox
    aspect_ratio = float(w) / h if h != 0 else 0
    area = w * h

    # Ignore extremely small areas (noise)
    if area < 10:
        return None

    if 0.8 < aspect_ratio < 1.2:
        return 'column'
    elif aspect_ratio > 2.0:
        return 'beam'
    elif aspect_ratio > 4.0:
        return 'slab'

def analyze_dxf(dxf_path):
    """
    Analyze a structural plan provided as a DXF file. This function reads the DXF,
    extracts certain types of entities (lines and polylines), computes their bounding boxes,
    classifies them, and then prints the results.
    
    P arameters:
        dxf_path (str): The file path to the DXF file.
        
    Returns:
        elements (list): A list of dictionaries representing detected structural elements.
    """
    try:
        # Read the DXF file using ezdxf
        doc = ezdxf.readfile(dxf_path)
    except IOError:
        print("Not a DXF file or a generic I/O error.")
        return []
    except ezdxf.DXFStructureError:
        print("Invalid or corrupted DXF file.")
        return []

    msp = doc.modelspace()  # Access the modelspace (the drawing space)
    elements = []  # To store detected elements

    # Iterate through entities in the modelspace
    for entity in msp:
        etype = entity.dxftype()
        # We process only common entities representing geometry
        if etype not in ['LWPOLYLINE', 'POLYLINE', 'LINE']:
            continue

        bbox = get_entity_bbox(entity)
        if bbox is None:
            continue

        structure_type = classify_dxf_structure(bbox)
        if structure_type is None:
            continue

        # Create a dictionary to represent the detected element
        element = {
            'type': structure_type,
            'bbox': bbox,
            'entity': entity
        }
        elements.append(element)

    # For demonstration, simply print the detected elements and their bounding boxes
    print("DXF Analysis Results:")
    for elem in elements:
        print(f"Detected {elem['type']} with bounding box {elem['bbox']}")

    # Visualization enhancement (optional): You might convert DXF entities to a plot using matplotlib.
    # For now, we just return the elements list.
    return elements

############################################################
# MAIN FUNCTION TO HANDLE INPUT FILES
############################################################

def main(file_path):
    """
    Determine the type of the input file (image or DXF) based on its extension,
    then call the appropriate analysis function.
    
    Parameters:
        file_path (str): The path to the input file.
    """
    # Get the file extension in lower case
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff']:
        print(f"Processing image file: {file_path}")
        analyze_plan_image(file_path)
    elif ext == '.dxf':
        print(f"Processing DXF file: {file_path}")
        analyze_dxf(file_path)
    else:
        print("Unsupported file type. Please provide an image file or a DXF file.")

if __name__ == '__main__':
    
    input_file = r'plantrain2.dxf'
    main(input_file)
