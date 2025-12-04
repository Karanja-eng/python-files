

import os
import cv2
import ezdxf
import numpy as np
import pytesseract
import torch
import torch.nn as nn
from pdf2image import convert_from_path

# =============================================================================
# 1. File Conversion & Ingestion
# =============================================================================

class FileConverter:
    def __init__(self):
        pass

    def detect_file_type(self, file_path):
        ext = os.path.splitext(file_path)[1].lower()
        if ext in ['.dxf']:
            return 'dxf'
        elif ext in ['.dwg']:
            return 'dwg'
        elif ext in ['.pdf']:
            return 'pdf'
        elif ext in ['.png', '.jpg', '.jpeg', '.tiff']:
            return 'image'
        else:
            raise ValueError("Unsupported file type: " + ext)

    def convert_dwg_to_dxf(self, dwg_path):
        # Placeholder: You would integrate a DWG-to-DXF converter here.
        # For example, by calling an external executable or using a dedicated library.
        print(f"[INFO] Converting DWG to DXF: {dwg_path}")
        dxf_path = dwg_path.replace('.dwg', '.dxf')
        # Simulate conversion (in production, replace with actual conversion logic)
        return dxf_path

    def convert_pdf_to_images(self, pdf_path):
        # Convert each page of the PDF to an image using pdf2image.
        print(f"[INFO] Converting PDF to images: {pdf_path}")
        images = convert_from_path(pdf_path)
        return [np.array(image) for image in images]


# =============================================================================
# 2. Geometry Extraction
# =============================================================================

class GeometryExtractor:
    def __init__(self):
        pass

    def extract_from_dxf(self, dxf_path):
        """Extract vector entities from a DXF file using ezdxf."""
        print(f"[INFO] Extracting geometry from DXF: {dxf_path}")
        doc = ezdxf.readfile(dxf_path)
        msp = doc.modelspace()
        shapes = []
        # Loop through common geometric entities.
        for entity in msp:
            if entity.dxftype() in ['LINE', 'LWPOLYLINE', 'CIRCLE', 'ARC', 'SPLINE']:
                # For simplicity, we store the entity’s parameters.
                shapes.append(entity)
        return shapes

    def extract_from_image(self, image):
        """Extract contours (as proxies for shapes) using OpenCV."""
        print("[INFO] Extracting geometry from image...")
        # Convert to grayscale and apply edge detection.
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blurred, 50, 150)
        # Find contours in the edge image.
        contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        shapes = []
        for contour in contours:
            # Approximate contour to simplify the shape.
            epsilon = 0.02 * cv2.arcLength(contour, True)
            approx = cv2.approxPolyDP(contour, epsilon, True)
            if cv2.contourArea(approx) > 50:  # Filter small noise contours
                shapes.append(approx)
        return shapes


# =============================================================================
# 3. Feature Computation & Heuristic Classification
# =============================================================================

def compute_shape_features(contour):
    """Compute basic geometric features from a contour or shape.
       For DXF entities, you would compute similar features based on their geometry."""
    area = cv2.contourArea(contour)
    x, y, w, h = cv2.boundingRect(contour)
    aspect_ratio = float(w) / h if h != 0 else 0
    features = {
        'area': area,
        'width': w,
        'height': h,
        'aspect_ratio': aspect_ratio,
        'bounding_box': (x, y, w, h)
    }
    return features

class StructuralElementClassifier:
    def __init__(self, ml_model_path=None):
        # Optionally load a pre-trained ML model.
        if ml_model_path and os.path.exists(ml_model_path):
            self.model = torch.load(ml_model_path)
            self.model.eval()
            print("[INFO] Loaded ML model for classification.")
        else:
            self.model = None
            print("[INFO] No ML model provided. Using heuristic classification.")

    def classify(self, features):
        """
        Classify a shape based on its features.
        You can later integrate your CNN or GNN by converting 'features' into a tensor input.
        """
        # If an ML model is available, process the features with it.
        if self.model:
            # Example: Convert features to tensor and predict.
            # tensor_input = torch.tensor([features['area'], features['aspect_ratio']])
            # prediction = self.model(tensor_input)
            # For demonstration, we simulate with heuristic logic.
            pass

        # Heuristic rules:
        area = features.get('area', 0)
        aspect = features.get('aspect_ratio', 1)

        # Define thresholds (example values – these need tuning based on real data)
        column_area_threshold = 1000   # small area, near square shape
        beam_area_threshold = 5000     # moderate area with high aspect ratio
        slab_area_threshold = 20000    # large continuous area

        if area < column_area_threshold and 0.8 < aspect < 1.2:
            return "column"
        elif area < beam_area_threshold and (aspect > 2.0 or aspect < 0.5):
            return "beam"
        elif area >= slab_area_threshold:
            return "slab"
        else:
            return "unknown"


# =============================================================================
# 4. Main Processing Pipeline
# =============================================================================

def process_file(file_path, ml_model_path=None):
    """
    Processes an input CAD file (DXF, DWG, PDF, or image) to extract and classify
    structural elements with their dimensions.
    """
    converter = FileConverter()
    extractor = GeometryExtractor()
    classifier = StructuralElementClassifier(ml_model_path)

    file_type = converter.detect_file_type(file_path)
    shapes = []

    if file_type == 'dxf':
        shapes = extractor.extract_from_dxf(file_path)
    elif file_type == 'dwg':
        dxf_path = converter.convert_dwg_to_dxf(file_path)
        shapes = extractor.extract_from_dxf(dxf_path)
    elif file_type == 'pdf':
        images = converter.convert_pdf_to_images(file_path)
        for img in images:
            shapes.extend(extractor.extract_from_image(img))
    elif file_type == 'image':
        image = cv2.imread(file_path)
        shapes = extractor.extract_from_image(image)
    else:
        raise ValueError("Unsupported file type encountered.")

    # Process each detected shape.
    results = []
    for shape in shapes:
        # For vector shapes from DXF, you would need to extract geometry differently.
        # Here, we assume 'shape' is a contour (or approximated contour).
        try:
            features = compute_shape_features(shape)
        except Exception as e:
            print(f"[WARN] Failed to compute features for a shape: {e}")
            continue

        element_type = classifier.classify(features)
        results.append({
            'element_type': element_type,
            'features': features
        })

    return results


# =============================================================================
# 5. Example Usage
# =============================================================================

if __name__ == "__main__":
    # Example file paths (update with your own file locations)
    test_files = [
        'plantrain1.dxf'
    ]

    for file in test_files:
        try:
            print(f"\n[PROCESSING] {file}")
            elements = process_file(file, ml_model_path=None)  # or supply your ML model file
            for elem in elements:
                print(f"Detected: {elem['element_type']} with features {elem['features']}")
        except Exception as error:
            print(f"[ERROR] Processing {file} failed: {error}")