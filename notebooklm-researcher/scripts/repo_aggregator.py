#!/usr/bin/env python3
import os
import sys
import fnmatch

def generate_repo_text(repo_path, output_file):
    # Files and directories to ignore
    ignore_dirs = {'.git', 'node_modules', 'target', 'build', 'dist', '__pycache__', 'venv', '.next'}
    ignore_exts = {'.png', '.jpg', '.jpeg', '.gif', '.ico', '.svg', '.mp4', '.mp3', 
                   '.wav', '.pdf', '.zip', '.tar', '.gz', '.pyc', '.class', '.o'}

    if not os.path.exists(repo_path):
        print(f"Error: Path '{repo_path}' does not exist.")
        sys.exit(1)

    with open(output_file, 'w', encoding='utf-8') as out_f:
        out_f.write(f"# REPOSITORY EXPORT: {os.path.basename(os.path.abspath(repo_path))}\n")
        out_f.write("=" * 80 + "\n\n")

        for root, dirs, files in os.walk(repo_path):
            # Prune ignored directories
            dirs[:] = [d for d in dirs if d not in ignore_dirs]

            for file in files:
                # Skip binary blobs and typical ignore extensions
                _, ext = os.path.splitext(file)
                if ext.lower() in ignore_exts:
                    continue

                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, repo_path)

                try:
                    with open(file_path, 'r', encoding='utf-8') as in_f:
                        content = in_f.read()

                    out_f.write(f"## FILE: {rel_path}\n")
                    out_f.write("-" * 80 + "\n")
                    out_f.write(content)
                    out_f.write("\n\n")
                
                except UnicodeDecodeError:
                    # Silently skip files that aren't valid UTF-8 text (e.g. binaries without extensions)
                    pass
                except Exception as e:
                    print(f"Warning: Could not read '{rel_path}': {e}")

    print(f"Success: Aggregated repo saved to {output_file}")
    
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python repo_aggregator.py <path_to_repo> <output_file.txt>")
        sys.exit(1)
        
    generate_repo_text(sys.argv[1], sys.argv[2])
