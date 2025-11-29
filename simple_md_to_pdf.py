#!/usr/bin/env python3
"""
Simple MD to HTML converter for PDF generation via browser print
"""
import os
import markdown2
from pathlib import Path

def convert_md_to_html(md_file_path, output_dir):
    """Convert markdown to print-ready HTML"""
    try:
        # Read markdown file
        with open(md_file_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown2.markdown(md_content, extras=['fenced-code-blocks', 'tables', 'header-ids'])
        
        # Create print-optimized HTML
        styled_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>{Path(md_file_path).stem}</title>
            <style>
                @media print {{
                    body {{ margin: 0.5in; }}
                }}
                body {{
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                    line-height: 1.6;
                    max-width: 800px;
                    margin: 0 auto;
                    padding: 20px;
                    color: #333;
                }}
                h1 {{
                    color: #2c3e50;
                    font-size: 2.5em;
                    border-bottom: 3px solid #3498db;
                    padding-bottom: 10px;
                    margin-bottom: 30px;
                }}
                h2 {{
                    color: #2c3e50;
                    font-size: 2em;
                    border-bottom: 2px solid #ecf0f1;
                    padding-bottom: 5px;
                    margin-top: 40px;
                    margin-bottom: 20px;
                }}
                h3 {{
                    color: #2c3e50;
                    font-size: 1.5em;
                    margin-top: 30px;
                    margin-bottom: 15px;
                }}
                h4 {{
                    color: #2c3e50;
                    font-size: 1.2em;
                    margin-top: 25px;
                    margin-bottom: 10px;
                }}
                p {{
                    margin-bottom: 15px;
                    text-align: justify;
                }}
                code {{
                    background: #f8f9fa;
                    padding: 2px 6px;
                    border-radius: 3px;
                    font-size: 0.9em;
                    font-family: 'Monaco', 'Menlo', monospace;
                }}
                pre {{
                    background: #f8f9fa;
                    padding: 20px;
                    border-radius: 5px;
                    overflow-x: auto;
                    border-left: 4px solid #3498db;
                    margin: 20px 0;
                    page-break-inside: avoid;
                }}
                pre code {{
                    background: none;
                    padding: 0;
                }}
                blockquote {{
                    border-left: 4px solid #3498db;
                    padding-left: 20px;
                    margin: 20px 0;
                    font-style: italic;
                    background: #f8f9fa;
                    padding: 15px 20px;
                    border-radius: 0 5px 5px 0;
                }}
                table {{
                    border-collapse: collapse;
                    width: 100%;
                    margin: 20px 0;
                    page-break-inside: avoid;
                }}
                th, td {{
                    border: 1px solid #ddd;
                    padding: 12px 15px;
                    text-align: left;
                }}
                th {{
                    background-color: #f8f9fa;
                    font-weight: bold;
                    color: #2c3e50;
                }}
                tr:nth-child(even) {{
                    background-color: #f9f9f9;
                }}
                ul, ol {{
                    padding-left: 30px;
                    margin-bottom: 20px;
                }}
                li {{
                    margin-bottom: 8px;
                }}
                strong {{
                    color: #2c3e50;
                    font-weight: 700;
                }}
                em {{
                    color: #7f8c8d;
                }}
                .header {{
                    text-align: center;
                    margin-bottom: 40px;
                    padding-bottom: 20px;
                    border-bottom: 2px solid #3498db;
                }}
                .footer {{
                    margin-top: 60px;
                    padding-top: 30px;
                    border-top: 2px solid #ecf0f1;
                    text-align: center;
                    font-size: 0.9em;
                    color: #7f8c8d;
                }}
                .page-break {{
                    page-break-before: always;
                }}
                @page {{
                    margin: 1in;
                    @top-center {{
                        content: "AI Automation Insiders Academy";
                        font-size: 10pt;
                        color: #666;
                    }}
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1 style="border-bottom: none; color: #3498db; margin-bottom: 10px;">🤖 AI Automation Insiders Academy</h1>
                <p style="font-size: 1.1em; color: #666; margin: 0;">Premium Documentation & Training Materials</p>
            </div>
            
            {html_content}
            
            <div class="footer">
                <p><strong>Document:</strong> {Path(md_file_path).name}</p>
                <p><strong>Generated:</strong> {Path(md_file_path).stat().st_mtime}</p>
                <p><strong>AI Automation Insiders Academy</strong> | Transform Ideas Into Income</p>
            </div>
            
            <script>
                // Auto-print functionality
                function printDocument() {{
                    window.print();
                }}
                
                // Add print button
                window.onload = function() {{
                    const button = document.createElement('button');
                    button.innerHTML = '🖨️ Print/Save as PDF';
                    button.style.cssText = 'position: fixed; top: 20px; right: 20px; padding: 10px 20px; background: #3498db; color: white; border: none; border-radius: 5px; cursor: pointer; font-weight: bold; z-index: 1000;';
                    button.onclick = printDocument;
                    document.body.appendChild(button);
                    
                    // Hide print button when printing
                    window.addEventListener('beforeprint', function() {{
                        button.style.display = 'none';
                    }});
                    window.addEventListener('afterprint', function() {{
                        button.style.display = 'block';
                    }});
                }};
            </script>
        </body>
        </html>
        """
        
        # Generate HTML filename  
        html_filename = Path(md_file_path).stem + '.html'
        html_path = os.path.join(output_dir, html_filename)
        
        # Save HTML file
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(styled_html)
        
        print(f"✅ Converted: {Path(md_file_path).name} → {html_filename}")
        return html_path
        
    except Exception as e:
        print(f"❌ Error converting {md_file_path}: {str(e)}")
        return None

def main():
    # Base directory
    base_dir = "/Users/brittanymurphy/Desktop/Butler/Projects/01_Butler_AI_Academy"
    
    # Create HTML output directory  
    html_dir = os.path.join(base_dir, "PDF_Ready_HTML")
    os.makedirs(html_dir, exist_ok=True)
    
    # Create subdirectories
    subdirs = {
        "Course_Content": "Course_Content",
        "Documentation": "Documentation", 
        "Skool_Community": "Community_Structure",
        "Automation_Blueprints": "Automation_Guides",
        "Content_Creation": "Content_Creation",
        "Audiobook_Content": "Audiobook_Scripts",
        "Animation_Scripts": "Animation_Scripts"
    }
    
    for subdir in subdirs.values():
        os.makedirs(os.path.join(html_dir, subdir), exist_ok=True)
    
    print("🚀 Converting MD files to Print-Ready HTML for AI Automation Insiders Academy...")
    print("=" * 80)
    
    # Track conversion stats
    total_files = 0
    successful_conversions = 0
    html_files = []
    
    # Process key files first
    key_files = [
        "MASTER.md",
        "README.md"
    ]
    
    # Find and convert all unique MD files
    processed_files = set()
    
    for root, dirs, files in os.walk(base_dir):
        # Skip the Local_Preview/server duplicates
        if "Local_Preview/server" in root:
            continue
            
        for file in files:
            if file.endswith('.md'):
                md_path = os.path.join(root, file)
                
                # Skip if already processed
                if file in processed_files:
                    continue
                    
                processed_files.add(file)
                total_files += 1
                
                # Determine output subdirectory
                output_subdir = html_dir
                for folder, friendly_name in subdirs.items():
                    if folder in root:
                        output_subdir = os.path.join(html_dir, friendly_name)
                        break
                
                # Convert the file
                html_path = convert_md_to_html(md_path, output_subdir)
                if html_path:
                    successful_conversions += 1
                    html_files.append(html_path)
    
    # Create index page with all documents
    create_index_page(html_dir, html_files, subdirs)
    
    print("=" * 80)
    print(f"✅ Conversion Complete!")
    print(f"📊 Successfully converted {successful_conversions}/{total_files} files")
    print(f"📁 HTML files saved to: {html_dir}")
    print(f"🌐 Open index.html in browser and use Ctrl+P to save as PDF")
    print(f"📄 Each HTML file has a print button for easy PDF conversion")

def create_index_page(html_dir, html_files, subdirs):
    """Create an index page with links to all documents"""
    index_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>AI Automation Insiders Academy - Document Library</title>
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
                max-width: 1000px;
                margin: 0 auto;
                padding: 40px 20px;
                background: #f8f9fa;
            }}
            .container {{
                background: white;
                padding: 40px;
                border-radius: 10px;
                box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            }}
            h1 {{
                color: #2c3e50;
                text-align: center;
                border-bottom: 3px solid #3498db;
                padding-bottom: 20px;
                margin-bottom: 40px;
            }}
            .section {{
                margin-bottom: 40px;
            }}
            .section h2 {{
                color: #3498db;
                border-bottom: 2px solid #ecf0f1;
                padding-bottom: 10px;
            }}
            .file-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 20px;
                margin-top: 20px;
            }}
            .file-card {{
                background: #f8f9fa;
                padding: 20px;
                border-radius: 8px;
                border-left: 4px solid #3498db;
            }}
            .file-card h3 {{
                margin: 0 0 10px 0;
                color: #2c3e50;
            }}
            .file-card a {{
                color: #3498db;
                text-decoration: none;
                font-weight: bold;
            }}
            .file-card a:hover {{
                color: #2980b9;
                text-decoration: underline;
            }}
            .instructions {{
                background: #fff3cd;
                border: 1px solid #ffeaa7;
                padding: 20px;
                border-radius: 8px;
                margin-bottom: 30px;
            }}
            .footer {{
                text-align: center;
                margin-top: 50px;
                padding-top: 30px;
                border-top: 2px solid #ecf0f1;
                color: #666;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🤖 AI Automation Insiders Academy<br>Document Library</h1>
            
            <div class="instructions">
                <h3>📄 How to Create PDFs:</h3>
                <ol>
                    <li>Click any document link below</li>
                    <li>Click the "🖨️ Print/Save as PDF" button</li>
                    <li>In print dialog, choose "Save as PDF"</li>
                    <li>Your professional PDF is ready!</li>
                </ol>
            </div>
            
            <div class="section">
                <h2>📋 Master Documentation</h2>
                <div class="file-grid">
                    <div class="file-card">
                        <h3>Master Reference Guide</h3>
                        <p>Complete framework and business plan</p>
                        <a href="MASTER.html">View Document →</a>
                    </div>
                </div>
            </div>
    """
    
    # Add sections for each subdirectory
    for folder, friendly_name in subdirs.items():
        section_files = [f for f in html_files if friendly_name in f]
        if section_files:
            index_html += f"""
            <div class="section">
                <h2>📁 {friendly_name.replace('_', ' ').title()}</h2>
                <div class="file-grid">
            """
            
            for file_path in section_files:
                filename = Path(file_path).name
                display_name = Path(file_path).stem.replace('_', ' ').title()
                relative_path = os.path.relpath(file_path, html_dir)
                
                index_html += f"""
                    <div class="file-card">
                        <h3>{display_name}</h3>
                        <a href="{relative_path}">View Document →</a>
                    </div>
                """
            
            index_html += "</div></div>"
    
    index_html += """
            <div class="footer">
                <p><strong>AI Automation Insiders Academy</strong></p>
                <p>Transform Your Ideas Into Income with AI Automation</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    # Save index file
    with open(os.path.join(html_dir, "index.html"), 'w', encoding='utf-8') as f:
        f.write(index_html)
    
    print(f"📋 Created index page: {html_dir}/index.html")

if __name__ == "__main__":
    main()