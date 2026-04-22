# PDF to Markdown Extractor

A fast, lightweight Python script that dynamically scans a directory for PDF files and reliably extracts their complete contents (text, tables, lists, and images) into a single sequentially-organized Markdown file. Perfect for processing course materials, documentation, or large datasets for LLM injections.

## Features
- **Intelligent Sorting**: Automatically handles natural sorting of numbered titles (e.g., `8_slides.pdf` correctly comes before `10_slides.pdf`).
- **Full Graphic Extraction**: Saves all embedded images and screenshots into a dedicated local directory and natively links them inside the Markdown file.
- **Table Support**: Automatically detects and formats PDF tables into ASCII Markdown tables.
- **Merge & Combine**: Seamlessly merges any number of PDFs into one massive markdown document without losing context or formatting.

## Installation

1. Clone the repository and navigate into it:
   ```bash
   git clone https://github.com/your-username/pdf-to-markdown-extractor.git
   cd pdf-to-markdown-extractor
   ```

2. Install the necessary dependencies (we strongly suggest using a virtual environment):
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Simply run the script. By default, it will scan the current directory for `.pdf` files, save the images to `extracted_images/`, and put all markdown content in `extracted_output.md`:
```bash
python pdf_extractor.py
```

### Advanced Usage

You can customize the input, output, and image directories using command line arguments:
```bash
python pdf_extractor.py --input-dir ./my_pdfs --output combined_docs.md --image-dir doc_images
```

## How It Works
The script utilizes `pymupdf4llm`, a powerful layout-parsing abstraction on top of `PyMuPDF`. It iterates over each PDF, analyzes text blocks and bounding boxes, dynamically exports images, and constructs structurally sound Markdown optimized for readability and Large Language Models (LLMs).
