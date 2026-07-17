# parser.py
# This is our "Magic Key" that unlocks PDF files!

import PyPDF2          # This is our "Lockpick toolkit"
import os              # This helps us check if the file exists on the computer

def extract_text_from_pdf(pdf_path):
    """
    This function takes a PDF file path, opens it, reads every page,
    and returns all the text as one big string.
    """
    
    # Step 1: Check if the file actually exists on the computer
    # If I ask you to bring a toy, but you don't have it, you would say "I can't find it!"
    if not os.path.exists(pdf_path):
        return f"Error: File not found at {pdf_path}"
    
    try:
        # Step 2: Open the PDF file in "read-binary" mode
        # 'rb' means "Read Bytes" - computers don't read PDFs like humans,
        # they read them like long sequences of numbers (bytes).
        with open(pdf_path, 'rb') as file:
            
            # Step 3: Give the file to the PyPDF2 toolkit to understand it
            reader = PyPDF2.PdfReader(file)
            
            # Step 4: Create an empty bucket to hold all the text we find
            all_text = ""
            
            # Step 5: Count how many pages are in the PDF
            # For each page, we take the text and pour it into our bucket
            for page_number in range(len(reader.pages)):
                page = reader.pages[page_number]  # Pick up one page
                page_text = page.extract_text()   # Pull out the text from that page
                all_text = all_text + page_text + "\n"  # Add it to the bucket with a new line
            
            # Step 6: If the bucket is empty, the PDF might be a photo (scanned)
            if not all_text.strip():
                return "Warning: No text found in PDF. It might be a scanned image."
            
            # Step 7: Return the full bucket of text
            return all_text.strip()
            
    except Exception as e:
        # If ANYTHING goes wrong, we catch the error and tell the user nicely
        return f"Error reading PDF: {str(e)}"


# ----------------------------------------------------------------------
# This is the TESTING part.
# When we run this file directly (python backend/parser.py),
# the code below will run and test our Magic Key.
# ----------------------------------------------------------------------

if __name__ == "__main__":
    print("🚀 Testing our PDF Reader...")
    
    # We will look for a PDF file inside the 'uploads' folder
    # For the test, we expect you to put a PDF inside the 'uploads' folder
    # and rename it to 'test.pdf'
    test_pdf_path = "uploads/test.pdf"
    
    # Call our function to extract text
    extracted_text = extract_text_from_pdf(test_pdf_path)
    
    # Print the result on the screen
    print("📄 Here is the text from your PDF:")
    print("-----------------------------------")
    print(extracted_text)
    print("-----------------------------------")