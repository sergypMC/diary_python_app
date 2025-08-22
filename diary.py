import json
import datetime
from dataclasses import dataclass, asdict
from typing import List, Optional
import os
from logger import logger

@dataclass
class DiaryEntry:
    title: str
    content: str
    date: datetime.datetime
    tags: List[str]
    id: Optional[str] = None

    def __post_init__(self):
        if not self.id:
            self.id = datetime.datetime.now().strftime('%Y%m%d%H%M%S')

class DiaryManager:
    def __init__(self, storage_dir: str = '.'):
        self.storage_dir = storage_dir
        import os
        os.makedirs(storage_dir, exist_ok=True)

    def save_entry(self, entry: DiaryEntry) -> str:
        """Save diary entry to .drj file (JSON format with custom extension)"""
        filename = f"{entry.id}.drj"
        filepath = os.path.join(self.storage_dir, filename)
        
        # Convert datetime to ISO format string for JSON serialization
        entry_dict = asdict(entry)
        entry_dict['date'] = entry.date.isoformat()
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(entry_dict, f, ensure_ascii=False, indent=2)
        
        return filepath

    def add_tag(self, entry: DiaryEntry, tag: str) -> None:
        """Add a tag to a diary entry"""
        if tag not in entry.tags:
            entry.tags.append(tag)

    def get_entries_by_tag(self, tag: str) -> List[DiaryEntry]:
        """Get all diary entries with a specific tag"""
        import os
        entries = []
        for filename in os.listdir(self.storage_dir):
            if filename.endswith('.drj'):
                entry = self.load_entry(os.path.join(self.storage_dir, filename))
                if entry and tag in entry.tags:
                    entries.append(entry)
        return entries

    def load_entry(self, filepath: str) -> Optional[DiaryEntry]:
        """Load a diary entry from a .drj file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                data['date'] = datetime.datetime.fromisoformat(data['date'])
                return DiaryEntry(**data)
        except Exception as e:
            logger.error(f"加载日记失败: {e}")
            return None

# Example usage
if __name__ == '__main__':
    # Create diary manager
    manager = DiaryManager()
    
    # Create new entry
    new_entry = DiaryEntry(
        title="我的第一篇日记",
        content="今天天气很好，心情也不错！",
        date=datetime.datetime.now(),
        tags=["心情", "日常"]
    )
    
    # Add another tag
    manager.add_tag(new_entry, "开心")
    
    # Save entry
    file_path = manager.save_entry(new_entry)
    logger.info(f"日记已保存至: {file_path}")
    
    # Load and display entry
    loaded_entry = manager.load_entry(file_path)
    if loaded_entry:
        logger.info(f"\n加载的日记:\n标题: {loaded_entry.title}\n日期: {loaded_entry.date}\n标签: {loaded_entry.tags}\n内容: {loaded_entry.content}")