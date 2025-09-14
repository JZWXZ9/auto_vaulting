from typing import Callable
import pyautogui
import time
from config import Config

config = Config()

def send_command(command: str, time_1: float = 0.0, time_2: float = 2.0) -> None:
    pyautogui.press("t")
    time.sleep(time_1)
    pyautogui.write(command)
    pyautogui.press('enter')  # 按回车发送指令
    time.sleep(time_2)


def listen_to_chat(func: Callable[[str, int, str], bool]) -> Callable:
    def wrapper(file_path: str, i: int, state: str, command: str, time_1: float = 0.0, time_2: float = 2.0) -> None:
        while True:
            send_command(command=command, time_1=time_1, time_2=time_2)
            if func(file_path, i, state):
                break
            time.sleep(10)
            if state == "left":
                send_command(f'/player {config.name_with_prefix+str(i)} use')

    return wrapper


@listen_to_chat
def execute_spawn_or_kill_command(file_path: str, i: int, state: str) -> bool:
    with (open(file_path, "r") as file):
        message = file.readlines()[-50:]
        result = False
        for word in message:
            if f"{config.name_with_prefix+str(i)} " + state + " the game" in word.lower() or f"player {config.name_with_prefix+str(i)} is already logged on" in word.lower():
                result = True
        return result


def execute_command(target_epoch: int, start: int, ) -> bool:
    for epoch in range(target_epoch):
        for i in range(1,config.MAXNUMBER + 1):
            if epoch == 0 and i < start:
                pass
            else:
                execute_spawn_or_kill_command(file_path = config.file_path, i = i, state = "joined",
                                              command = f'/player {config.name+str(i)} spawn at{config.position}facing{config.facing}in minecraft:overworld in survival',
                                              time_2 = config.changed_time_2)
                send_command(f'/player {config.name_with_prefix+str(i)} use')
                execute_spawn_or_kill_command(file_path = config.file_path, i = i, state = "left",
                                              command = f'/player {config.name_with_prefix+str(i)} kill',
                                              time_2 = config.changed_time_1)
                print(f"executed : epoch {epoch}, count:{i}")
    return True