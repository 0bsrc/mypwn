import subprocess
from subprocess import PIPE, STDOUT, Popen
import sys
import threading

__all__ = ["Process"]

# PROCESSES MANAGEMET -----------
# PROCESS CLASS

class Process:

    def __init__(self, process_name):
        # Name of process
        self.process_name = process_name
        
        try:
            # Creating the subprocess
            self.process = Popen(
                    [process_name], 
                    stdin=PIPE,
                    stdout=PIPE,
                    stderr=STDOUT,
                    bufsize=1,
                    text=True)
            # By default python sends output and stderr to your terminal.
            # The PIPE option creates a sort of channel between your program and the child process.
            # why text=True? Because Popen decodes the output(stdout and stderr) into Bytes objects and not into strings.

        except FileNotFoundError as e:
            raise RuntimeError(
                 f"Error in process(): {e}"
            ) from e

        # Exceptions -> Runtime errors that can cause program termination if not properly managed by an except statement.
        # RuntimeError is a python built-in generic exception
        # RuntimeError(f"Error in processs(): {e}") is a new instance of that built-in error
        # from e -> meaning it comes from FileNotFoundError

    def send(self, data):
        self.process.stdin.write(data)
        self.process.stdin.flush()

        # Cannot use communicate() in this case cuz it manages stdin and stdout by itself reading data, receiving the output and then closing the connection
        
    def read_output(self):
        for line in self.process.stdout:
            sys.stdout.write(line.replace("\n", "\r\n"))
            sys.stdout.flush()
        # If i don't use a loop it could only read the first line and stop.

        # Second Option: print(line.replace("\n", "\r\n"), end="", flush=True) 
        # Why line.replace(...) -> In raw mode '\n' isn't replaced with '\r\n' as usual so i had to do it manually
        # end="" -> cuz by default print have end="\n" 

    def interactive(self):
        
        # FIRST THREAD - Keep the Reading output thread open
        t = threading.Thread(target = self.read_output, daemon=True)
        t.start()

        # dameon = True makes sure the thread is considered a background worker that will be closed when the main thread is closed.

        # SECOND THREAD - sending data

        try:
            while self.process.poll() is None:
                data = input()
                if data.lower == "exit":
                    print("Quitting")
                    break
                self.process.stdin.write(data+"\n") # DO NOT FORGET '\n'. input() removes it by default
                self.process.stdin.flush()
        except KeyboardInterrupt:
            print("User stopped. Quitting", file=sys.stderr)
            sys.exit(1)
        except BrokenPipeError as e:
            print(f"Error reading input : {e}", file=sys.stderr)
            sys.exit(1)
        finally:

            self.process.stdin.close()
            self.process.terminate()

        


