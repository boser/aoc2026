import collections
import sys

def read_input(filename):
    with open(filename) as f:
        return [l.strip() for l in f.readlines() if l.strip() != '']
sys.setrecursionlimit(10000)
answers = set()
tried = set()

def press_button(cur_buffer: str, button: str) -> str:

    new_buffer = cur_buffer
    if button == 'oct':
        # transform octal
        new_buffer = str(oct(int(cur_buffer))[2:])
    elif button == 'bksp':
        if len(cur_buffer) == 1:
            new_buffer = '0'
        else:
            new_buffer =  cur_buffer[:-1]
    elif button.startswith('*'):
        new_buffer =  str(int(cur_buffer) * int(button[1:]))
    elif button.startswith('/'):
        new_buffer =  str(int(cur_buffer) // int(button[1:]))
    elif '->' in button:
        transforms = button.split('->')
        a = transforms[0]
        b = transforms[1]
        new_buffer =  cur_buffer.replace(a,b)
    else:
        if cur_buffer == '0':
            new_buffer = button
        else:
            new_buffer = cur_buffer + button
    if len(new_buffer) > 4:
        return cur_buffer
    else:
        return new_buffer

sys.setrecursionlimit(10000)

def spam_button(buttons: dict, current_buffer: str, depth: int):
    if depth > 9995:
        return
    for i, button in enumerate(buttons):
        if (current_buffer, button) in tried:
            print('already tried ', (current_buffer,button))
            return
        new_buffer = press_button(cur_buffer=current_buffer, button=button)
        print('buffer ', current_buffer, 'pressing button ', button, ' buffer ', current_buffer, ' => ', new_buffer)
        tried.add((current_buffer, button))
        answers.add(new_buffer)
        if new_buffer == current_buffer:
            continue
        spam_button(buttons=buttons, current_buffer=new_buffer, depth=depth+1)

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

    spam_button(buttons=buttons, current_buffer='0', depth=0)

    totes = 0
    for a in answers:
        totes += int(a)

    print(totes)

if __name__ == '__main__':
    main()
