import winreg as reg
import ctypes
import sys

def is_admin():
    """检查是否拥有管理员权限"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def remove_context_menu_for_extension(extension):
    """为指定的文件扩展名删除右键菜单"""
    # 注册表路径
    parent_key_path = rf"SystemFileAssociations\.{extension}\shell\ConvertToWebP"
    command_key_path = rf"{parent_key_path}\command"

    try:
        # 注册表删除必须从底层向上删（先删子键，再删父键）
        
        # 1. 删除 command 子键
        try:
            reg.DeleteKey(reg.HKEY_CLASSES_ROOT, command_key_path)
            print(f"已删除 {extension.upper()} 的命令子键...")
        except FileNotFoundError:
            print(f"未找到 {extension.upper()} 的命令子键，可能已被删除。")

        # 2. 删除 ConvertToWebP 主键
        try:
            reg.DeleteKey(reg.HKEY_CLASSES_ROOT, parent_key_path)
            print(f"已删除 {extension.upper()} 的主菜单键...")
        except FileNotFoundError:
            print(f"未找到 {extension.upper()} 的右键菜单项。")
            
        return True

    except PermissionError:
        print(f"错误：权限不足！请以管理员身份运行此脚本。")
        return False
    except Exception as e:
        print(f"卸载 {extension.upper()} 过程中发生错误：{e}")
        return False

def remove_context_menu():
    """删除所有支持的图片格式的右键菜单"""
    # 支持的图片格式
    supported_formats = ['png', 'jpg', 'jpeg']
    
    print("开始卸载右键菜单...")
    print("-" * 30)
    
    success_count = 0
    for ext in supported_formats:
        if remove_context_menu_for_extension(ext):
            success_count += 1
    
    print("-" * 30)
    if success_count == len(supported_formats):
        print(f"成功！'转为 WebP' 右键菜单已从所有支持的格式中移除。")
    else:
        print(f"部分格式卸载完成，共 {success_count}/{len(supported_formats)} 个格式处理成功。")

if __name__ == "__main__":
    if is_admin():
        remove_context_menu()
    else:
        print("正在尝试以管理员权限重新启动...")
        # 自动尝试提权运行
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, __file__, None, 1)