#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from modules.base_generator import BaseGenerator
import itertools

class StandardGenerator(BaseGenerator):
    """Standard wordlist generator with case variations and Turkish to English conversion"""
    
    # Turkish to English character mapping
    TR_TO_EN = {
        'ç': 'c', 'Ç': 'C',
        'ğ': 'g', 'Ğ': 'G',
        'ı': 'i', 'I': 'I',
        'i': 'i', 'İ': 'I',
        'ö': 'o', 'Ö': 'O',
        'ş': 's', 'Ş': 'S',
        'ü': 'u', 'Ü': 'U'
    }
    
    def __init__(self, target_word, output_file):
        super().__init__(target_word, output_file)
        self.word_variants = self.generate_case_variants()
    
    def turkish_to_english(self, text):
        """Convert Turkish characters to English equivalents"""
        result = []
        for char in text:
            result.append(self.TR_TO_EN.get(char, char))
        return ''.join(result)
    
    def generate_case_variants(self):
        """Generate 3 case variants of the target word"""
        variants = []
        
        # 1. All lowercase (original)
        variant1 = self.target_word.lower()
        variants.append(variant1)
        
        # 2. First letter uppercase (Title case)
        variant2 = self.target_word.capitalize()
        variants.append(variant2)
        
        # 3. All uppercase with Turkish to English conversion
        variant3_upper = self.target_word.upper()
        variant3 = self.turkish_to_english(variant3_upper)
        variants.append(variant3)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_variants = []
        for v in variants:
            if v not in seen:
                seen.add(v)
                unique_variants.append(v)
        
        return unique_variants
    
    def generate_all(self):
        """Generate all combinations for standard mode"""
        
        print(f"[+] Generated {len(self.word_variants)} case variants:")
        for i, variant in enumerate(self.word_variants, 1):
            print(f"    {i}. {variant}")
        print()
        
        # 1. Numbers 1-8 + Input variants
        self.generate_numbers_prefix()
        
        # 2. Input variants + Numbers 1-8
        self.generate_numbers_suffix()
        
        # 3. Input variants + SpecChars(1-3)
        self.generate_input_specchars()
        
        # 4. SpecChars(1-3) + Input variants
        self.generate_specchars_input()
        
        # 5. Input variants + Number(1-4) + SpecChars(1-3)
        self.generate_input_number_specchars()
        
        # 6. Input variants + SpecChars(1-3) + Number(1-4)
        self.generate_input_specchars_number()
        
        # 7. Input variants + Number(1-2) + SpecChars(1) + Number(1-4)
        self.generate_input_num_spec_num()
        
        # 8. Input variants + SpecChars(1) + Number(1-4) + SpecChars(1-2)
        self.generate_input_spec_num_spec()
    
    def generate_numbers_prefix(self):
        """Generate: 1-8 digits + Input variants"""
        print("[+] Generating: Numbers(1-8) + Input variants...")
        
        for variant in self.word_variants:
            for num in self.get_number_range(1, 8):
                word = num + variant
                self.write_word(word)
                if self.total_words % 1000 == 0:
                    self.show_progress(self.total_words, 100000000, "Num+Input")
    
    def generate_numbers_suffix(self):
        """Generate: Input variants + 1-8 digits"""
        print("[+] Generating: Input variants + Numbers(1-8)...")
        
        for variant in self.word_variants:
            for num in self.get_number_range(1, 8):
                word = variant + num
                self.write_word(word)
                if self.total_words % 1000 == 0:
                    self.show_progress(self.total_words, 100000000, "Input+Num")
    
    def generate_input_specchars(self):
        """Generate: Input variants + SpecChars(1-3)"""
        print("[+] Generating: Input variants + SpecChars(1-3)...")
        
        count = 0
        total = len(self.word_variants) * (len(self.SPECIAL_CHARS) + len(self.SPECIAL_CHARS)**2 + len(self.SPECIAL_CHARS)**3)
        
        for variant in self.word_variants:
            for spec in self.get_special_char_combinations(1, 3):
                word = variant + spec
                self.write_word(word)
                count += 1
                if count % 5000 == 0:
                    self.show_progress(count, total, "Input+Spec")
    
    def generate_specchars_input(self):
        """Generate: SpecChars(1-3) + Input variants"""
        print("[+] Generating: SpecChars(1-3) + Input variants...")
        
        count = 0
        total = len(self.word_variants) * (len(self.SPECIAL_CHARS) + len(self.SPECIAL_CHARS)**2 + len(self.SPECIAL_CHARS)**3)
        
        for variant in self.word_variants:
            for spec in self.get_special_char_combinations(1, 3):
                word = spec + variant
                self.write_word(word)
                count += 1
                if count % 5000 == 0:
                    self.show_progress(count, total, "Spec+Input")
    
    def generate_input_number_specchars(self):
        """Generate: Input variants + Number(1-4) + SpecChars(1-3)"""
        print("[+] Generating: Input variants + Number(1-4) + SpecChars(1-3)...")
        
        count = 0
        total_estimate = len(self.word_variants) * 10000 * (len(self.SPECIAL_CHARS) + len(self.SPECIAL_CHARS)**2 + len(self.SPECIAL_CHARS)**3)
        
        for variant in self.word_variants:
            for num in self.get_number_range(1, 4):
                for spec in self.get_special_char_combinations(1, 3):
                    word = variant + num + spec
                    self.write_word(word)
                    count += 1
                    if count % 10000 == 0:
                        self.show_progress(count, total_estimate, "Input+Num+Spec")
    
    def generate_input_specchars_number(self):
        """Generate: Input variants + SpecChars(1-3) + Number(1-4)"""
        print("[+] Generating: Input variants + SpecChars(1-3) + Number(1-4)...")
        
        count = 0
        total_estimate = len(self.word_variants) * 10000 * (len(self.SPECIAL_CHARS) + len(self.SPECIAL_CHARS)**2 + len(self.SPECIAL_CHARS)**3)
        
        for variant in self.word_variants:
            for spec in self.get_special_char_combinations(1, 3):
                for num in self.get_number_range(1, 4):
                    word = variant + spec + num
                    self.write_word(word)
                    count += 1
                    if count % 10000 == 0:
                        self.show_progress(count, total_estimate, "Input+Spec+Num")
    
    def generate_input_num_spec_num(self):
        """Generate: Input variants + Number(1-2) + SpecChars(1) + Number(1-4)"""
        print("[+] Generating: Input variants + Number(1-2) + SpecChars(1) + Number(1-4)...")
        
        count = 0
        total_estimate = len(self.word_variants) * 100 * len(self.SPECIAL_CHARS) * 10000
        
        for variant in self.word_variants:
            for num1 in self.get_number_range(1, 2):
                for spec in self.SPECIAL_CHARS:
                    for num2 in self.get_number_range(1, 4):
                        word = variant + num1 + spec + num2
                        self.write_word(word)
                        count += 1
                        if count % 10000 == 0:
                            self.show_progress(count, total_estimate, "Input+Num+Spec+Num")
    
    def generate_input_spec_num_spec(self):
        """Generate: Input variants + SpecChars(1) + Number(1-4) + SpecChars(1-2)"""
        print("[+] Generating: Input variants + SpecChars(1) + Number(1-4) + SpecChars(1-2)...")
        
        count = 0
        total_estimate = len(self.word_variants) * len(self.SPECIAL_CHARS) * 10000 * (len(self.SPECIAL_CHARS) + len(self.SPECIAL_CHARS)**2)
        
        for variant in self.word_variants:
            for spec1 in self.SPECIAL_CHARS:
                for num in self.get_number_range(1, 4):
                    for spec2 in self.get_special_char_combinations(1, 2):
                        word = variant + spec1 + num + spec2
                        self.write_word(word)
                        count += 1
                        if count % 10000 == 0:
                            self.show_progress(count, total_estimate, "Input+Spec+Num+Spec")
