import os
import copy
from pypdf import PdfReader, PdfWriter


def split_pdf_vertical_correctly(input_path, left_output_path, right_output_path):

    if not os.path.exists(input_path):
        print(f"error, invalid input {input_path}")
        return

    reader = PdfReader(input_path)
    left_writer = PdfWriter()
    right_writer = PdfWriter()

    print(f"split {input_path}, total {len(reader.pages)} pages...")

    for i, page in enumerate(reader.pages):
        rotation = page.get("/Rotate", 0)

        original_coords = page.mediabox
        x_min = float(original_coords[0])
        y_min = float(original_coords[1])
        x_max = float(original_coords[2])
        y_max = float(original_coords[3])

        if rotation in (0, 180):
            x_middle = (x_min + x_max) / 2

            left_page = copy.copy(page)
            left_page.mediabox.lower_left = (x_min, y_min)
            left_page.mediabox.upper_right = (x_middle, y_max)
            left_writer.add_page(left_page)

            right_page = copy.copy(page)
            right_page.mediabox.lower_left = (x_middle, y_min)
            right_page.mediabox.upper_right = (x_max, y_max)
            right_writer.add_page(right_page)

        else:
            y_middle = (y_min + y_max) / 2

            if rotation == 90:
                left_coords_ll, left_coords_ur = (x_min, y_min), (x_max, y_middle)
                right_coords_ll, right_coords_ur = (x_min, y_middle), (x_max, y_max)
            else:
                left_coords_ll, left_coords_ur = (x_min, y_middle), (x_max, y_max)
                right_coords_ll, right_coords_ur = (x_min, y_min), (x_max, y_middle)

            left_page = copy.copy(page)
            left_page.mediabox.lower_left = left_coords_ll
            left_page.mediabox.upper_right = left_coords_ur
            left_writer.add_page(left_page)

            right_page = copy.copy(page)
            right_page.mediabox.lower_left = right_coords_ll
            right_page.mediabox.upper_right = right_coords_ur
            right_writer.add_page(right_page)

    # 保存文件
    with open(left_output_path, "wb") as f_left:
        left_writer.write(f_left)
    print(f"left saved {left_output_path}")

    with open(right_output_path, "wb") as f_right:
        right_writer.write(f_right)
    print(f"right saved {right_output_path}")


if __name__ == "__main__":

    INPUT_FILE = "input.pdf"  # 你的原始双页合并版 PDF
    LEFT_OUTPUT = "output_left.pdf"  # 切分出来的左半部分 PDF
    RIGHT_OUTPUT = "output_right.pdf"  # 切分出来的右半部分 PDF

    split_pdf_vertical_correctly(INPUT_FILE, LEFT_OUTPUT, RIGHT_OUTPUT)