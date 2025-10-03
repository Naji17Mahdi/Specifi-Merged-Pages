from PyPDF2 import PdfMerger

merger = PdfMerger()

merger.append("Pdf1.pdf", pages=(0 , 2 ))
merger.append("pdf2.pdf")

merger.write("mergedspecific.pdf")
merger.close()