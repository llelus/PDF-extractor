import os
import glob
import re
import argparse
import pymupdf4llm

def natural_sort_key(s):
    """Sort strings containing numbers logically (e.g., 2 before 10)."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', s)]

def extract_pdfs(input_dir, output_file, image_dir):
    """Extract all PDFs in the input directory to a single markdown file with images."""
    
    # 1. Expand the input path to search for PDFs
    search_pattern = os.path.join(input_dir, '*.pdf')
    pdf_files = glob.glob(search_pattern)
    
    if not pdf_files:
        print(f"No PDF files found in '{input_dir}'.")
        return

    # 2. Sort files naturally
    pdf_files.sort(key=natural_sort_key)
    
    # 3. Create the directory for extracted images
    os.makedirs(image_dir, exist_ok=True)
    
    print(f"Found {len(pdf_files)} PDF(s) to process.")
    
    # 4. Process each PDF and append to the output Markdown file
    with open(output_file, 'w', encoding='utf-8') as out_f:
        out_f.write("# PDF Extraction Output\n")
        out_f.write(f"> **Note:** Extracted {len(pdf_files)} PDFs. Images are saved in `{image_dir}/`.\n\n")
        
        for index, pdf in enumerate(pdf_files, start=1):
            basename = os.path.basename(pdf)
            print(f"[{index}/{len(pdf_files)}] Processing: {basename} ...")
            
            out_f.write(f"\n\n---\n\n## Source: {basename}\n\n")
            try:
                # `write_images=True` extracts the images to `image_path`
                # and generates the correct markdown image links.
                md_text = pymupdf4llm.to_markdown(pdf, write_images=True, image_path=image_dir)
                out_f.write(md_text)
            except Exception as e:
                print(f"  -> Error processing {basename}: {e}")
                out_f.write(f"Failed to extract {basename}: {e}\n")
                
    print(f"\nExtraction complete! Output saved to '{output_file}' and images in '{image_dir}/'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract all PDFs in a folder to a single Markdown file with images.")
    parser.add_argument("--input-dir", type=str, default=".", help="Directory containing the PDF files (default: current directory)")
    parser.add_argument("--output", type=str, default="extracted_output.md", help="Output markdown file name (default: extracted_output.md)")
    parser.add_argument("--image-dir", type=str, default="extracted_images", help="Directory to save extracted images (default: extracted_images)")
    
    args = parser.parse_args()
    
    extract_pdfs(args.input_dir, args.output, args.image_dir)
