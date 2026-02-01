import vertexai
from vertexai.generative_models import GenerativeModel, Part
import os
from typing import List, Optional

class BaseAgent:
    def __init__(self, project_id: Optional[str] = None, location: str = "us-central1", model_name: str = "gemini-1.5-flash"):
        self.project_id = project_id or os.getenv("GOOGLE_CLOUD_PROJECT")
        self.location = location
        if self.project_id:
            vertexai.init(project=self.project_id, location=self.location)
        self.model = GenerativeModel(model_name)
        
    async def generate(self, prompt: str, context: Optional[List[Part]] = None) -> str:
        contents = []
        if context:
            contents.extend(context)
        contents.append(prompt)
        
        response = await self.model.generate_content_async(
            contents,
            generation_config={
                "temperature": 0.2,
                "max_output_tokens": 8192,
            }
        )
        return response.text
    
    async def analyze_document(self, document_bytes: bytes, query: str, mime_type: str = "application/pdf") -> str:
        """Multimodal analysis of documents"""
        document_part = Part.from_data(document_bytes, mime_type=mime_type)
        
        response = await self.model.generate_content_async([
            document_part,
            f"Analyze this document and answer: {query}"
        ])
        return response.text
