#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
import signal

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.banner import show_banner
from modules.standard_generator import StandardGenerator
from modules.special_generator import SpecialGenerator

# Global output file handler
output_file = None
current_generator = None

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully"""
    print("\n\n[!] Ctrl+C detected. Saving current progress...")
    if output_file and not output_file.closed:
        output_file.flush()
        output_file.close()
    print(f"[✓] Wordlist saved successfully!")
    sys.exit(0)

def main():
    global output_file, current_generator
    
    # Register signal handler
    signal.signal(signal.SIGINT, signal_handler)
    
    # Show banner
    show_banner()
    
    # Menu
    print("\n[1] Standard (Basic combinations)")
    print("[2] Special (Advanced with character substitution)")
    print()
    
    try:
        choice = input("Select mode [1/2]: ").strip()
        
        if choice not in ['1', '2']:
            print("[!] Invalid choice. Exiting...")
            sys.exit(1)
        
        # Get target word
        target_word = input("\nEnter the target word: ").strip()
        
        if not target_word:
            print("[!] Target word cannot be empty. Exiting...")
            sys.exit(1)
        
        # Create output filename
        output_filename = f"{target_word}.txt"
        
        # Open output file
        output_file = open(output_filename, 'w', encoding='utf-8')
        
        print(f"\n[+] Starting wordlist generation...")
        print(f"[+] Output file: {output_filename}")
        print(f"[+] Mode: {'Standard' if choice == '1' else 'Special'}\n")
        
        # Select generator
        if choice == '1':
            current_generator = StandardGenerator(target_word, output_file)
        else:
            current_generator = SpecialGenerator(target_word, output_file)
        
        # Run generation
        current_generator.generate_all()
        
        # Close file
        output_file.close()
        
        print(f"\n[✓] Wordlist generation completed!")
        print(f"[✓] Total words generated: {current_generator.total_words}")
        print(f"[✓] Output saved to: {output_filename}\n")
        
    except KeyboardInterrupt:
        signal_handler(None, None)
    except Exception as e:
        print(f"\n[!] Error: {e}")
        if output_file and not output_file.closed:
            output_file.close()
        sys.exit(1)

if __name__ == "__main__":
    main()
