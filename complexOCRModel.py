import torch
from PIL import Image
import io

from surya.detection import DetectionPredictor

from transformers import VisionEncoderDecoderModel, TrOCRProcessor


class SuryaDetectTrocrRecognize:
    def __init__(self, recognizer_model_name='microsoft/trocr-base-printed'):
        
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        self.detector = DetectionPredictor(device=self.device)
        
        self.recognizer_processor = TrOCRProcessor.from_pretrained(
            recognizer_model_name
        )
        self.recognizer_model = VisionEncoderDecoderModel.from_pretrained(
            recognizer_model_name
        ).float().to(self.device)
        

    def read_text_from_bytes(self, image_bytes):

        try:
            image_stream = io.BytesIO(image_bytes)
            pil_image = Image.open(image_stream).convert("RGB")
            
            predictions = self.detector([pil_image])
            bboxes = predictions[0].bboxes
            
            if not bboxes:
                print("No text found in image.")
                return ""

            recognized_lines = []
            
            for i, bbox in enumerate(bboxes):
                cropped_image = pil_image.crop(bbox.bbox)
                
                pixel_values = self.recognizer_processor(
                    images=cropped_image, 
                    return_tensors="pt"
                ).pixel_values.to(self.device).float()
                
                generated_ids = self.recognizer_model.generate(pixel_values)
                
                line_text = self.recognizer_processor.batch_decode(
                    generated_ids, 
                    skip_special_tokens=True
                )[0]
                
                recognized_lines.append(line_text)

            return " ".join(recognized_lines)
            
        except Exception as e:
            print(f"An error occurred during the OCR pipeline: {e}")
            return ""
