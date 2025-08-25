def file_processor():
    """
    A program that reads a file, modifies its content, and writes to a new file
    with comprehensive error handling.
    """
    
    print("📁 File Processor Program")
    print("=" * 40)
    
    # Ask user for input filename
    input_filename = input("Enter the filename to read: ").strip()
    
    try:
        # Attempt to read the file
        with open(input_filename, 'r', encoding='utf-8') as input_file:
            content = input_file.read()
        
        print(f"✅ Successfully read '{input_filename}'")
        
        # Process the content (modify as needed)
        processed_content = process_text(content)
        
        # Ask user for output filename
        output_filename = input("Enter the output filename: ").strip()
        
        # Write processed content to new file
        with open(output_filename, 'w', encoding='utf-8') as output_file:
            output_file.write(processed_content)
        # The emojis are quite necessary in my opinion
        print(f"✅ Success! Processed content written to '{output_filename}'")
        print(f"📊 Original file size: {len(content)} characters")
        print(f"📊 Processed file size: {len(processed_content)} characters")
        
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_filename}' was not found.")
        print("   Please check the filename and try again.")
    
    except PermissionError:
        print(f"❌ Error: Permission denied to read '{input_filename}'.")
        print("   You may not have the necessary permissions.")
    
    except UnicodeDecodeError:
        print(f"❌ Error: Cannot decode the file '{input_filename}'.")
        print("   The file might be binary or use an unsupported encoding.")
    
    except IsADirectoryError:
        print(f"❌ Error: '{input_filename}' is a directory, not a file.")
    
    except OSError as e:
        print(f"❌ Operating System Error: {e}")
    
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        print("   Please try again with a different file.")

def process_text(content):
    """
    Process the text content - modify this function as needed
    """
    # Example processing: convert to uppercase and add line numbers
    lines = content.split('\n')
    processed_lines = []
    
    for i, line in enumerate(lines, 1):
        if line.strip():  # Only process non-empty lines
            processed_line = f"LINE {i}: {line.upper()}"
            processed_lines.append(processed_line)
        else:
            processed_lines.append("")  # Keep empty lines
    
    return '\n'.join(processed_lines)

def alternative_processing(content):
    """
    Alternative processing options - uncomment and use as needed
    """
    # Option 1: Simple uppercase
    # return content.upper()
    
    # Option 2: Reverse the content
    # return content[::-1]
    
    # Option 3: Remove extra spaces and newlines
    # import re
    # return re.sub(r'\s+', ' ', content).strip()
    
    # Option 4: Count words and add statistics
    words = content.split()
    word_count = len(words)
    char_count = len(content)
    line_count = content.count('\n') + 1
    
    stats = f"STATISTICS:\nWords: {word_count}\nCharacters: {char_count}\nLines: {line_count}\n\n"
    return stats + content

def create_sample_file():
    """
    Optional: Create a sample file for testing
    """
    sample_content = """Hello! This is a sample text file.
It contains multiple lines of text.
Python file handling is fun and useful.
You can modify this content as needed.
Enjoy programming!"""
    
    with open('sample.txt', 'w', encoding='utf-8') as f:
        f.write(sample_content)
    print("📝 Created sample.txt for testing")

# Main program execution
if __name__ == "__main__":
    print("Choose an option:")
    print("1. Process an existing file")
    print("2. Create a sample file first")
    
    choice = input("Enter your choice (1 or 2): ").strip()
    
    if choice == "2":
        create_sample_file()
        print("\nNow let's process the sample file...\n")
    
    # Run the file processor
    file_processor()
    
    print("\n" + "=" * 40)
    print("Program completed. Thank you for using! 👋")