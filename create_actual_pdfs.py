#!/usr/bin/env python3
"""
Generate actual PDF files from HTML using headless Chrome/Safari
"""
import os
import subprocess
import time
from pathlib import Path

def html_to_pdf_using_chrome(html_file, output_pdf):
    """Convert HTML to PDF using headless Chrome"""
    try:
        # Try Chrome first
        chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        if os.path.exists(chrome_path):
            cmd = [
                chrome_path,
                "--headless",
                "--disable-gpu", 
                "--print-to-pdf=" + output_pdf,
                "--no-margins",
                "--disable-web-security",
                f"file://{html_file}"
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            if result.returncode == 0 and os.path.exists(output_pdf):
                return True
        
        # Try Safari/webkit2png alternative
        return html_to_pdf_using_wkhtmltopdf(html_file, output_pdf)
        
    except Exception as e:
        print(f"Chrome conversion failed: {e}")
        return html_to_pdf_using_wkhtmltopdf(html_file, output_pdf)

def html_to_pdf_using_wkhtmltopdf(html_file, output_pdf):
    """Fallback: try wkhtmltopdf or built-in print to PDF"""
    try:
        # Check if wkhtmltopdf is available
        result = subprocess.run(['which', 'wkhtmltopdf'], capture_output=True)
        if result.returncode == 0:
            cmd = [
                'wkhtmltopdf',
                '--page-size', 'A4',
                '--margin-top', '0.75in',
                '--margin-right', '0.75in', 
                '--margin-bottom', '0.75in',
                '--margin-left', '0.75in',
                '--encoding', 'UTF-8',
                '--print-media-type',
                html_file,
                output_pdf
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            return result.returncode == 0 and os.path.exists(output_pdf)
        
        # Use textutil as last resort (macOS)
        return create_manual_instructions(html_file, output_pdf)
        
    except Exception as e:
        print(f"wkhtmltopdf failed: {e}")
        return create_manual_instructions(html_file, output_pdf)

def create_manual_instructions(html_file, output_pdf):
    """Create instructions for manual PDF creation"""
    instructions_file = output_pdf.replace('.pdf', '_INSTRUCTIONS.txt')
    
    instructions = f"""
📄 MANUAL PDF CREATION INSTRUCTIONS

File: {Path(html_file).name}
Output: {Path(output_pdf).name}

STEPS:
1. Open this HTML file in your browser:
   file://{html_file}

2. Press Ctrl+P (Cmd+P on Mac) to print

3. In print dialog:
   - Choose "Save as PDF" or "Microsoft Print to PDF"
   - Set margins to "Minimum" or "None"
   - Ensure "Background graphics" is enabled
   
4. Save as: {Path(output_pdf).name}

The HTML file is professionally formatted for perfect PDF conversion!

🤖 AI Automation Insiders Academy
"""
    
    with open(instructions_file, 'w') as f:
        f.write(instructions)
    
    print(f"📋 Created manual instructions: {Path(instructions_file).name}")
    return False  # Indicates manual conversion needed

def main():
    base_dir = "/Users/brittanymurphy/Desktop/Butler/Projects/01_Butler_AI_Academy"
    html_dir = os.path.join(base_dir, "PDF_Ready_HTML")
    pdf_dir = os.path.join(base_dir, "PDF_Downloads")
    
    # Create PDF output directory
    os.makedirs(pdf_dir, exist_ok=True)
    
    print("🚀 Converting HTML files to actual PDFs...")
    print("=" * 60)
    
    successful_pdfs = 0
    manual_conversions = 0
    total_files = 0
    
    # Find all HTML files (except index)
    for root, dirs, files in os.walk(html_dir):
        for file in files:
            if file.endswith('.html') and file != 'index.html':
                html_path = os.path.join(root, file)
                pdf_name = file.replace('.html', '.pdf')
                pdf_path = os.path.join(pdf_dir, pdf_name)
                
                total_files += 1
                print(f"Converting: {file}")
                
                if html_to_pdf_using_chrome(html_path, pdf_path):
                    print(f"✅ PDF created: {pdf_name}")
                    successful_pdfs += 1
                else:
                    print(f"📋 Manual conversion needed: {pdf_name}")
                    manual_conversions += 1
    
    print("=" * 60)
    print(f"📊 Results:")
    print(f"   Automatic PDFs: {successful_pdfs}/{total_files}")
    print(f"   Manual needed: {manual_conversions}/{total_files}")
    print(f"📁 PDFs location: {pdf_dir}")
    
    if manual_conversions > 0:
        print(f"""
📋 MANUAL CONVERSION INSTRUCTIONS:

For the files that need manual conversion:

1. Go to: {html_dir}
2. Open any .html file in your browser
3. Press Cmd+P (Mac) or Ctrl+P (Windows) 
4. Choose "Save as PDF"
5. Save to: {pdf_dir}

Each HTML file has a 🖨️ print button for easy access!

🎯 The HTML files are perfectly formatted for professional PDF output.
        """)

if __name__ == "__main__":
    main()