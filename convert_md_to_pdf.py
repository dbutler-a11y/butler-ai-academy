#!/usr/bin/env python3
"""
Convert all markdown files to PDF format for easier access and downloading
"""
import os
import markdown2
import weasyprint
from pathlib import Path

def convert_md_to_pdf(md_file_path, output_dir):
    """Convert a single markdown file to PDF"""
    try:
        # Read markdown file
        with open(md_file_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown2.markdown(md_content, extras=['fenced-code-blocks', 'tables'])
        
        # Add basic CSS styling for better PDF appearance
        styled_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>{Path(md_file_path).stem}</title>
            <style>
                body {{
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                    line-height: 1.6;
                    max-width: 800px;
                    margin: 0 auto;
                    padding: 20px;
                    color: #333;
                }}
                h1, h2, h3, h4 {{
                    color: #2c3e50;
                    margin-top: 30px;
                    margin-bottom: 15px;
                }}
                h1 {{
                    border-bottom: 3px solid #3498db;
                    padding-bottom: 10px;
                }}
                h2 {{
                    border-bottom: 2px solid #ecf0f1;
                    padding-bottom: 5px;
                }}
                code {{
                    background: #f8f9fa;
                    padding: 2px 6px;
                    border-radius: 3px;
                    font-size: 0.9em;
                }}
                pre {{
                    background: #f8f9fa;
                    padding: 15px;
                    border-radius: 5px;
                    overflow-x: auto;
                    border-left: 4px solid #3498db;
                }}
                blockquote {{
                    border-left: 4px solid #3498db;
                    padding-left: 15px;
                    margin-left: 0;
                    font-style: italic;
                    background: #f8f9fa;
                    padding: 10px 15px;
                }}
                table {{
                    border-collapse: collapse;
                    width: 100%;
                    margin: 15px 0;
                }}
                th, td {{
                    border: 1px solid #ddd;
                    padding: 8px 12px;
                    text-align: left;
                }}
                th {{
                    background-color: #f8f9fa;
                    font-weight: bold;
                }}
                ul, ol {{
                    padding-left: 20px;
                }}
                .footer {{
                    margin-top: 50px;
                    padding-top: 20px;
                    border-top: 1px solid #eee;
                    font-size: 0.9em;
                    color: #666;
                    text-align: center;
                }}
            </style>
        </head>
        <body>
            {html_content}
            <div class="footer">
                Generated from: {Path(md_file_path).name} | AI Automation Insiders Academy
            </div>
        </body>
        </html>
        """
        
        # Generate PDF filename
        pdf_filename = Path(md_file_path).stem + '.pdf'
        pdf_path = os.path.join(output_dir, pdf_filename)
        
        # Convert HTML to PDF using WeasyPrint
        weasyprint.HTML(string=styled_html).write_pdf(pdf_path)
        
        print(f"✅ Converted: {Path(md_file_path).name} → {pdf_filename}")
        return True
        
    except Exception as e:
        print(f"❌ Error converting {md_file_path}: {str(e)}")
        return False

def main():
    # Base directory
    base_dir = "/Users/brittanymurphy/Desktop/Butler/Projects/01_Butler_AI_Academy"
    
    # Create PDF output directory
    pdf_dir = os.path.join(base_dir, "PDF_Downloads")
    os.makedirs(pdf_dir, exist_ok=True)
    
    # Create subdirectories for organization
    subdirs = {
        "Course_Content": "Course Content",
        "Documentation": "Documentation", 
        "Skool_Community": "Community Structure",
        "Automation_Blueprints": "Automation Guides",
        "Content_Creation": "Content Creation",
        "Audiobook_Content": "Audiobook Scripts",
        "Animation_Scripts": "Animation Scripts"
    }
    
    for subdir in subdirs.values():
        os.makedirs(os.path.join(pdf_dir, subdir), exist_ok=True)
    
    print("🚀 Starting MD to PDF conversion for AI Automation Insiders Academy...")
    print("=" * 70)
    
    # Track conversion stats
    total_files = 0
    successful_conversions = 0
    
    # Find and convert all unique MD files (avoid duplicates)
    processed_files = set()
    
    for root, dirs, files in os.walk(base_dir):
        # Skip the Local_Preview/server duplicates
        if "Local_Preview/server" in root:
            continue
            
        for file in files:
            if file.endswith('.md'):
                md_path = os.path.join(root, file)
                
                # Skip if we've already processed this filename
                if file in processed_files:
                    continue
                    
                processed_files.add(file)
                total_files += 1
                
                # Determine output subdirectory
                output_subdir = pdf_dir
                for folder, friendly_name in subdirs.items():
                    if folder in root:
                        output_subdir = os.path.join(pdf_dir, friendly_name)
                        break
                
                # Convert the file
                if convert_md_to_pdf(md_path, output_subdir):
                    successful_conversions += 1
    
    print("=" * 70)
    print(f"✅ Conversion Complete!")
    print(f"📊 Successfully converted {successful_conversions}/{total_files} files")
    print(f"📁 PDFs saved to: {pdf_dir}")
    print("\n🎯 Ready for AI Automation Insiders Academy launch!")

if __name__ == "__main__":
    main()