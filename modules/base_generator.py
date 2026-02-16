#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import itertools

class BaseGenerator:
    """Base class for wordlist generators"""
    
    SPECIAL_CHARS = "!'^+%&/()=?_<>£#$½{[]}\\|*-¨`,."
    
    def __init__(self, target_word, output_file):
        self.target_word = target_word
        self.output_file = output_file
        self.total_words = 0
        self.last_progress_time = time.time()
        self.estimated_total = 0
    
    def write_word(self, word):
        """Write a single word to output file"""
        try:
            self.output_file.write(word + '\n')
            self.total_words += 1
        except Exception as e:
            print(f"[!] Error writing word: {e}")
    
    def show_progress(self, current, total, stage_name):
        """Show progress every 5 seconds"""
        current_time = time.time()
        if current_time - self.last_progress_time >= 5:
            percentage = (current / total * 100) if total > 0 else 0
            print(f"[{stage_name}] Progress: {percentage:.2f}% ({current}/{total})")
            self.last_progress_time = current_time
    
    def get_number_range(self, min_digits, max_digits):
        """Generate numbers in range"""
        for digits in range(min_digits, max_digits + 1):
            start = 10 ** (digits - 1) if digits > 1 else 0
            end = 10 ** digits
            for num in range(start, end):
                yield str(num)
    
    def get_special_char_combinations(self, min_len, max_len):
        """Generate special character combinations"""
        for length in range(min_len, max_len + 1):
            for combo in itertools.product(self.SPECIAL_CHARS, repeat=length):
                yield ''.join(combo)
    
    def generate_all(self):
        """Override in subclass"""
        raise NotImplementedError
