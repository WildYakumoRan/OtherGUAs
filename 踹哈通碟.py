# 截止到3.7有效，需要python和pynput包，后台持续运行，按下EXP退出，取消后需要重新运行程序
import time
from pynput import keyboard, mouse

kb = keyboard.Controller()
ms = mouse.Controller()

A = 'a'  # 向左走
W = 'w'  # 向前走
F = 'f'   # 肘击
EXP = 'x'   # 表情（我为了释放恩情取把x和b轮盘交换了）
STIM = 'v'   # 扎针
SWITCH = 'y'    # 用于在两种通牒模式中进行切换的按键
LAUNCH = 't'    # 在这里写你绑定的发射按键
MODE = 0    # 默认模式为肘击通牒
NAME = {0: "肘击通牒", 1: "安静通牒", 2: "夺命连环踢", 3: "12无限弹"}
TAB = keyboard.Key.tab    # 地图
ALT = keyboard.Key.alt    # 飞扑
LEFT = mouse.Button.left    # 射击
RIGHT = mouse.Button.right    # 瞄准
SPRINT = keyboard.Key.shift    # 冲刺


# 肘击最后通牒(锁定60帧)，建议视角尽可能拉高，否则会爆发四散，使用场景：霸王虫破甲
def sequence_MAN(*args):
    kb.press(F)
    kb.press(A)
    time.sleep(0.110)  # 应该是帧数的函数，但是不好确定
    kb.press(ALT)
    ms.press(RIGHT)
    ms.press(LEFT)
    time.sleep(0.100)
    # 松开按键
    kb.release(A)
    kb.release(F)
    ms.release(RIGHT)
    kb.release(ALT)
    ms.release(LEFT)


# 安静通牒，先选中信号:安静表情，然后向后走动视角面向瞄准方向时长按使用(理论上点按就可以但是我不知道是怎么回事必须长按才能释放)，导致副作用是后摇难以控制
def sequence_DONK(*args):
    kb.press(EXP)
    time.sleep(0.080)    # 使用表情，表情结束y
    kb.release(EXP)
    ms.press(LEFT)
    time.sleep(0.020)    # 等待20ms前进取消后摇
    kb.press(W)
    time.sleep(0.020)
    # 松开按键
    ms.release(LEFT)
    kb.release(W)


# 夺命连环踢：选择踢击表情，点按
def sequence_KICK(*args):
    kb.press(EXP)
    time.sleep(0.02)
    kb.press(SPRINT)
    kb.press('S')
    time.sleep(0.02)
    kb.release(EXP)
    kb.release(SPRINT)
    kb.release('S')


# 12无限装弹
def sequence_12(*args):
    pass


SEQUENCE = {0: sequence_MAN}

def on_press(key):
    global MODE
    try:
        # print(f"当前模式为{NAME[MODE % 3]}")
        # 检查是否为退出键（Esc）
        if key == keyboard.Key.esc:
            print("按下 Esc，程序退出。")
            return False  # 停止监听
        # 检查是否为 T 键
        if hasattr(key, 'char') and key.char is not None:
            # print(f"键盘按下: {key.char}")
            if key.char.lower() == SWITCH:
                MODE += 1
                print(f"切换模式至{NAME[MODE % len(NAME.keys())]}")
            if key.char.lower() == LAUNCH:
                print(f"发动{NAME[MODE % len(NAME.keys())]}，吓哭了")
                SEQUENCE[MODE % len(NAME.keys())]()

    except Exception as e:
        print(f"错误: {e}")


print("按下 T 键执行 sequence，按下 Esc 键退出程序...")
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
