def process_data(raw_data):
    # simple structuring (can be improved later)
    return {
        "combined_text": raw_data["text"],
        "images": raw_data["images"]
    }