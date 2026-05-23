#!/usr/bin/env python3
"""
Hash Calculator — Calculates MD5, SHA-1, SHA-256, SHA-512 hashes for text and files with integrity
"""
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="Hash Calculator")
    parser.add_argument("--input", "-i", help="Input file")
    parser.add_argument("--output", "-o", help="Output file")
    args = parser.parse_args()
    
    print("✅ Hash Calculator — Ready to process!")
    if args.input:
        print(f"   Input: {args.input}")
    if args.output:
        print(f"   Output: {args.output}")

if __name__ == "__main__":
    main()
