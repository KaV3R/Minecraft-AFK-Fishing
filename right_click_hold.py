import ctypes
import time

VK_F6 = 0x75
MOUSEEVENTF_RIGHTDOWN = 0x0008
MOUSEEVENTF_RIGHTUP = 0x0010

user32 = ctypes.windll.user32


def right_down():
    user32.mouse_event(MOUSEEVENTF_RIGHTDOWN, 0, 0, 0, 0)


def right_up():
    user32.mouse_event(MOUSEEVENTF_RIGHTUP, 0, 0, 0, 0)


def is_key_pressed(vk):
    return user32.GetAsyncKeyState(vk) & 0x8000 != 0


def main():
    holding = False
    f6_was_down = False
    print("F6: jobb klikk tartas be/kikapcsolasa. Kilepes: Ctrl+C")
    try:
        while True:
            f6_down = is_key_pressed(VK_F6)
            if f6_down and not f6_was_down:
                holding = not holding
                if holding:
                    right_down()
                    print("Jobb klikk: BEKAPCSOLVA (tartva)")
                else:
                    right_up()
                    print("Jobb klikk: KIKAPCSOLVA")
            f6_was_down = f6_down
            time.sleep(0.02)
    except KeyboardInterrupt:
        pass
    finally:
        if holding:
            right_up()
        print("Kilepes.")


if __name__ == "__main__":
    main()
