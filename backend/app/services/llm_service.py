import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Use the latest Gemini 2.5 Flash model
model = genai.GenerativeModel('gemini-2.5-flash')

def generate_section_content(topic: str, section_title: str, document_type: str, context: str = ""):
    """
    Generate content for a specific section based on topic and section title
    """
    try:
        if document_type == "docx":
            prompt = f"""
You are a professional content writer. Generate detailed, well-structured content for a document section.

Document Topic: {topic}
Section Title: {section_title}
{f"Additional Context: {context}" if context else ""}

Requirements:
- Write 3-4 paragraphs of detailed, informative content
- Use professional language
- Make it specific to the section title
- Ensure the content flows naturally
- Do not include the section title in the response, only the content

Generate the content now:
"""
        else:  # pptx
            prompt = f"""
You are a professional presentation content writer. Generate content for a PowerPoint slide.

Presentation Topic: {topic}
Slide Title: {section_title}
{f"Additional Context: {context}" if context else ""}

Requirements:
- Create 4-6 concise bullet points
- Each bullet point should be clear and impactful
- Use professional language
- Keep it focused on the slide title
- Do not include the slide title, only the bullet points
- Format as a simple bulleted list with • or -

Generate the content now:
"""
        
        response = model.generate_content(prompt)
        return response.text.strip()
    
    except Exception as e:
        print(f"Error generating content: {str(e)}")
        raise Exception(f"Failed to generate content: {str(e)}")

def refine_content(original_content: str, refinement_prompt: str, document_type: str):
    """
    Refine existing content based on user instructions
    """
    try:
        prompt = f"""
You are a professional content editor. Refine the following content based on the user's request.

Original Content:
{original_content}

User's Refinement Request: {refinement_prompt}

Requirements:
- Follow the user's instructions precisely
- Maintain the same format as the original ({"paragraphs" if document_type == "docx" else "bullet points"})
- Keep it professional
- Return only the refined content, no explanations

Generate the refined content now:
"""
        
        response = model.generate_content(prompt)
        return response.text.strip()
    
    except Exception as e:
        print(f"Error refining content: {str(e)}")
        raise Exception(f"Failed to refine content: {str(e)}")

def generate_document_outline(topic: str, document_type: str, num_sections: int = 5):
    """
    Generate a document outline/structure based on topic
    """
    try:
        if document_type == "docx":
            prompt = f"""
You are a professional document planner. Generate {num_sections} section titles for a document.

Document Topic: {topic}

Requirements:
- Create exactly {num_sections} section titles
- Make them logical and well-structured
- Use professional language
- Return ONLY the section titles, one per line
- No numbering, no explanations

Generate the section titles now:
"""
        else:  # pptx
            prompt = f"""
You are a professional presentation planner. Generate {num_sections} slide titles for a presentation.

Presentation Topic: {topic}

Requirements:
- Create exactly {num_sections} slide titles
- Make them logical and well-structured
- Use professional language
- Return ONLY the slide titles, one per line
- No numbering, no explanations

Generate the slide titles now:
"""
        
        response = model.generate_content(prompt)
        sections = [line.strip() for line in response.text.strip().split('\n') if line.strip()]
        return sections[:num_sections]
    
    except Exception as e:
        print(f"Error generating outline: {str(e)}")
        raise Exception(f"Failed to generate outline: {str(e)}")