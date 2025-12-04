import cv2
def add_reinforcement_lines(image, reinforcement_specs):
    '''Add reinforcement lines to the drawing
    Args : 
        image: The base Image where the reinforcement will be added
        reinforcement_specs: List of tuple [(start_point, end_point), ....]'''
    for start, end in reinforcement_specs:
        cv2.line(image, start, end, (255, 0, 0), 2) #blue Lines
        return image