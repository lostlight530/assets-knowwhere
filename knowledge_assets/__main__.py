import sys
from .asset_cli import main

if __name__ == "__main__":
    if len(sys.argv)>1 and sys.argv[1]=="atlas":
        from .atlas_cli import main as atlas_main
        sys.argv.pop(1)
        raise SystemExit(atlas_main())
    raise SystemExit(main())
