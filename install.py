# install.py
import os
import sys
import winreg as reg

def add_context_menu_for_extension(extension, icon_path=None):
    """为指定的文件扩展名添加右键菜单"""
    # 1. 获取转换脚本的绝对路径
    script_path = os.path.abspath("convert.py")
    # 2. 获取 Python 解释器的路径 (使用 pythonw.exe 运行不会弹出黑框)
    #python_exe = sys.executable.replace("python.exe", "pythonw.exe")
    python_exe = sys.executable
    
    # 3. 注册表路径: 针对指定的扩展名
    key_path = rf"SystemFileAssociations\.{extension}\shell\ConvertToWebP"
    
    try:
        # 创建主键
        with reg.CreateKey(reg.HKEY_CLASSES_ROOT, key_path) as key:
            reg.SetValue(key, "", reg.REG_SZ, "转为 WebP")
            # 设置图标：优先使用自定义图标，否则使用默认图标
            if icon_path and os.path.exists(icon_path):
                icon_value = f'"{icon_path}"'
                reg.SetValueEx(key, "Icon", 0, reg.REG_SZ, icon_value)
                print(f"  使用自定义图标: {icon_path}")
            else:
                reg.SetValueEx(key, "Icon", 0, reg.REG_SZ, "imageres.dll,71") # 默认图标

        # 创建命令键
        command_path = rf"{key_path}\command"
        with reg.CreateKey(reg.HKEY_CLASSES_ROOT, command_path) as key:
            # 命令格式: "pythonw.exe" "脚本路径" "%1"
            cmd = f'"{python_exe}" "{script_path}" "%1"'
            reg.SetValue(key, "", reg.REG_SZ, cmd)
            
        print(f"成功添加 {extension.upper()} 文件的右键菜单！")
        return True
    except PermissionError:
        print("错误：请以管理员身份运行此脚本！")
        return False
    except Exception as e:
        print(f"发生错误：{e}")
        return False

def add_context_menu():
    """为所有支持的图片格式添加右键菜单"""
    # 支持的图片格式
    supported_formats = ['png', 'jpg', 'jpeg']
    
    # 查找自定义图标文件
    # 支持的图标文件格式：.ico, .png, .jpg, .jpeg
    icon_files = ['icon.ico', 'icon.png', 'icon.jpg', 'icon.jpeg']
    custom_icon = None
    
    for icon_file in icon_files:
        icon_path = os.path.abspath(icon_file)
        if os.path.exists(icon_path):
            custom_icon = icon_path
            print(f"找到自定义图标文件: {icon_file}")
            break
    
    if not custom_icon:
        print("未找到自定义图标文件（icon.ico/icon.png/icon.jpg/icon.jpeg），将使用默认图标")
        print("提示：将图标文件放在脚本同目录下并命名为 icon.ico 即可使用自定义图标")
    
    print("-" * 50)
    
    success_count = 0
    for ext in supported_formats:
        if add_context_menu_for_extension(ext, custom_icon):
            success_count += 1
    
    if success_count == len(supported_formats):
        print(f"\n成功！现在右键点击 {', '.join([ext.upper() for ext in supported_formats])} 图片即可看到'转为 WebP'。")
    else:
        print(f"\n部分格式注册失败，请以管理员身份运行此脚本！")

if __name__ == "__main__":
    add_context_menu()