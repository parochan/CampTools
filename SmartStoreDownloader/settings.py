import json,os
from config import CONFIG_FILE,DEFAULT_WINDOW_WIDTH,DEFAULT_WINDOW_HEIGHT,DEFAULT_DOWNLOAD_FOLDER
DEFAULT_CONFIG={"window_width":DEFAULT_WINDOW_WIDTH,"window_height":DEFAULT_WINDOW_HEIGHT,"download_folder":DEFAULT_DOWNLOAD_FOLDER}
def load_settings():
    if not os.path.exists(CONFIG_FILE):
        save_settings(DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()
    try:
        with open(CONFIG_FILE,"r",encoding="utf-8") as f:
            c=DEFAULT_CONFIG.copy(); c.update(json.load(f)); return c
    except Exception:
        return DEFAULT_CONFIG.copy()
def save_settings(cfg):
    with open(CONFIG_FILE,"w",encoding="utf-8") as f:
        json.dump(cfg,f,ensure_ascii=False,indent=4)
