from docling_haystack.converter import DoclingConverter

def get_converter():
    # Docling сам умеет разбивать документ на смысловые части
    return DoclingConverter()