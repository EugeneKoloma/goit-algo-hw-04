from pathlib import Path

def copy_file(file: Path, new_source: Path) -> None:
    folder = Path(new_source / file.suffix.lstrip('.'))
    folder.mkdir(parents=True, exist_ok=True)
    with file.open('rb') as file_to_copy, open(folder / file.name, 'wb') as new_file:
        new_file.write(file_to_copy.read())

def copy_files_from_dir(path: Path, new_source: Path) -> None:
    entries = path.iterdir()
    for entry in entries:
        if entry.is_file():
            copy_file(entry, new_source)
        else:
            copy_files_from_dir(entry, new_source)

if __name__ == '__main__':
    try:
        paths = input('Enter paths: ')
        source, *rest = paths.split()
        destination = rest[0] if rest else 'dist'

        copy_files_from_dir(Path(source), Path(destination))
    except FileNotFoundError:
        raise ValueError('Invalid path')
    except PermissionError:
        raise ValueError('No permissions to access')