#include <FL/Fl.H>
#include <FL/Fl_Window.H>
#include <FL/Fl_Button.H>

//callback function for button click
void button_callback(Fl_Widget*widget, void*data){
    Fl_Button*button = (Fl_Button*)widget;
    button->label("Clicked!"); // change button label when clicked
}

int main(int argc, char**argv){
    Fl_Window *window = new Fl_Button(110,70, 120, 40, "Click Me!");
    button->callback(button_callback); // set the call back function for the button
    window->end(); // End window definatio
    window->show(argc, argv) ; // show the window
    return Fl::run();
}