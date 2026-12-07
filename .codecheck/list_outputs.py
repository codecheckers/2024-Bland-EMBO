from pathlib import Path
import os
import sys
import yaml

def main():
    os.chdir(Path(__file__).parent.parent)

    paths = list(Path().glob('scripts/Analysis/**/Figs/*.png'))
    entries = [{'file': str(path), 'comment': ''} for path in paths]
    manifest = {'manifest': entries}
    print(yaml.safe_dump(manifest, sort_keys=False), end="")



if __name__ == "__main__":
    main()