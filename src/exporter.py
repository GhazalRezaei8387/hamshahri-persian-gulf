import json
import pandas as pd
from pathlib import Path


def export_data(data, output_dir="data/processed"):
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    columns = [
        "title",
        "content",
        "tags",
        "published_at",
        "url"
    ]

    # Save JSON
    json_file = output_path / "hamshahri_persian_gulf.json"

    with open(json_file, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    # Prepare Excel data
    dataframe = pd.DataFrame(data, columns=columns)

    dataframe["tags"] = dataframe["tags"].apply(
        lambda tags: " | ".join(tags) if isinstance(tags, list) else ""
    )

    excel_file = output_path / "hamshahri_persian_gulf.xlsx"
    dataframe.to_excel(excel_file, index=False)

    print(f"JSON saved: {json_file}")
    print(f"Excel saved: {excel_file}")
    print(f"Total records: {len(dataframe)}")
