"""Builds the owner's Shorts ideas page. Usage: python3 page/build.py OUT_DIR (put the videos and pictures in OUT_DIR too)."""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(here))
from ideas import ideas, SHORT
j = lambda x: json.dumps(x, ensure_ascii=False).replace("<", "\\u003c")
open(os.path.join(sys.argv[1], "index.html"), "w").write(open(os.path.join(here, "template.html")).read().replace("__IDEAS__", j(ideas)).replace("__SHORT__", j(SHORT)))
