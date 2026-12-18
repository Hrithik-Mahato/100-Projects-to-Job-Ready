from pathlib import Path
import shutil

def organize(source, destination):
    source, destination = Path(source), Path(destination)
    count = 0
    for file in sorted(source.iterdir()):
        if not file.is_file():
            continue
        category = file.suffix.lower().lstrip('.') or 'other'
        folder = destination / category
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / file.name
        if target.exists():
            continue
        shutil.copy2(file, target)
        count += 1
    return count

def main():
    base = Path(__file__).parent
    print('Copied:', organize(base/'sample_files', base/'organized'))

if __name__ == '__main__':
    main()
