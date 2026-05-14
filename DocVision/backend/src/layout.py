# import src.shim # Removed shim
import os
import cv2
import numpy as np

class LayoutAnalyzer:
    def __init__(self, engine=None, lang='en'):
        self.engine = engine
        if not self.engine:
            print("Warning: LayoutAnalyzer initialized without engine. Layout analysis will be skipped.")
        else:
            # Apply detection parameters for high-resolution structure analysis
            try:
                # PPStructure -> table_system -> text_detector_module -> predictor -> limit_side_len
                # The structure is complex, let's try a few common paths
                
                # Path 1: Valid for Simple PPStructure
                if hasattr(self.engine, 'text_detector_module'):
                    self.engine.text_detector_module.limit_side_len = 960
                    self.engine.text_detector_module.limit_type = 'min'
                    print("DEBUG: Applied limit_side_len=960 to text_detector_module")
                
                # Path 2: Recursively search? No, too risky.
                # Let's trust that default 960 is good if we set structure_version='PP-StructureV2'
                
            except Exception as e:
                print(f"DEBUG: Could not set custom det limits: {e}")
                
    def detect(self, image):
        """
        Detects regions in the image.
        Returns a list of blocks.
        """
        if isinstance(image, str):
            if os.path.exists(image):
                image = cv2.imread(image)
        
        blocks = []
        
        if self.engine:
            try:
                print("DEBUG: Calling AI Engine via predict()...")
                result = self.engine.predict(image)
                print(f"DEBUG: Raw AI Result Type: {type(result)}")
                
                items_to_process = []
                
                if isinstance(result, list):
                    # PPStructure returns a list of dictionaries [{type, bbox, res, ...}, ...]
                    # Standard OCR might return [[box, (text, conf)], ...]
                    items_to_process = result
                elif isinstance(result, dict):
                     items_to_process = [result]

                for item in items_to_process:
                    block_type = 'text'
                    bbox = None
                    res = None
                    img = None

                    # 1. PP-Structure Dictionary
                    if isinstance(item, dict):
                        block_type = item.get('type', 'text')
                        bbox = item.get('bbox')
                        res = item.get('res')
                        img = item.get('img')
                        
                        # Handle coordinates
                        if bbox is not None:
                            if len(bbox) == 4:
                                bbox = [int(x) for x in bbox]
                            elif len(bbox) == 8:
                                bbox = [int(min(bbox[0::2])), int(min(bbox[1::2])), 
                                        int(max(bbox[0::2])), int(max(bbox[1::2]))]
                        
                        # Fallback for full OCR dict
                        if bbox is None and 'rec_boxes' in item:
                            boxes = item.get('rec_boxes', [])
                            texts = item.get('rec_res') or item.get('rec_texts') or []
                            for i in range(len(boxes)):
                                b = boxes[i]
                                x1, y1, x2, y2 = int(min(b[0::2])), int(min(b[1::2])), int(max(b[0::2])), int(max(b[1::2]))
                                raw_t = texts[i] if i < len(texts) else ""
                                t = str(raw_t[0]) if isinstance(raw_t, (list, tuple)) else str(raw_t)
                                blocks.append(Block("text", [x1, y1, x2, y2], [{'transcription': t}], None))
                            continue
                    
                    # 2. Standard OCR Line
                    elif isinstance(item, (list, tuple)) and len(item) == 2:
                        bbox_raw = item[0]
                        if isinstance(bbox_raw, (list, tuple)):
                            if len(bbox_raw) == 4 and isinstance(bbox_raw[0], (list, tuple)):
                                x1 = int(min(p[0] for p in bbox_raw))
                                y1 = int(min(p[1] for p in bbox_raw))
                                x2 = int(max(p[0] for p in bbox_raw))
                                y2 = int(max(p[1] for p in bbox_raw))
                                bbox = [x1, y1, x2, y2]
                            elif len(bbox_raw) == 8:
                                bbox = [int(min(bbox_raw[0::2])), int(min(bbox_raw[1::2])), 
                                        int(max(bbox_raw[0::2])), int(max(bbox_raw[1::2]))]
                            elif len(bbox_raw) == 4:
                                bbox = [int(x) for x in bbox_raw]

                        res_raw = item[1]
                        if isinstance(res_raw, (list, tuple)) and len(res_raw) >= 1:
                            res = [{'transcription': str(res_raw[0])}]
                        elif isinstance(res_raw, str):
                            res = [{'transcription': res_raw}]

                    if bbox:
                        blocks.append(Block(block_type, bbox, res, img))

                print(f"DEBUG: Final Processed Blocks Count: {len(blocks)}")
                if blocks:
                    return blocks

            except Exception as e:
                import traceback
                traceback.print_exc()
                print(f"Layout Analysis Failed: {e}")

        h, w = image.shape[:2]
        blocks.append(Block('text', [0, 0, w, h], None, image))
        return blocks

class LayoutSorter:
    @staticmethod
    def sort_blocks(blocks):
        """
        Sorts blocks in reading order:
        1. Handle columns by identifying gaps in X-coordinates.
        2. Sort blocks top-to-bottom within those columns.
        """
        if not blocks: return []
        
        # Sort by top coordinate first
        blocks.sort(key=lambda b: b.coordinates[1])
        
        # Heuristic for multi-column detection:
        # Check if any blocks overlap vertically but are separated horizontally.
        cols = []
        for b in blocks:
            placed = False
            for col in cols:
                # Check for overlap with any block in this column
                # A block belongs to a column if its X-center is within a range
                cx = (b.coordinates[0] + b.coordinates[2]) / 2
                col_cx = sum((item.coordinates[0] + item.coordinates[2])/2 for item in col) / len(col)
                if abs(cx - col_cx) < 50: # Close enough to be same column
                    col.append(b)
                    placed = True
                    break
            if not placed:
                cols.append([b])
        
        # Sort columns left-to-right
        cols.sort(key=lambda col: sum(b.coordinates[0] for b in col) / len(col))
        
        sorted_blocks = []
        for col in cols:
            # Sort blocks within column top-to-bottom
            col.sort(key=lambda b: b.coordinates[1])
            sorted_blocks.extend(col)
            
        return sorted_blocks

class Block:
    def __init__(self, type, bbox, res, img):
        self.type = type
        self.coordinates = bbox # [x1, y1, x2, y2]
        self.res = res # OCR result / Table HTML
        self.img = img # Crop of the region (numpy)

    def crop_image(self, full_image):
        if self.img is not None:
             return self.img
        
        # Ensure full_image is valid
        if full_image is None or full_image.size == 0:
            return np.zeros((10, 10, 3), dtype=np.uint8)

        # Handle various coordinate formats [x1, y1, x2, y2]
        try:
            # Ensure coords are ints
            c = [int(v) for v in self.coordinates]
            
            # Clamp to image bounds
            h, w = full_image.shape[:2]
            x1 = max(0, min(c[0], w-1))
            y1 = max(0, min(c[1], h-1))
            x2 = max(x1+1, min(c[2], w))
            y2 = max(y1+1, min(c[3], h))
            
            # Crop
            crop = full_image[y1:y2, x1:x2]
            if crop.size == 0:
                 return np.zeros((10, 10, 3), dtype=np.uint8)
            return crop
            
        except Exception as e:
            print(f"Crop Error: {e} with coords {self.coordinates}")
            return np.zeros((10, 10, 3), dtype=np.uint8)
