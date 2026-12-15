<!-- source: S11 | 01-BAI-GIANG/Kich-ban-giang-day/Tien-ich_doi-font-slide.py -->
# [S11] Tien-ich_doi-font-slide.py

from pptx import Presentation
from pptx.util import Pt


def change_font_all_slides(file_in, file_out, font_name):
    prs = Presentation(file_in)
    for slide in prs.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    for run in paragraph.runs:
                        run.font.name = font_name
                        run.font.size = Pt(24)  #
    prs.save(file_out)
change_font_all_slides("EduGenAI.pptx", "EduGenAI-DHNL.pptx", "Arial")
