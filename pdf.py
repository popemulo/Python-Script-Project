import pypdf
import sys
#import os

inputs = sys.argv[1:]


# if not os.path.exists(output_folder):
#     os.makedirs(output_folder)



def pdf_combiner(pdf_list):
    writer = pypdf.PdfWriter()
    for pdf in pdf_list:
        writer.append(pdf)
    with open("combined.pdf", 'wb') as output:
        writer.write(output)
    writer.close()



#pdf_combiner(inputs)

template = pypdf.PdfReader(open('combined.pdf','rb'))
watermark = pypdf.PdfReader(open('wtr.pdf','rb'))

output = pypdf.PdfWriter()

for i in range(template.get_num_pages()):
    page = template.get_page(i)
    page.merge_page(watermark.get_page(0))
    output.add_page(page)

with open('watermarked_output.pdf','wb') as file:
    output.write(file)



