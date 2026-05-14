
class LatexExporter:
    def export(self, data, output_path):
        """
        Exports to LaTeX.
        """
        try:
            latex = r"""\documentclass{article}
\usepackage{graphicx}
\usepackage{amsmath}
\usepackage{hyperref}
\begin{document}
"""
            for page in data:
                latex += f"\\section*{{Page {page['page']}}}\n"
                
                blocks = page.get('blocks', [])
                for block in blocks:
                    b_type = block.get('type')
                    content = block.get('content', '').replace("_", "\_").replace("%", "\%") # Basic escape
                    
                    if b_type == 'title':
                        latex += f"\\section{{{content}}}\n"
                    elif b_type == 'header':
                        latex += f"\\subsection{{{content}}}\n"
                    elif b_type == 'text':
                        latex += f"{content}\n\n"
                    elif b_type == 'list':
                        latex += f"\\begin{{itemize}}\n\\item {content}\n\\end{{itemize}}\n"
                    elif b_type == 'equation':
                        lat = block.get('latex', content)
                        latex += f"\\begin{{equation}}\n{lat}\n\\end{{equation}}\n"
                    elif b_type == 'figure':
                        label = block.get('label', 'Figure')
                        latex += f"\\begin{{figure}}[h]\n\\centering\n% Image here\n\\caption{{{label}}}\n\\end{{figure}}\n"
                    elif b_type == 'table':
                        # Convert HTML to LaTeX table? Hard.
                        latex += f"% Table Placeholder\n"

            latex += r"\end{document}"
            
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(latex)
            return True
        
        except Exception as e:
            print(f"Export to LaTeX failed: {e}")
            return False
