
class HtmlExporter:
    def export(self, data, output_path):
        """
        Exports to HTML.
        Use markdown2 to convert stored markdown? 
        Or reconstruct from blocks?
        """
        try:
            full_html = "<html><head><style>body { font-family: 'Georgia', 'Times New Roman', serif; max-width: 800px; margin: auto; padding: 20px; color: #333; line-height: 1.6; } h1, h2, h3 { font-family: 'Arial', sans-serif; color: #000; } p { text-align: justify; } table { border-collapse: collapse; width: 100%; margin: 20px 0; } td, th { border: 1px solid #ddd; padding: 12px; } img { max-width: 100%; height: auto; display: block; margin: 10px auto; }</style></head><body>"
            
            for page in data:
                full_html += f"<div class='page' id='page-{page['page']}'>"
                full_html += f"<h2>Page {page['page']}</h2>"
                
                blocks = page.get('blocks', [])
                for block in blocks:
                    b_type = block.get('type')
                    content = block.get('content', '')
                    
                    if b_type == 'title':
                        full_html += f"<h1>{content}</h1>"
                    elif b_type == 'header':
                        full_html += f"<h3>{content}</h3>"
                    elif b_type == 'text':
                         # Convert markdown to html
                         # For now simple replace
                         html_content = content.replace("\n", "<br>").replace("**", "<b>").replace("*", "<i>")
                         full_html += f"<p>{html_content}</p>"
                    elif b_type == 'list':
                        full_html += f"<ul><li>{content}</li></ul>"
                    elif b_type == 'equation':
                        full_html += f"<div class='math'>$${block.get('latex', content)}$$</div>"
                        if 'image' in block:
                             full_html += f"<img src='{block['image']}' /><br>"
                    elif b_type in ['figure', 'image']:
                        img_data = block.get('image') or block.get('content')
                        if img_data and img_data.startswith("data:image"):
                             full_html += f"<img src='{img_data}' />"
                        
                        label = block.get('label')
                        if not label and b_type == 'image':
                            label = f"Image ({block.get('engine', 'extracted')})"
                        if label:
                            full_html += f"<p style='text-align: center;'><i>{label}</i></p>"
                            
                        desc = block.get('description') or block.get('extracted_text')
                        if desc and desc != label:
                            full_html += f"<p style='text-align: center;'>{desc}</p>"
                    elif b_type == 'table':
                        full_html += block.get('html', '')
                
                full_html += "</div><hr>"
            
            full_html += "</body></html>"
            
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(full_html)
            return True
        except Exception as e:
            print(f"Export to HTML failed: {e}")
            return False
