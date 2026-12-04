
import sys
import json
import requests
from pathlib import Path
from src.Synthesizer import Synthesizer

def fetchLatestSchema(root_dir):
    '''
        Fetch the latest schema from the server.
    '''
    url = "https://vishalpalaniappan.github.io/artha-primitives/img/artha.schema.json"
    save_path = root_dir / "schema" / "artha.schema.json"

    save_path.parent.mkdir(parents=True, exist_ok=True)

    response = requests.get(url, timeout=60)
    response.raise_for_status()

    # Save to disk
    save_path.write_bytes(response.content)
    print(f"Saved schema to: {save_path}")
    
    return json.loads(response.content)


def main(argv):
    '''
        Fetch the schema, read the narrative and run the synthesizer.
    '''
    root_dir = Path(__file__).resolve().parent.parent

    file_path = Path(sys.argv[1])

    # Try to read the narrative in artha IR form
    try:
        with open(file_path, "r") as f:
            arthaIR = json.loads(f.read())
    except Exception as exc:
        print(f"Could not read {file_path}.")
        return False

    # Fetch the latest schema
    schema = fetchLatestSchema(root_dir)

    # Synthesize the implementation and generate the output
    synthesizer = Synthesizer(arthaIR, schema)
    synthesizer.generateOutput()

    print("Finished synthesizing narrative.")

if "__main__" == __name__:
    sys.exit(main(sys.argv))
