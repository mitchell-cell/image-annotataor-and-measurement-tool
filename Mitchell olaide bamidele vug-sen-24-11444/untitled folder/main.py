import tkinter as tk
from tkinter import Menu, Frame, Button, filedialog, simpledialog
from PIL import Image, ImageTk
import cv2
import math

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Image Annotator & Measurement Tool")
        self.geometry("1200x800")

        self.current_tool = None
        self.image = None
        self.tk_image = None
        self.original_image = None

        # Drawing state
        self.start_x = None
        self.start_y = None
        self.current_shape = None

        # Create Menu
        self.menu = Menu(self)
        file_menu = Menu(self.menu, tearoff=0)
        file_menu.add_command(label="Load Image", command=self.load_image)
        file_menu.add_command(label="Save Image", command=self.save_image)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.quit)
        self.menu.add_cascade(label="File", menu=file_menu)
        self.config(menu=self.menu)

        # Toolbar
        toolbar = Frame(self, bd=1, relief=tk.RAISED)
        toolbar.pack(side=tk.LEFT, fill=tk.Y)

        tools = {"Rectangle": "rectangle", "Line": "line", "Circle": "circle", "Text": "text", "Measure": "measure"}
        for text, tool in tools.items():
            btn = Button(toolbar, text=text, command=lambda t=tool: self.set_tool(t))
            btn.pack(pady=2, padx=2)

        # Create Canvas
        self.canvas = tk.Canvas(self, cursor="cross", bg="lightgrey")
        self.canvas.pack(side=tk.RIGHT, fill="both", expand=True)
        self.canvas.bind("<ButtonPress-1>", self.on_mouse_press)
        self.canvas.bind("<B1-Motion>", self.on_mouse_move)
        self.canvas.bind("<ButtonRelease-1>", self.on_mouse_release)

    def set_tool(self, tool):
        self.current_tool = tool
        self.start_x = None # Reset state when changing tools
        self.start_y = None
        print(f"Selected tool: {self.current_tool}")

    def load_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")])
        if not file_path:
            return
        
        self.original_image = cv2.imread(file_path)
        self.image = self.original_image.copy()
        
        if self.image is not None:
            self._update_canvas_image()

    def _update_canvas_image(self):
        if self.image is None: return
        image_rgb = cv2.cvtColor(self.image, cv2.COLOR_BGR2RGB)
        pil_image = Image.fromarray(image_rgb)
        self.tk_image = ImageTk.PhotoImage(pil_image)
        self.canvas.config(width=pil_image.width, height=pil_image.height)
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.tk_image)
        self.canvas.image = self.tk_image

    def on_mouse_press(self, event):
        if self.current_tool in ["rectangle", "line", "circle"]:
            self.start_x = event.x
            self.start_y = event.y
        elif self.current_tool == "text":
            text = simpledialog.askstring("Input", "Enter text:", parent=self)
            if text:
                cv2.putText(self.image, text, (event.x, event.y), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                self._update_canvas_image()
        elif self.current_tool == "measure":
            if self.start_x is None:
                self.start_x = event.x
                self.start_y = event.y
            else:
                x0, y0 = self.start_x, self.start_y
                x1, y1 = event.x, event.y
                distance = math.sqrt((x1 - x0)**2 + (y1 - y0)**2)
                
                cv2.line(self.image, (x0, y0), (x1, y1), (255, 0, 0), 2)
                text = f"{distance:.2f} px"
                text_pos = (int((x0+x1)/2), int((y0+y1)/2) - 10)
                cv2.putText(self.image, text, text_pos, cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

                self._update_canvas_image()
                self.start_x = None
                self.start_y = None

    def on_mouse_move(self, event):
        if self.start_x is None or self.start_y is None or self.current_tool not in ["rectangle", "line", "circle"]:
            return

        if self.current_shape:
            self.canvas.delete(self.current_shape)

        x1, y1 = event.x, event.y
        if self.current_tool == "rectangle":
            self.current_shape = self.canvas.create_rectangle(self.start_x, self.start_y, x1, y1, outline="red")
        elif self.current_tool == "line":
            self.current_shape = self.canvas.create_line(self.start_x, self.start_y, x1, y1, fill="red")
        elif self.current_tool == "circle":
            radius = int(math.sqrt((x1 - self.start_x)**2 + (y1 - self.start_y)**2))
            x0, y0 = self.start_x - radius, self.start_y - radius
            x1_oval, y1_oval = self.start_x + radius, self.start_y + radius
            self.current_shape = self.canvas.create_oval(x0, y0, x1_oval, y1_oval, outline="red")

    def on_mouse_release(self, event):
        if self.start_x is None or self.start_y is None or self.current_tool not in ["rectangle", "line", "circle"]:
            return

        x1, y1 = event.x, event.y
        color = (0, 0, 255)
        thickness = 2

        if self.current_tool == "rectangle":
            cv2.rectangle(self.image, (self.start_x, self.start_y), (x1, y1), color, thickness)
        elif self.current_tool == "line":
            cv2.line(self.image, (self.start_x, self.start_y), (x1, y1), color, thickness)
        elif self.current_tool == "circle":
            radius = int(math.sqrt((x1 - self.start_x)**2 + (y1 - self.start_y)**2))
            cv2.circle(self.image, (self.start_x, self.start_y), radius, color, thickness)
        
        self._update_canvas_image()

        if self.current_shape:
            self.canvas.delete(self.current_shape)
            self.current_shape = None
        
        self.start_x = None
        self.start_y = None

    def save_image(self):
        if self.image is None:
            return
            
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg;*.jpeg"),
                ("BMP files", "*.bmp"),
                ("All files", "*.*")
            ])
        
        if file_path:
            cv2.imwrite(file_path, self.image)
            print(f"Image saved to {file_path}")

if __name__ == "__main__":
    app = App()
    app.mainloop()
