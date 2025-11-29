"""
Examples of how to use Google Generative AI (Gemini) client with credentials.

There are multiple ways to provide credentials to the Google Generative AI client.
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()


# ============================================================================
# METHOD 1: Using genai.configure() with API key from environment variable
# ============================================================================
def method1_env_variable():
    """Recommended: Load API key from environment variable."""
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables")
    
    # Configure the client
    genai.configure(api_key=api_key)
    
    # Create a model
    model = genai.GenerativeModel('gemini-pro')
    
    # Generate content
    response = model.generate_content("What is Python?")
    return response.text


# ============================================================================
# METHOD 2: Direct API key (not recommended for production)
# ============================================================================
def method2_direct_key():
    """Direct API key - only for testing/development."""
    api_key = "your-api-key-here"  # Don't hardcode in production!
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content("Hello!")
    return response.text


# ============================================================================
# METHOD 3: Using Client class (newer SDK approach)
# ============================================================================
def method3_client_class():
    """
    Using the newer Client class approach.
    Note: This might require a different package version.
    """
    try:
        from google.genai import Client
        
        # Initialize with API key
        client = Client(api_key=os.getenv("GOOGLE_API_KEY"))
        
        # Use the client
        model = client.models.generate_content(
            model='gemini-pro',
            contents="What is AI?"
        )
        return model.text
    except ImportError:
        print("Client class not available in this version")
        return None


# ============================================================================
# METHOD 4: Async usage
# ============================================================================
async def method4_async():
    """Async usage with the client."""
    import asyncio
    
    api_key = os.getenv("GOOGLE_API_KEY")
    genai.configure(api_key=api_key)
    
    model = genai.GenerativeModel('gemini-pro')
    
    # Generate content asynchronously
    response = await model.generate_content_async("Explain async programming")
    return response.text


# ============================================================================
# METHOD 5: With custom configuration
# ============================================================================
def method5_with_config():
    """Using genai.configure() with multiple options."""
    genai.configure(
        api_key=os.getenv("GOOGLE_API_KEY"),
        # Optional: Set default model
        # transport='rest',  # or 'grpc'
    )
    
    # Create model with specific parameters
    model = genai.GenerativeModel(
        model_name='gemini-pro',
        generation_config={
            "temperature": 0.7,
            "top_p": 0.8,
            "top_k": 40,
            "max_output_tokens": 1024,
        }
    )
    
    response = model.generate_content("Write a haiku about coding")
    return response.text


# ============================================================================
# Complete Example: Full workflow
# ============================================================================
def complete_example():
    """Complete example showing the full workflow."""
    
    # 1. Load and configure
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("⚠️  Please set GOOGLE_API_KEY in your .env file")
        return
    
    genai.configure(api_key=api_key)
    
    # 2. Create model
    model = genai.GenerativeModel('gemini-pro')
    
    # 3. Generate content
    prompt = "Explain quantum computing in simple terms"
    response = model.generate_content(prompt)
    
    # 4. Access response
    print(f"Prompt: {prompt}")
    print(f"Response: {response.text}")
    print(f"Finish reason: {response.candidates[0].finish_reason}")
    
    return response


if __name__ == "__main__":
    # Run the complete example
    print("Running Google Generative AI example...\n")
    complete_example()

