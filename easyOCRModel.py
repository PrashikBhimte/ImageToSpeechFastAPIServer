# import easyocr

# class OcrReader:
    
#     def __init__(self):
#         self.reader = easyocr.Reader(['en'], gpu=True)

#     def read_text_from_file(self, file_path):
#         results = self.reader.readtext(file_path)
#         if not results:
#             print(f"No text found.")
#             return ""
        
#         text_list = [text for (bbox, text, confidence) in results]
#         combined_text = " ".join(text_list)
    
#         return combined_text

import easyocr

class OcrReader:
    
    def __init__(self, languages=['en'], gpu=True):
        
        self.reader = easyocr.Reader(languages, gpu=gpu)

    def read_text_from_bytes(self, image_bytes):
        try:
            extracted_text_list = self.reader.readtext(
                image_bytes, 
                detail=0, 
                paragraph=True
            )
            
            full_text = " ".join(extracted_text_list)
            return full_text
        
        except Exception as e:
            print(f"Error during OCR processing: {e}")
            return ""