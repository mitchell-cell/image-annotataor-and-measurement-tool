# Image Annotator & Measurement Tool

A simple desktop application for Windows to annotate images and measure distances.

## Workflow

1.  **Open the Application**: Launch the `main.py` script.
2.  **Load an Image**: Use the `File > Load Image` menu to open an image from your computer.
3.  **Select a Tool**: Click on one of the tool buttons on the left toolbar (e.g., Rectangle, Line, Measure).
4.  **Annotate or Measure**: 
    - For shapes (Rectangle, Line, Circle), click and drag on the image to draw.
    - For Text, click on the image where you want to add text, and a dialog box will appear.
    - For Measurement, click on two points on the image to draw a line and display the distance in pixels.
5.  **Save the Image**: Use the `File > Save Image` menu to save the annotated image as a new file.

## Instructions for Use

### Prerequisites
- Python 3.x
- `opencv-python` library
- `Pillow` library
- **For Windows users:** A C++ compiler is required to install the dependencies. You can install the "Desktop development with C++" workload from the [Visual Studio Build Tools](https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022).

### Running the Application
1.  Make sure all prerequisite libraries are installed:
    ```bash
    pip install opencv-python Pillow
    ```
2.  Run the main script from your terminal:
    ```bash
    python main.py
    ```

### Tools
- **Rectangle**: Draws a rectangle. Click and drag to define the area.
- **Line**: Draws a straight line. Click and drag from the start to the end point.
- **Circle**: Draws a circle from a center point. Click for the center and drag out to define the radius.
- **Text**: Adds a text label. Click on the desired location to open a text input dialog.
- **Measure**: Measures the pixel distance between two points. Click to set the start point, and click again to set the end point.

## Limitations and Future Improvements

### Limitations
- **No Object Editing**: Once an annotation is drawn on the image, it cannot be moved, resized, or deleted.
- **Pixel-Only Measurement**: The measurement tool only provides the distance in pixels. There is no calibration feature to convert pixels to real-world units (like cm, inches).
- **Basic UI**: The user interface is functional but very basic.

### Future Improvements
- **Object Management**: Add the ability to select, move, resize, and delete annotations after they have been drawn.
- **Calibration**: Implement a calibration tool where a user can mark a known distance on the image to enable measurements in real-world units.
- **More Shapes and Colors**: Add more complex shapes (e.g., polygons) and allow users to select different colors and line thicknesses.
- **Zoom and Pan**: Add controls for zooming in/out and panning across the image to make it easier to work with large images.
- **Packaging**: The application could be packaged into a standalone `.exe` file using a tool like `pyinstaller` for easier distribution on Windows.
