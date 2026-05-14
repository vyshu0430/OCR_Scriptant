"""
MinerU-Based Document Processing Pipeline
Implements the complete 10-step extraction process with proper model orchestration.
"""

import os
import json
from typing import Dict, Any, List
from pathlib import Path
import subprocess
import tempfile
import shutil


class MinerUPipeline:
    """
    Complete MinerU pipeline following the proper extraction workflow:
    
    1. Document Layout Detection (DocLayout-YOLO)
    2. Text Extraction (pdfminer.six, pypdfium2)
    3. OCR - Text Recognition (PaddleOCR)
    4. Table Detection & Structure (RapidTable)
    5. Formula Recognition (UniMERNet)
    6. Image Extraction
    7. Language Detection (fast-langdetect)
    8. Vision-Language Models (VLM backend)
    9. Reading Order & Structure Reconstruction
    10. Post-processing & Cleaning
    """
    
    def __init__(self, backend: str = "auto"):
        """
        Initialize MinerU Pipeline
        
        Args:
            backend: Processing backend
                - "auto": Automatic selection
                - "pdf": PDF-based extraction (fastest, text PDFs only)
                - "ocr": OCR-based (for scanned documents)
                - "vlm": Vision-Language Model (most accurate, slowest)
                - "hybrid": Combination of methods
        """
        self.backend = backend
        self.temp_dir = None
        
        # Verify MinerU is installed
        try:
            result = subprocess.run(
                ["mineru", "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            print(f"✓ MinerU detected: {result.stdout.strip()}")
        except (subprocess.TimeoutExpired, FileNotFoundError) as e:
            raise RuntimeError(
                "MinerU is not installed or not in PATH. "
                "Install with: uv pip install 'mineru[all]' --system"
            ) from e
    
    def process(self, file_path: str, output_dir: str = None) -> Dict[str, Any]:
        """
        Process document through complete MinerU pipeline
        
        Args:
            file_path: Path to input PDF/image
            output_dir: Optional output directory (temp dir used if None)
            
        Returns:
            Dictionary containing:
                - status: "success" or "error"
                - data: Extracted content (structured)
                - metadata: Processing metadata
                - output_path: Path to output files
        """
        
        # Validate input
        if not os.path.exists(file_path):
            return {"status": "error", "error": f"File not found: {file_path}"}
        
        # Create output directory
        if output_dir is None:
            self.temp_dir = tempfile.mkdtemp(prefix="mineru_")
            output_dir = self.temp_dir
        else:
            os.makedirs(output_dir, exist_ok=True)
        
        try:
            # Run MinerU CLI with proper configuration
            result = self._run_mineru(file_path, output_dir)
            
            if result["status"] == "success":
                # Parse output files
                parsed_data = self._parse_output(output_dir)
                result["data"] = parsed_data
                result["output_path"] = output_dir
            
            return result
            
        except Exception as e:
            import traceback
            return {
                "status": "error",
                "error": str(e),
                "traceback": traceback.format_exc()
            }
    
    def _run_mineru(self, input_path: str, output_dir: str) -> Dict[str, Any]:
        """
        Execute MinerU CLI with proper arguments
        
        MinerU Pipeline Steps (Automatic):
        1. Layout Detection → DocLayout-YOLO identifies regions
        2. Text Extraction → Direct PDF text or OCR
        3. Table Recognition → RapidTable extracts structure
        4. Formula Recognition → UniMERNet converts to LaTeX
        5. Image Extraction → Crops and saves images
        6. Language Detection → fast-langdetect
        7. VLM Enhancement → Optional semantic understanding
        8. Reading Order → Spatial heuristics + ML
        9. Structure Reconstruction → Builds hierarchy
        10. Post-processing → Removes noise
        """
        
        # Build command
        cmd = [
            "mineru",
            "-p", input_path,           # Input PDF path
            "-o", output_dir,            # Output directory
            "-b", self.backend,          # Backend selection
            "--lang", "auto",            # Auto language detection
            "--layout-model", "doclayout_yolo",  # Layout detection model
            "--formula-enable", "true",  # Enable formula recognition
            "--table-enable", "true",    # Enable table extraction
        ]
        
        print(f"🚀 Running MinerU Pipeline:")
        print(f"   Command: {' '.join(cmd)}")
        print(f"   Backend: {self.backend}")
        print(f"   Output: {output_dir}")
        
        try:
            # Run with timeout (large PDFs can take time)
            process = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300,  # 5 minute timeout
                check=False   # Don't raise on non-zero exit
            )
            
            if process.returncode == 0:
                print("✓ MinerU processing completed successfully")
                return {
                    "status": "success",
                    "stdout": process.stdout,
                    "stderr": process.stderr
                }
            else:
                print(f"✗ MinerU failed with exit code {process.returncode}")
                return {
                    "status": "error",
                    "error": f"MinerU exit code {process.returncode}",
                    "stdout": process.stdout,
                    "stderr": process.stderr
                }
                
        except subprocess.TimeoutExpired:
            return {
                "status": "error",
                "error": "MinerU processing timeout (>5 minutes)"
            }
        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }
    
    def _parse_output(self, output_dir: str) -> Dict[str, Any]:
        """
        Parse MinerU output files into structured format
        
        MinerU typically outputs:
        - content.md: Markdown with extracted text
        - layout.json: Layout detection results
        - images/: Extracted images
        - tables/: Extracted tables (HTML/CSV)
        - formulas/: LaTeX formulas
        """
        
        output_path = Path(output_dir)
        result = {
            "pages": [],
            "metadata": {},
            "assets": {
                "images": [],
                "tables": [],
                "formulas": []
            }
        }
        
        # Parse markdown content
        md_file = output_path / "content.md"
        if md_file.exists():
            with open(md_file, "r", encoding="utf-8") as f:
                result["markdown"] = f.read()
        
        # Parse layout JSON
        layout_file = output_path / "layout.json"
        if layout_file.exists():
            with open(layout_file, "r", encoding="utf-8") as f:
                result["layout"] = json.load(f)
        
        # Collect images
        images_dir = output_path / "images"
        if images_dir.exists():
            result["assets"]["images"] = [
                str(img.relative_to(output_path))
                for img in images_dir.glob("*")
            ]
        
        # Collect tables
        tables_dir = output_path / "tables"
        if tables_dir.exists():
            result["assets"]["tables"] = [
                str(tbl.relative_to(output_path))
                for tbl in tables_dir.glob("*")
            ]
        
        # Collect formulas
        formulas_dir = output_path / "formulas"
        if formulas_dir.exists():
            result["assets"]["formulas"] = [
                str(formula.relative_to(output_path))
                for formula in formulas_dir.glob("*")
            ]
        
        return result
    
    def cleanup(self):
        """Clean up temporary directory"""
        if self.temp_dir and os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
            print(f"✓ Cleaned up temp directory: {self.temp_dir}")
    
    def __del__(self):
        """Destructor to ensure cleanup"""
        self.cleanup()


# Convenience function for quick processing
def process_with_mineru(
    file_path: str,
    backend: str = "auto",
    output_dir: str = None
) -> Dict[str, Any]:
    """
    Quick processing function
    
    Example:
        result = process_with_mineru("document.pdf", backend="hybrid")
        print(result["data"]["markdown"])
    """
    pipeline = MinerUPipeline(backend=backend)
    try:
        return pipeline.process(file_path, output_dir)
    finally:
        pipeline.cleanup()
