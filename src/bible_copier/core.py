from meaningless import WebExtractor

def fetch_passage(reference, verse_max=10000, newlines_max=10000, default_translation="NIV"):
    """
    Obtains a bible passage using the meaningless extractor.
    
    Args:
        reference (str): Bible verse reference, e.g., '2 Peter 1:5-11 (NIV)'
        verse_max (int): Max number of verses per part.
        newlines_max (int): Max number of lines per part.
        default_translation (str): Fallback translation if not specified in reference.
        
    Returns:
        tuple: (parts, verse_reference, translation)
    """
    output_translation = default_translation
    verse_reference = reference

    try:
        opening = reference.index('(')
        closing = reference.index(')')
        # find translation you want
        output_translation = reference[opening + 1:closing]
        # replace in the verse reference
        verse_reference = reference[:opening].strip()
    except ValueError:
        pass

    extractor = WebExtractor(translation=output_translation, output_as_list=True)
    verse_text = extractor.search(verse_reference)
    
    if not verse_text:
        return None, verse_reference, output_translation
            
    verse_remaining = len(verse_text)
    verse_count = 0
    part = ""
    parts = []

    for verse in verse_text:
        part = f"{part}{verse}"
        verse_count = (verse_count + 1) % verse_max
        verse_remaining -= 1
        
        if verse_count <= 0 or verse_remaining <= 0 or part.count("\n") >= newlines_max:
            verse_count = 0
            parts.append(part)
            part = ""
    
    return parts, verse_reference, output_translation
