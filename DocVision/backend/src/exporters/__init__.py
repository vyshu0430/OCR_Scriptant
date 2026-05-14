
from src.exporters.word_exporter import WordExporter
from src.exporters.html_exporter import HtmlExporter
from src.exporters.latex_exporter import LatexExporter

class ExporterFactory:
    @staticmethod
    def get_exporter(format_type):
        if format_type == "docx":
            return WordExporter()
        elif format_type == "html":
            return HtmlExporter()
        elif format_type == "latex":
            return LatexExporter()
        else:
            raise ValueError(f"Unknown format: {format_type}")
