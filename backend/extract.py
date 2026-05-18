import argparse
import json
import os
import sys

import sys
import types

# --- SHIM START ---
# Fix for PaddleX wanting old langchain modules
try:
    import langchain
except ImportError:
    pass

import types
import sys

# 1. Shim langchain.docstore.document
try:
    import langchain.docstore.document
except ImportError:
    if "langchain" not in sys.modules:
        sys.modules["langchain"] = types.ModuleType("langchain")
        import langchain
    
    m_docstore = types.ModuleType("langchain.docstore")
    sys.modules["langchain.docstore"] = m_docstore
    langchain.docstore = m_docstore
    
    m_document = types.ModuleType("langchain.docstore.document")
    m_document.Document = type("Document", (), {"__init__": lambda self, c, m=None: None})
    sys.modules["langchain.docstore.document"] = m_document
    m_docstore.document = m_document

# 2. Shim langchain.text_splitter
try:
    import langchain.text_splitter
except ImportError:
    m_text_splitter = types.ModuleType("langchain.text_splitter")
    sys.modules["langchain.text_splitter"] = m_text_splitter
    if "langchain" in sys.modules:
        langchain.text_splitter = m_text_splitter
    
    class RecursiveCharacterTextSplitter:
        def __init__(self, **kwargs): pass
        def split_text(self, text): return [text]
        def create_documents(self, texts, metadatas=None): return []
        
    m_text_splitter.RecursiveCharacterTextSplitter = RecursiveCharacterTextSplitter
# --- SHIM END ---

# Add project root to path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.pipeline import DocumentPipeline
from src.exporters import ExporterFactory


def list_to_markdown(blocks):
    md_output = ""
    for block in blocks:
        b_type = block.get('type')
        content = block.get('content', '')
        
        if b_type == 'title':
            md_output += f"# {content}\n\n"
        elif b_type == 'text':
            md_output += f"{content}\n\n"
        elif b_type == 'list':
            md_output += f"- {content}\n"
        elif b_type == 'equation':
            latex = block.get('latex', '')
            md_output += f"$$\n{latex}\n$$\n\n"
        elif b_type == 'table':
            html = block.get('html', '')
            md_output += f"\n{html}\n\n"
        elif b_type in ['figure', 'image']:
            img_data = block.get('image') or block.get('content')
            label = block.get('label')
            if not label:
                label = f"Image ({block.get('engine', 'extracted')})" if b_type == 'image' else "Figure"
            
            if img_data and img_data.startswith("data:image"):
                md_output += f"![{label}]({img_data})\n\n"
            else:
                md_output += f"![{label}]({block.get('bbox')})\n\n"
                
            desc = block.get('description') or block.get('extracted_text')
            if desc:
                md_output += f"> **Extracted/Description:** {desc}\n\n"
    return md_output

def main():
    parser = argparse.ArgumentParser(description="DocVision Offline Extraction CLI")
    parser.add_argument("input_file", help="Path to input PDF or Image")
    parser.add_argument("--format", choices=["json", "md", "docx", "html", "latex", "all"], default="all", help="Output format")
    args = parser.parse_args()

    if not os.path.exists(args.input_file):
        print(f"Error: File '{args.input_file}' not found.")
        return

    print(f"Initializing pipeline...")
    try:
        pipeline = DocumentPipeline()
    except Exception as e:
        print(f"Failed to initialize pipeline: {e}")
        return

    print(f"Processing '{args.input_file}'...")
    result = pipeline.process(args.input_file)

    if "error" in result:
        print(f"Processing failed: {result['error']}")
        return

    base_name = os.path.splitext(os.path.basename(args.input_file))[0]
    output_dir = os.path.dirname(args.input_file)
    
    # Save JSON
    if args.format in ["json", "all"]:
        json_path = os.path.join(output_dir, f"{base_name}_output.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"Saved JSON: {json_path}")

    # Save Markdown
    if args.format in ["md", "all"]:
        md_path = os.path.join(output_dir, f"{base_name}_output.md")
        # Flatten all pages
        all_blocks = []
        for page in result['data']:
            all_blocks.extend(page['blocks'])
            all_blocks.append({'type': 'text', 'content': '---'}) # Page break
        
        md_content = list_to_markdown(all_blocks)
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(md_content)
        print(f"Saved Markdown: {md_path}")

    # Save Word
    if args.format in ["docx", "all"]:
        docx_path = os.path.join(output_dir, f"{base_name}_output.docx")
        exporter = ExporterFactory.get_exporter("docx")
        if exporter.export(result['data'], docx_path):
            print(f"Saved Word Doc: {docx_path}")

    # Save HTML
    if args.format in ["html", "all"]:
        html_path = os.path.join(output_dir, f"{base_name}_output.html")
        exporter = ExporterFactory.get_exporter("html")
        if exporter.export(result['data'], html_path):
             print(f"Saved HTML: {html_path}")

    # Save LaTeX
    if args.format in ["latex", "all"]:
        tex_path = os.path.join(output_dir, f"{base_name}_output.tex")
        exporter = ExporterFactory.get_exporter("latex")
        if exporter.export(result['data'], tex_path):
             print(f"Saved LaTeX: {tex_path}")


if __name__ == "__main__":
    main()
