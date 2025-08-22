import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import datetime
import os
from diary import DiaryManager, DiaryEntry
from logger import logger

class DiaryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("日记程序")
        self.root.geometry("800x600")

        # 初始化日记管理器
        self.diary_manager = DiaryManager()
        self.current_save_dir = os.path.abspath(".")
        self.current_file_path = None  # 当前打开的文件路径

        # 语言设置
        self.current_language = "zh_cn"  # 默认简体中文
        self.language_resources = {
            "zh_cn": {
                "app_title": "日记程序",
                "menu_file": "文件",
                "menu_file_new": "新建",
                "menu_file_open": "打开",
                "menu_file_save": "保存",
                "menu_file_save_as": "另存为",
                "menu_file_exit": "退出",
                "menu_view": "查看",
                "menu_view_changelog": "更新日志",
                "menu_view_refresh": "刷新日记列表",
                "menu_help": "帮助",
                "menu_help_about": "关于",
                "menu_settings": "设置",
                "menu_settings_language": "语言",
                "menu_language_zh_cn": "简体中文",
                "menu_language_zh_tw": "繁体中文",
                "menu_language_en": "English",
                "label_diary_list": "日记列表",
                "label_title": "标题:",
                "label_tags": "标签:",
                "label_content": "内容:",
                "label_preset_tags": "预设标签",
                "button_add_tag": "添加标签",
                "button_choose_dir": "选择保存目录",
                "button_save_diary": "保存日记",
                "status_current_dir": "当前保存目录: {}",
                "status_current_file": "当前保存目录: {} | 当前文件: {}",
                "about_title": "关于",
                "about_version": "版本: {}",
                "about_features": "功能: 记录生活点滴，添加心情标签",
                "about_custom_tags": "支持自定义标签和预设标签",
                "about_file_format": "文件格式: .drj (JSON格式)",
                "about_copyright": "© 2025 DamiGameStudio",
                "about_ok": "确定",
                "changelog_title": "更新日志",
                "changelog_not_found": "提示",
                "changelog_not_found_msg": "更新日志文件不存在。",
                "msgbox_success": "成功",
                "msgbox_error": "错误",
                "msgbox_info": "提示",
                "msgbox_save": "保存",
                "msgbox_save_current": "是否保存当前日记?",
                "msgbox_title_content_empty": "标题和内容不能为空!",
                "preset_tag_happy": "开心",
                "preset_tag_sad": "难过",
                "preset_tag_excited": "兴奋",
                "preset_tag_depressed": "沮丧",
                "preset_tag_calm": "平静",
                "preset_tag_angry": "生气",
                "preset_tag_anxious": "焦虑",
                "preset_tag_grateful": "感激",
                "preset_tag_satisfied": "满足",
                "preset_tag_bored": "无聊",
                "preset_tag_moved": "感动",
                "preset_tag_expectant": "期待",
                "preset_tag_thinking": "思考",
                "preset_tag_nostalgic": "怀旧",
                "preset_tag_inspired": "激励",
                "preset_tag_growing": "成长",
                "preset_tag_reflecting": "反思",
                "preset_tag_daily": "日常"
            },
            "zh_tw": {
                "app_title": "日記程式",
                "menu_file": "檔案",
                "menu_file_new": "新增",
                "menu_file_open": "開啟",
                "menu_file_save": "儲存",
                "menu_file_save_as": "另存為",
                "menu_file_exit": "離開",
                "menu_view": "檢視",
                "menu_view_changelog": "更新日誌",
                "menu_view_refresh": "重新整理日記列表",
                "menu_help": "說明",
                "menu_help_about": "關於",
                "menu_settings": "設定",
                "menu_settings_language": "語言",
                "menu_language_zh_cn": "簡體中文",
                "menu_language_zh_tw": "繁體中文",
                "menu_language_en": "English",
                "label_diary_list": "日記列表",
                "label_title": "標題:",
                "label_tags": "標籤:",
                "label_content": "內容:",
                "label_preset_tags": "預設標籤",
                "button_add_tag": "新增標籤",
                "button_choose_dir": "選擇儲存目錄",
                "button_save_diary": "儲存日記",
                "status_current_dir": "目前儲存目錄: {}",
                "status_current_file": "目前儲存目錄: {} | 目前檔案: {}",
                "about_title": "關於",
                "about_version": "版本: {}",
                "about_features": "功能: 記錄生活點滴，新增心情標籤",
                "about_custom_tags": "支援自訂標籤和預設標籤",
                "about_file_format": "檔案格式: .drj (JSON格式)",
                "about_copyright": "© 2025 DamiGameStudio",
                "about_ok": "確定",
                "changelog_title": "更新日誌",
                "changelog_not_found": "提示",
                "changelog_not_found_msg": "更新日誌檔案不存在。",
                "msgbox_success": "成功",
                "msgbox_error": "錯誤",
                "msgbox_info": "提示",
                "msgbox_save": "儲存",
                "msgbox_save_current": "是否儲存目前日記?",
                "msgbox_title_content_empty": "標題和內容不能為空!",
                "preset_tag_happy": "開心",
                "preset_tag_sad": "難過",
                "preset_tag_excited": "興奮",
                "preset_tag_depressed": "沮喪",
                "preset_tag_calm": "平靜",
                "preset_tag_angry": "生氣",
                "preset_tag_anxious": "焦慮",
                "preset_tag_grateful": "感激",
                "preset_tag_satisfied": "滿足",
                "preset_tag_bored": "無聊",
                "preset_tag_moved": "感動",
                "preset_tag_expectant": "期待",
                "preset_tag_thinking": "思考",
                "preset_tag_nostalgic": "懷舊",
                "preset_tag_inspired": "激勵",
                "preset_tag_growing": "成長",
                "preset_tag_reflecting": "反思",
                "preset_tag_daily": "日常"
            },
            "en": {
                "app_title": "Diary App",
                "menu_file": "File",
                "menu_file_new": "New",
                "menu_file_open": "Open",
                "menu_file_save": "Save",
                "menu_file_save_as": "Save As",
                "menu_file_exit": "Exit",
                "menu_view": "View",
                "menu_view_changelog": "Change Log",
                "menu_view_refresh": "Refresh Diary List",
                "menu_help": "Help",
                "menu_help_about": "About",
                "menu_settings": "Settings",
                "menu_settings_language": "Language",
                "menu_language_zh_cn": "Simplified Chinese",
                "menu_language_zh_tw": "Traditional Chinese",
                "menu_language_en": "English",
                "label_diary_list": "Diary List",
                "label_title": "Title:",
                "label_tags": "Tags:",
                "label_content": "Content:",
                "label_preset_tags": "Preset Tags",
                "button_add_tag": "Add Tag",
                "button_choose_dir": "Choose Save Dir",
                "button_save_diary": "Save Diary",
                "status_current_dir": "Current Dir: {}",
                "status_current_file": "Current Dir: {} | Current File: {}",
                "about_title": "About",
                "about_version": "Version: {}",
                "about_features": "Features: Record daily life, add mood tags",
                "about_custom_tags": "Support custom tags and preset tags",
                "about_file_format": "File Format: .drj (JSON format)",
                "about_copyright": "© 2025 DamiGameStudio",
                "about_ok": "OK",
                "changelog_title": "Change Log",
                "changelog_not_found": "Info",
                "changelog_not_found_msg": "Change log file not found.",
                "msgbox_success": "Success",
                "msgbox_error": "Error",
                "msgbox_info": "Info",
                "msgbox_save": "Save",
                "msgbox_save_current": "Do you want to save the current diary?",
                "msgbox_title_content_empty": "Title and content cannot be empty!",
                "preset_tag_happy": "Happy",
                "preset_tag_sad": "Sad",
                "preset_tag_excited": "Excited",
                "preset_tag_depressed": "Depressed",
                "preset_tag_calm": "Calm",
                "preset_tag_angry": "Angry",
                "preset_tag_anxious": "Anxious",
                "preset_tag_grateful": "Grateful",
                "preset_tag_satisfied": "Satisfied",
                "preset_tag_bored": "Bored",
                "preset_tag_moved": "Moved",
                "preset_tag_expectant": "Expectant",
                "preset_tag_thinking": "Thinking",
                "preset_tag_nostalgic": "Nostalgic",
                "preset_tag_inspired": "Inspired",
                "preset_tag_growing": "Growing",
                "preset_tag_reflecting": "Reflecting",
                "preset_tag_daily": "Daily"
            }
        }
        
        # 预设标签ID映射（用于多语言切换）
        self.preset_tag_ids = [
            "preset_tag_happy", "preset_tag_sad", "preset_tag_excited", "preset_tag_depressed", 
            "preset_tag_calm", "preset_tag_angry", "preset_tag_anxious", "preset_tag_grateful", 
            "preset_tag_satisfied", "preset_tag_bored", "preset_tag_moved", "preset_tag_expectant",
            "preset_tag_thinking", "preset_tag_nostalgic", "preset_tag_inspired", "preset_tag_growing", 
            "preset_tag_reflecting", "preset_tag_daily"
        ]
        
        # 存储预设标签按钮的引用
        self.preset_tag_buttons = []

        # 预设标签
        self.preset_tags = [
            "开心", "难过", "兴奋", "沮丧", "平静", "生气", 
            "焦虑", "感激", "满足", "无聊", "感动", "期待",
            "思考", "怀旧", "激励", "成长", "反思", "日常"
        ]

        # 创建菜单栏
        self.create_menu()
        
        # 用于存储列表项索引和文件路径的映射
        self.listbox_file_paths = {}
        
        # 创建UI元素
        self.create_widgets()

    def create_menu(self):
        # 创建菜单栏
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # 创建文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.get_text("menu_file"), menu=file_menu)
        file_menu.add_command(label=self.get_text("menu_file_new"), command=self.new_diary)
        file_menu.add_command(label=self.get_text("menu_file_open"), command=self.open_diary)
        file_menu.add_command(label=self.get_text("menu_file_save"), command=self.save_diary)
        file_menu.add_command(label=self.get_text("menu_file_save_as"), command=self.save_diary_as)
        file_menu.add_separator()
        file_menu.add_command(label=self.get_text("menu_file_exit"), command=self.quit_app)
        
        # 创建查看菜单
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.get_text("menu_view"), menu=view_menu)
        view_menu.add_command(label=self.get_text("menu_view_changelog"), command=self.view_changelog)
        view_menu.add_command(label=self.get_text("menu_view_refresh"), command=self.refresh_diary_list)
        
        # 创建设置菜单 - 包含语言选项
        settings_menu = tk.Menu(menubar, tearoff=0)
        language_menu = tk.Menu(settings_menu, tearoff=0)
        language_menu.add_command(label=self.get_text("menu_language_zh_cn"), command=lambda: self.change_language("zh_cn"))
        language_menu.add_command(label=self.get_text("menu_language_zh_tw"), command=lambda: self.change_language("zh_tw"))
        language_menu.add_command(label=self.get_text("menu_language_en"), command=lambda: self.change_language("en"))
        settings_menu.add_cascade(label=self.get_text("menu_settings_language"), menu=language_menu)
        menubar.add_cascade(label=self.get_text("menu_settings"), menu=settings_menu)
        
        # 创建帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.get_text("menu_help"), menu=help_menu)
        help_menu.add_command(label=self.get_text("menu_help_about"), command=self.show_about)
        
    def get_text(self, key):
        """获取当前语言下的文本资源"""
        return self.language_resources.get(self.current_language, {}).get(key, key)
        
    def change_language(self, language_code):
        """更改应用程序的语言"""
        if language_code in self.language_resources:
            self.current_language = language_code
            self.root.title(self.get_text("app_title"))
            
            # 更新UI文本
            self.update_ui_text()
            logger.info(f"语言已更改为: {language_code}")
            
    def update_ui_text(self):
        """更新UI界面上的所有文本元素"""
        # 更新左侧日记列表标签
        for widget in self.left_frame.winfo_children():
            if isinstance(widget, ttk.Label):
                widget.config(text=self.get_text("label_diary_list"))
                break
        
        # 更新标题标签
        for widget in self.title_frame.winfo_children():
            if isinstance(widget, ttk.Label):
                widget.config(text=self.get_text("label_title"))
                break
        
        # 更新标签输入区域
        for widget in self.tag_frame.winfo_children():
            if isinstance(widget, ttk.Label):
                widget.config(text=self.get_text("label_tags"))
            elif isinstance(widget, ttk.Button) and widget in self.tag_frame.winfo_children():
                widget.config(text=self.get_text("button_add_tag"))
        
        # 更新预设标签框架标题
        if hasattr(self, 'preset_tags_frame'):
            self.preset_tags_frame.config(text=self.get_text("label_preset_tags"))
        
        # 更新预设标签按钮
        if hasattr(self, 'preset_tag_buttons') and len(self.preset_tag_buttons) > 0:
            for i, button in enumerate(self.preset_tag_buttons):
                if i < len(self.preset_tag_ids):
                    button.config(text=self.get_text(self.preset_tag_ids[i]))
        
        # 更新内容标签
        for widget in self.content_frame.winfo_children():
            if isinstance(widget, ttk.Label):
                widget.config(text=self.get_text("label_content"))
                break
        
        # 更新按钮区域
        for widget in self.button_frame.winfo_children():
            if isinstance(widget, ttk.Button):
                text = widget.cget("text")
                if "目录" in text or "dir" in text.lower():
                    widget.config(text=self.get_text("button_choose_dir"))
                elif "保存" in text or "save" in text.lower():
                    widget.config(text=self.get_text("button_save_diary"))
        
        # 更新状态栏
        if self.current_file_path:
            file_name = os.path.basename(self.current_file_path)
            self.status_var.set(self.get_text("status_current_file").format(self.current_save_dir, file_name))
        else:
            self.status_var.set(self.get_text("status_current_dir").format(self.current_save_dir))
        
        # 重新创建菜单，因为菜单不能直接更新
        self.create_menu()
        
    def create_widgets(self):
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 创建左右分栏布局
        self.left_frame = ttk.Frame(main_frame, width=200)
        self.left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        self.right_frame = ttk.Frame(main_frame)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # 左侧日记列表
        ttk.Label(self.left_frame, text=self.get_text("label_diary_list")).pack(anchor=tk.W, pady=(0, 5))
        self.diary_listbox = tk.Listbox(self.left_frame)
        self.diary_listbox.pack(fill=tk.BOTH, expand=True)
        self.diary_listbox.bind('<<ListboxSelect>>', self.on_diary_select)
        
        # 右侧内容编辑区
        # 标题输入区域
        self.title_frame = ttk.Frame(self.right_frame)
        self.title_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(self.title_frame, text=self.get_text("label_title")).pack(side=tk.LEFT, padx=(0, 5))
        self.title_entry = ttk.Entry(self.title_frame)
        self.title_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # 标签输入区域
        self.tag_frame = ttk.Frame(main_frame)
        self.tag_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(self.tag_frame, text=self.get_text("label_tags")).pack(side=tk.LEFT, padx=(0, 5))
        self.tag_entry = ttk.Entry(self.tag_frame, width=30)
        ttk.Button(self.tag_frame, text=self.get_text("button_add_tag"), command=self.add_tag).pack(side=tk.LEFT, padx=(5, 10))
        self.tags_listbox = tk.Listbox(self.tag_frame, width=30, height=1)
        self.tags_listbox.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # 预设标签区域
        self.preset_tags_frame = ttk.LabelFrame(main_frame, text=self.get_text("label_preset_tags"))
        self.preset_tags_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 创建预设标签按钮网格
        self.create_preset_tags_buttons(self.preset_tags_frame)

        # 内容输入区域
        self.content_frame = ttk.Frame(main_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        ttk.Label(self.content_frame, text=self.get_text("label_content")).pack(anchor=tk.W)
        self.content_text = scrolledtext.ScrolledText(self.content_frame, wrap=tk.WORD)
        self.content_text.pack(fill=tk.BOTH, expand=True)

        # 按钮区域
        self.button_frame = ttk.Frame(self.right_frame)
        self.button_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Button(self.button_frame, text=self.get_text("button_choose_dir"), command=self.choose_save_dir).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(self.button_frame, text=self.get_text("button_save_diary"), command=self.save_diary).pack(side=tk.LEFT)

        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set(self.get_text("status_current_dir").format(self.current_save_dir))
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # 初始化标签列表
        self.tags = []
        
    def add_tag(self):
        """添加用户自定义标签，支持逗号分隔的多个标签"""
        tags_input = self.tag_entry.get().strip()
        if not tags_input:
            return
        
        # 支持逗号分隔的多个标签
        new_tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]
        added_count = 0
        
        for tag in new_tags:
            if tag and tag not in self.tags:
                self.tags.append(tag)
                added_count += 1
                logger.info(f"添加标签: {tag}")
        
        if added_count > 0:
            self.update_tags_listbox()
            self.tag_entry.delete(0, tk.END)
            
            # 如果添加了多个标签，显示提示
            if added_count > 1:
                messagebox.showinfo(self.get_text("msgbox_success"), 
                                   f"已添加 {added_count} 个新标签" if self.current_language.startswith("zh") else 
                                   f"Added {added_count} new tags")
    
    def create_preset_tags_buttons(self, parent_frame):
        """创建预设标签按钮网格"""
        # 创建一个框架来放置按钮网格
        buttons_frame = ttk.Frame(parent_frame)
        buttons_frame.pack(fill=tk.X, expand=True, padx=5, pady=5)
        
        # 清空之前的按钮列表
        self.preset_tag_buttons = []
        
        # 设置网格布局参数
        cols = 6  # 每行显示的按钮数量
        row, col = 0, 0
        
        # 创建预设标签按钮
        for i, tag_id in enumerate(self.preset_tag_ids):
            # 获取当前语言下的标签文本
            tag_text = self.get_text(tag_id)
            
            # 创建按钮
            button = ttk.Button(buttons_frame, text=tag_text, 
                               command=lambda t=tag_text: self.add_preset_tag(t))
            button.grid(row=row, column=col, padx=5, pady=5, sticky="ew")
            
            # 保存按钮引用
            self.preset_tag_buttons.append(button)
            
            # 更新网格位置
            col += 1
            if col >= cols:
                col = 0
                row += 1
        
        # 配置列权重，使按钮均匀分布
        for i in range(cols):
            buttons_frame.grid_columnconfigure(i, weight=1)
    
    def add_preset_tag(self, tag):
        """添加预设标签到当前日记"""
        if tag not in self.tags:
            self.tags.append(tag)
            self.update_tags_listbox()
            logger.info(f"添加预设标签: {tag}")

    def update_tags_listbox(self):
        """更新标签列表显示"""
        self.tags_listbox.delete(0, tk.END)
        if self.tags:
            self.tags_listbox.insert(tk.END, ", ".join(self.tags))
            # 添加右键菜单支持删除标签
            self.tags_listbox.bind("<Button-3>", self.show_tag_context_menu)
        else:
            self.tags_listbox.unbind("<Button-3>")
            
    def show_tag_context_menu(self, event):
        """显示标签的右键菜单"""
        # 创建右键菜单
        context_menu = tk.Menu(self.root, tearoff=0)
        
        # 添加删除单个标签的选项
        if self.tags:
            for tag in self.tags:
                # 创建闭包来捕获当前标签
                def make_delete_command(tag_to_delete):
                    return lambda: self.delete_single_tag(tag_to_delete)
                
                context_menu.add_command(label=f"删除标签: {tag}", command=make_delete_command(tag))
            
            context_menu.add_separator()
            
        # 添加清空所有标签的选项
        context_menu.add_command(label="清空所有标签", command=self.clear_all_tags)
        
        # 显示菜单
        try:
            context_menu.post(event.x_root, event.y_root)
        finally:
            # 确保菜单在点击后被销毁
            context_menu.grab_release()
            
    def delete_single_tag(self, tag):
        """删除单个标签"""
        if tag in self.tags:
            self.tags.remove(tag)
            self.update_tags_listbox()
            logger.info(f"删除标签: {tag}")
            
    def clear_all_tags(self):
        """清空所有已添加的标签"""
        self.tags = []
        self.update_tags_listbox()
        logger.info("已清空所有标签")

    def choose_save_dir(self):
        new_dir = filedialog.askdirectory(title="选择保存目录", initialdir=self.current_save_dir)
        if new_dir:
            self.current_save_dir = new_dir
            self.diary_manager = DiaryManager(storage_dir=new_dir)
            self.status_var.set(f"当前保存目录: {self.current_save_dir}")
            logger.info(f"保存目录已更改为: {self.current_save_dir}")

    def save_diary(self):
        title = self.title_entry.get().strip()
        content = self.content_text.get(1.0, tk.END).strip()

        if not title or not content:
            messagebox.showerror("错误", "标题和内容不能为空!")
            return

        # 创建日记条目
        # 如果是编辑已有日记，保留原ID和日期
        if hasattr(self, 'current_entry_id') and self.current_entry_id:
            entry = DiaryEntry(
                title=title, 
                content=content, 
                date=getattr(self, 'current_entry_date', datetime.datetime.now()), 
                tags=self.tags,
                id=self.current_entry_id
            )
        else:
            entry = DiaryEntry(title=title, content=content, date=datetime.datetime.now(), tags=self.tags)

        # 保存日记
        try:
            # 如果有当前文件路径，就覆盖保存
            if self.current_file_path:
                # 从文件路径中提取ID
                file_name = os.path.basename(self.current_file_path)
                entry_id = file_name.split('.')[0]
                entry.id = entry_id
                file_path = self.diary_manager.save_entry(entry)
            else:
                file_path = self.diary_manager.save_entry(entry)
                self.current_file_path = file_path
                
            # 更新状态和列表
            self.status_var.set(f"当前保存目录: {self.current_save_dir} | 当前文件: {os.path.basename(file_path)}")
            self.refresh_diary_list()
            
            logger.info(f"日记保存成功: {file_path}")
        except Exception as e:
            messagebox.showerror("保存失败", f"保存日记时出错: {str(e)}")
            logger.error(f"日记保存失败: {str(e)}", exc_info=True)
    
    def save_diary_as(self):
        """保存为新文件"""
        title = self.title_entry.get().strip()
        content = self.content_text.get(1.0, tk.END).strip()

        if not title or not content:
            messagebox.showerror(self.get_text("msgbox_error"), self.get_text("msgbox_title_content_empty"))
            return

        # 让用户选择保存位置和文件名
        file_path = filedialog.asksaveasfilename(
            defaultextension=".drj",
            filetypes=[("日记文件", "*.drj"), ("所有文件", "*.*")],
            initialdir=self.current_save_dir,
            initialfile=title[:20]  # 使用标题前20个字符作为初始文件名
        )

        if file_path:
            # 创建日记条目
            entry = DiaryEntry(
                title=title, 
                content=content, 
                date=datetime.datetime.now(), 
                tags=self.tags
            )

            # 从文件路径中提取目录和文件名
            save_dir = os.path.dirname(file_path)
            file_name = os.path.basename(file_path)
            entry_id = file_name.split('.')[0]
            entry.id = entry_id

            try:
                # 临时修改存储目录进行保存
                original_dir = self.diary_manager.storage_dir
                self.diary_manager.storage_dir = save_dir
                self.diary_manager.save_entry(entry)
                self.diary_manager.storage_dir = original_dir  # 恢复原始目录
                
                # 更新当前文件路径和状态
                self.current_file_path = file_path
                self.status_var.set(f"当前保存目录: {self.current_save_dir} | 当前文件: {file_name}")
                
                messagebox.showinfo("成功", f"日记已保存至:\n{file_path}")
                logger.info(f"日记另存为成功: {file_path}")
                
                # 更新日记列表
                self.refresh_diary_list()
            except Exception as e:
                messagebox.showerror(self.get_text("msgbox_error"), f"保存日记时出错: {str(e)}")
                logger.error(f"日记另存为失败: {str(e)}", exc_info=True)    
    
    def open_diary(self):
        """打开已有日记文件"""
        file_path = filedialog.askopenfilename(
            filetypes=[("日记文件", "*.drj"), ("所有文件", "*.*")],
            initialdir=self.current_save_dir
        )

        if file_path:
            try:
                # 加载日记条目
                entry = self.diary_manager.load_entry(file_path)
                if entry:
                    # 显示日记内容
                    self.clear_inputs()
                    self.title_entry.insert(0, entry.title)
                    self.content_text.insert(tk.END, entry.content)
                    self.tags = entry.tags.copy()
                    self.update_tags_listbox()
                    
                    # 保存当前打开的文件信息
                    self.current_file_path = file_path
                    self.current_entry_id = entry.id
                    self.current_entry_date = entry.date
                    
                    # 更新状态栏
                    file_name = os.path.basename(file_path)
                    self.status_var.set(self.get_text("status_current_file").format(self.current_save_dir, file_name))
                    
                    logger.info(f"打开日记成功: {file_path}")
            except Exception as e:
                messagebox.showerror(self.get_text("msgbox_error"), f"打开日记时出错: {str(e)}")
                logger.error(f"打开日记失败: {str(e)}", exc_info=True)    
    
    def new_diary(self):
        """创建新日记"""
        # 询问是否保存当前内容
        if self.title_entry.get().strip() or self.content_text.get(1.0, tk.END).strip():
            response = messagebox.askyesnocancel(self.get_text("msgbox_save"), self.get_text("msgbox_save_current"))
            if response is None:  # 取消
                return
            if response:  # 保存
                self.save_diary()
                
        # 清空输入区域
        self.clear_inputs()
        self.current_file_path = None
        self.current_entry_id = None
        self.current_entry_date = None
        self.status_var.set(self.get_text("status_current_dir").format(self.current_save_dir))
        logger.info("创建新日记")
        
    def quit_app(self):
        """退出应用程序"""
        # 询问是否保存当前内容
        if self.title_entry.get().strip() or self.content_text.get(1.0, tk.END).strip():
            response = messagebox.askyesnocancel(self.get_text("msgbox_save"), self.get_text("msgbox_save_current"))
            if response is None:  # 取消
                return
            if response:  # 保存
                self.save_diary()
                
        self.root.quit()
        logger.info("应用程序退出")
        
    def refresh_diary_list(self):
        """刷新日记列表"""
        self.diary_listbox.delete(0, tk.END)
        self.listbox_file_paths = {}  # 清空文件路径映射
        try:
            # 获取当前目录下的所有.drj文件
            files = [f for f in os.listdir(self.current_save_dir) if f.endswith('.drj')]
            
            # 按修改时间排序
            files.sort(key=lambda f: os.path.getmtime(os.path.join(self.current_save_dir, f)), reverse=True)
            
            # 将文件添加到列表
            for file in files:
                # 加载文件内容获取标题
                entry = self.diary_manager.load_entry(os.path.join(self.current_save_dir, file))
                if entry:
                    # 显示标题和日期
                    display_text = f"[{entry.date.strftime('%Y-%m-%d')}] {entry.title}"
                    index = self.diary_listbox.size()
                    self.diary_listbox.insert(tk.END, display_text)
                    # 使用字典存储索引和文件路径的映射
                    self.listbox_file_paths[index] = os.path.join(self.current_save_dir, file)
            
            logger.info(f"刷新日记列表，共加载 {len(files)} 个日记文件")
        except Exception as e:
            logger.error(f"刷新日记列表失败: {str(e)}", exc_info=True)
    
    def on_diary_select(self, event):
        """当用户在日记列表中选择一项时的处理函数"""
        selection = self.diary_listbox.curselection()
        if selection:
            index = selection[0]
            # 获取文件路径
            file_path = self.listbox_file_paths.get(index)
            if file_path:
                try:
                    # 加载日记条目
                    entry = self.diary_manager.load_entry(file_path)
                    if entry:
                        # 找到了匹配的文件，打开它
                        self.current_file_path = file_path
                        self.current_entry_id = entry.id
                        self.current_entry_date = entry.date
                        
                        # 显示日记内容
                        self.clear_inputs()
                        self.title_entry.insert(0, entry.title)
                        self.content_text.insert(tk.END, entry.content)
                        self.tags = entry.tags.copy()
                        self.update_tags_listbox()
                        
                        # 更新状态栏
                        file_name = os.path.basename(file_path)
                        self.status_var.set(f"当前保存目录: {self.current_save_dir} | 当前文件: {file_name}")
                        
                        logger.info(f"选择日记: {file_name}")
                except Exception as e:
                    logger.error(f"选择日记失败: {str(e)}", exc_info=True)
    
    def show_about(self):
        """显示关于对话框"""
        about_window = tk.Toplevel(self.root)
        about_window.title(self.get_text("about_title"))
        about_window.geometry("400x300")
        about_window.resizable(False, False)
        
        ttk.Label(about_window, text=self.get_text("app_title"), font=("SimHei", 16)).pack(pady=10)
        ttk.Label(about_window, text=self.get_text("about_version").format("4.0.0")).pack(pady=5)
        ttk.Label(about_window, text=self.get_text("about_features"), wraplength=350).pack(pady=5)
        ttk.Label(about_window, text=self.get_text("about_custom_tags"), wraplength=350).pack(pady=5)
        ttk.Label(about_window, text=self.get_text("about_file_format"), wraplength=350).pack(pady=5)
        ttk.Label(about_window, text=self.get_text("about_copyright"), wraplength=350).pack(pady=20)
        
        ttk.Button(about_window, text=self.get_text("about_ok"), command=about_window.destroy).pack(pady=10)

    def clear_inputs(self):
        self.title_entry.delete(0, tk.END)
        self.content_text.delete(1.0, tk.END)
        self.tag_entry.delete(0, tk.END)
        self.tags = []
        self.update_tags_listbox()

    def view_changelog(self):
        try:
            with open("CHANGELOG.md", "r", encoding="utf-8") as f:
                changelog_lines = f.readlines()

            changelog_window = tk.Toplevel(self.root)
            changelog_window.title(self.get_text("changelog_title"))
            changelog_window.geometry("600x400")

            # 创建文本组件
            text_widget = scrolledtext.ScrolledText(changelog_window, wrap=tk.WORD, state=tk.DISABLED)
            text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # 配置不同级别的标题样式
            text_widget.tag_configure("h1", font=('SimHei', 16, 'bold'))
            text_widget.tag_configure("h2", font=('SimHei', 14, 'bold'))
            text_widget.tag_configure("h3", font=('SimHei', 12, 'bold'))
            text_widget.tag_configure("list", lmargin1=20, lmargin2=20)
            text_widget.tag_configure("paragraph", lmargin1=10, lmargin2=10)
            
            # 启用文本编辑
            text_widget.config(state=tk.NORMAL)
            
            # 处理每一行文本
            for line in changelog_lines:
                line = line.rstrip('\n')
                
                # 处理标题
                if line.startswith('###'):
                    # 三级标题
                    content = line.lstrip('###').strip()
                    text_widget.insert(tk.END, content + '\n', "h3")
                elif line.startswith('##'):
                    # 二级标题
                    content = line.lstrip('##').strip()
                    text_widget.insert(tk.END, content + '\n\n', "h2")
                elif line.startswith('#'):
                    # 一级标题
                    content = line.lstrip('#').strip()
                    text_widget.insert(tk.END, content + '\n\n', "h1")
                # 处理列表项
                elif line.startswith('- '):
                    content = '• ' + line.lstrip('- ').strip()
                    text_widget.insert(tk.END, content + '\n', "list")
                # 处理空行
                elif not line.strip():
                    text_widget.insert(tk.END, '\n')
                # 处理普通段落
                else:
                    text_widget.insert(tk.END, line + '\n', "paragraph")
            
            # 禁用文本编辑
            text_widget.config(state=tk.DISABLED)
            
            # 滚动到顶部
            text_widget.see("1.0")
            
        except FileNotFoundError:
            messagebox.showinfo(self.get_text("changelog_not_found"), self.get_text("changelog_not_found_msg"))
            logger.warning("用户尝试查看更新日志，但文件不存在")

if __name__ == "__main__":
    root = tk.Tk()
    app = DiaryApp(root)
    root.mainloop()