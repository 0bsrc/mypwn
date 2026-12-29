# Newline and Carriage return problem

The terminal driver in order to print continuesly data on newlines it uses two characters:
- newline character ('\n') -> jumps to the next line, maintaining the same 'column' position
With only newline the cursor would move from first line to second line like this:   
```text
Lines    Cursor
1        [x]
2        [x]
```
- The command like uses the carriage return character in order to start from the left-most position ('\r')

By default the terminal driver interprets every '\n' character as '\r\n', but this can depend on the system settings too.
If the programmer is also reading in raw mode this behaviour could still be different. 

*Raw mode is when the terminal stop adjusting your screen output and your keystrokes effects, passing raw bytes straight through. For example when you press Ctrl+C the terminal actually map this keys combination to an actual effect on the program execution. This happens only if raw mode is disabled. If raw mode is enabled the exact second you press C that value is already sent through the standard input stream*

For this project i had to solve this problem by replacing every '\n' with '\r\n': `sys.stdout.buffer.write(data.replace(b"\n", b"\r\n"))`
