from commands import execute_command
from config import Config
import time

def main():
    # 设置延迟，确保有足够的时间切换到 Minecraft 窗口
    config = Config()
    config.init_config()
    print("脚本将在 5 秒后开始，请切换到 Minecraft 窗口...")
    time.sleep(5)
    try:
        execute_command(config.target_epoch, config.start)
        print(f"Successfully executed {config.target_epoch} epoch")

    except KeyboardInterrupt:
        print("Keyboard interrupt")

if __name__ == "__main__":
    main()