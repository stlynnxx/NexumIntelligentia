import sys, termios, tty
class Encoder:
    def __init__(self):

        self.encode()
    def read_key(self):
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
            return ch
    def encode(self):
        while True:

            # self.read_key()

            key = self.read_key()

            string_binary = ""
            user_input = input("Enter Something: ")
            if key == "\x1b":
                break
            # self.read_key()
            # if user_input == "\x1b":
                # break
            input_type = type(user_input)
            input_size = sys.getsizeof(user_input)
            input_dividend = input_size / 512
            # Here we will need to either convert the string as a whole to ascii values, or do it letter by letter.
            # From there we can translate the ascii decimals into binary.
            string_ascii_list = [ord(char) for char in user_input]
            print(string_ascii_list)
            for num in string_ascii_list:
                string_binary += format(num, '08b') + " "
            print(input_type)
            print("Input Size: ", input_size, "bytes")
            print("Input Dividend: ", input_dividend)
            print("Input Dividend: ", input_dividend)
            print("Binary  Conversion: ", string_binary)

            print("Press ESC to exit, enter to proceed.")




                # break
if __name__ == "__main__":
    Encoder()







