from fpdf import FPDF
from fpdf.enums import XPos, YPos

class TranscriberPDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            self.set_font('Helvetica', 'B', 15)
            self.cell(0, 10, 'Group Work: Image Transformations', 
                      new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
            self.ln(5)

# Initialize A4
pdf = TranscriberPDF(orientation="P", unit="mm", format="A4")
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()
pdf.set_font("Helvetica", size=11)

text_content = [
    "Basically every point (pixel) in an image can be represented as a vector [x / y].",
    "When we multiply this vector by a transformation matrix T, we get a new position [x' / y'].",
    "",
    "In graphics, images are treated as a collection of vectors.",
    "By applying matrix we perform Linear Transformation meaning:",
    "- the origin (0,0) stays fixed unless we use 3x3 matrices",
    "- Grid lines remain parallel and evenly spaced.",
    "",
    "To stretch a coordinate space (image)",
    "We apply a scaling matrix when we want to double the width of an image",
    " [2 0] [x]   [2x]",
    " [0 1] [y] = [y]",
    "Reading from left to right: scaling matrix, vector, double width of image.",
    "",
    "Rotation",
    "To rotate a point by an angle theta counterclockwise, use the rotation matrix:",
    "R = [cos theta  -sin theta]",
    "    [sin theta   cos theta]",
    "",
    "The first column [cos theta / sin theta] tells us where the point (1,0) lands after rotation.",
    "The second column tells us where (0,1) lands.",
    "By knowing where these basis vectors go, the matrix automatically knows",
    "where every other pixel in the image should go.",
    "",
    "Translation problem",
    "2x2 matrices aren't enough for translation (moving an image).",
    "You cannot move an image by multiplying a 2x2 matrix because M * v will always be 0.",
    "The origin would be stuck.",
    "",
    "To fix this, we use homogeneous coordinates by adding a third dimension (z=1)",
    "and use a 3x3 matrix:",
    "[1 0 tx] [x]   [x + tx]",
    "[0 1 ty] [y] = [y + ty]",
    "[0 0 1 ] [1]   [1     ]",
    "",
    "This shears the 3D space in a way that looks like a flat slide in 2D.",
    "",
    "In video games, computers use matrix multiplication because an object might",
    "need to be scaled, rotated then moved. Calculations use matrix multiplication.",
    "If S is Scaling, R is rotation and T is Translation, the computer calculates:",
    "M_final = T x R x S",
    "",
    "M_final is applied by the computer to every pixel in one single pass.",
    "This is how graphics cards (GPUs) render high-speed frames so efficiently.",
    "",
    "NB: Rotation and translating gives a different result than translating then",
    "rotating (A x B != B x A).",
    "",
    "Interpolation",
    "Sometimes when you rotate or scale, new coordinates might not land perfectly",
    "on a whole pixel e.g., x = 24.3. This leads to Interpolation (averaging colors).",
    "Interpolation is basically the math used to fill in the blanks.",
    "",
    "Explanation:",
    "When you apply a transformation matrix, the math often moves a pixel to a",
    "coordinate that doesn't exist on the grid. Eg. rotating a pixel at (1,1) by",
    "45 degrees results in coordinates approximately (0, 1.414).",
    "Since screens can't display fractional pixels, the computer decides what",
    "color to put at the nearest integer coordinates like (0,1) and (0,2).",
    "",
    "How interpolation can be solved:",
    "Three main methods used in computer graphics:",
    "i. Nearest Neighbor Interpolation: Rounds to the closest whole number (1).",
    "ii. Bilinear Interpolation: Uses a weighted average of the 4 surrounding pixels.",
    "iii. Bicubic Interpolation: Uses cubic polynomials for smooth gradients.",
    "",
    "To effectively solve interpolation, Forward vs. Backward mapping is used.",
    "Instead of moving a pixel from an 'old image' to the 'new image', the computer",
    "looks at every pixel in the New Image and asks: 'Which pixel from the original",
    "image should have ended up here?'",
    "",
    "Procedure:",
    "1. Take the coordinate of a pixel in the target grid (x', y').",
    "2. Multiply it by the Inverse matrix (M^-1) to find its source.",
    "3. Use interpolation to 'sample' the color from the source image.",
    "",
    "M^-1 * [x' / y' / 1] = [x / y / 1]",
    "",
    "This ensures every pixel in the new image gets assigned a color and there",
    "are no 'holes' or gaps in the final result."
]

for line in text_content:
    pdf.multi_cell(0, 7, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf.output("algebra_script.pdf")