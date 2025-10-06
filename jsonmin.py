#!/usr/bin/env python3
import json
import sys

def minify_json(input_file, output_file=None):
    """Minify a JSON file."""
    try:
        with open(input_file, 'r') as f:
            data = json.load(f)

        minified = json.dumps(data, separators=(',', ':'))

        if output_file:
            with open(output_file, 'w') as f:
                f.write(minified)
            print(f"Minified JSON saved to {output_file}")
        else:
            print(minified)

    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON - {e}")
        sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print("Usage: jsonmin.py <input_file> [output_file]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    minify_json(input_file, output_file)

if __name__ == "__main__":
    main()
