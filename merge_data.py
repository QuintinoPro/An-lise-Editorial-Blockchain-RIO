import json
import re

# Read old data
with open('output/blockchainrio_captions.json', 'r', encoding='utf-8') as f:
    old_data = json.load(f)

# Read new data from scratchpad
with open('C:/Users/lucas/.gemini/antigravity/brain/669eb09a-8279-42af-83db-0526373e3187/browser/scratchpad_qjwx6fd2.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract JSON block
match = re.search(r'\[\s*\{.*\}\s*\]', content, re.DOTALL)
if match:
    new_data_str = match.group(0)
    new_data = json.loads(new_data_str)
    
    # Merge
    combined = old_data + new_data
    
    # Save JSON
    with open('output/blockchainrio_captions.json', 'w', encoding='utf-8') as f:
        json.dump(combined, f, indent=2, ensure_ascii=False)
    
    # Save CSV
    import csv
    with open('output/blockchainrio_captions.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=combined[0].keys())
        writer.writeheader()
        writer.writerows(combined)
    print(f"Successfully merged {len(new_data)} new posts. Total: {len(combined)}")
else:
    print("Could not find JSON block in scratchpad")
