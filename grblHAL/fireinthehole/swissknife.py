import argparse, serial, sys, time

def wait_for_ok(ser, cmd):
    for _ in range(0, 10):
        time.sleep(.1)
        res = ser.readline()
        print(res.decode('ascii'))
        if b'ok' in res:
            return
    sys.exit(f"No reply to {cmd}")

def send(ser, cmd):
    ser.write(cmd.encode('ascii'))
    wait_for_ok(ser, cmd)
    
def read_key():
    import termios
    import tty

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        return sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

def fire(ser):
    print('FIRE!')
    while True:
        time.sleep(.1)
        ser.write(b'\n')
        res = ser.readline()
        if b'ok' in res:
            break
        #print(res)
    print('Got reply')
    time.sleep(.1)
    send(ser, "G1F1\n")
    send(ser, "M3S200\n")
    #send(ser, "G4P1\n")
    time.sleep(.1)
    send(ser, "M5S0\n")
    print('\nDone')

def goto_x(ser, x):
    print(f"Go to X {x}")
    while True:
        time.sleep(.1)
        ser.write(b'\n')
        res = ser.readline()
        if b'ok' in res:
            break
    time.sleep(.1)
    send(ser, f"G0X{x}\n")
    print('\nDone')

def goto_y(ser, y):
    print(f"Go to Y {y}")
    while True:
        time.sleep(.1)
        ser.write(b'\n')
        res = ser.readline()
        if b'ok' in res:
            break
    time.sleep(.1)
    send(ser, f"G0Y-{y}\n")
    print('\nDone')

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Fire the laser')
    parser.add_argument('port',
                        help="USB serial port")

    args = parser.parse_args()
    ser = serial.Serial(args.port, 115200, timeout=1)
    try:
        while True:
            print("\n[f] Fire")
            print("[a] Y = 0")
            print("[b] Y = 200")
            print("[c] Y = 400")
            print("[d] Y = 600")
            print("[0] X = 0")
            print("[1] X = 400")
            print("[2] X = 800")
            print("[3] X = 1200")
            print("[q] Quit")
            print("> ", end="", flush=True)
            choice = read_key().lower()
            print(choice)
            if choice == "f":
                fire(ser)
            elif choice in ("0", "1", "2", "3"):
                x = (ord(choice) - ord("0")) * 400
                goto_x(ser, x)
            elif choice in ("a", "b", "c", "d"):
                y = (ord(choice) - ord("a")) * 200
                goto_y(ser, y)
            elif choice == "q":
                break
            else:
                print("Unknown option")
    finally:
        ser.close()
