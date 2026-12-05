import collections


def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']


def press_button(buttons: dict, cur_buffer: str, button: str) -> str:
    if button == 'oct':
        # transform octal
        return str(oct(int(cur_buffer))[2:])
    elif button == 'bksp':
        if len(cur_buffer) == 1:
            return '0'
        else:
            return cur_buffer[:-1]
    elif button.startswith('*'):
        return str(int(cur_buffer) * int(button[1:]))
    elif button.startswith('/'):
        return str(int(cur_buffer) // int(button[1:]))
    elif '->' in button:
        transforms = button.split('->')
        a = transforms[0]
        b = transforms[1]
        return cur_buffer.replace(a,b)
    else:
        if cur_buffer == '0':
            return button
        else:
            return cur_buffer + button




def main():

    # microwave
    # like calculator input
    # [A], appends (rightmost), if zero, replaces
    # [*A], multiplies current buffer
    # [/A], divides current buffer rounded down
    # [A->B], replaces all A's in buffer to Bs
    # [oct], replaces current buffer to octal
    # [bksp], removes rightmost digit of displayed value

    # every number they can reach with 3 button presses
    # try every combo
    # dedupe in hashmap
    # 
    input = read_input('input.txt')
    buttons = input[0].replace('[', '').replace(']', '')
    buttons = buttons.split(' ')

    answers = set()
    

    for i, button in enumerate(buttons):
        buffer = '0'
        result1 = press_button(buttons=buttons, cur_buffer=buffer, button=button)
        answers.add(int(result1))
        buffer1 = result1
        for j, button in enumerate(buttons):
            result2 = press_button(buttons=buttons, cur_buffer=buffer1, button=button)
            answers.add(int(result2))
            buffer2 = result2
            for k, button in enumerate(buttons):
                result3 = press_button(buttons=buttons, cur_buffer=buffer2, button=button)
                answers.add(int(result3))


    print(sum(answers))

if __name__ == '__main__':
    main()
