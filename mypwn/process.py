import subprocess

__all__ = ["Process"]

# PROCESSES MANAGEMET -----------
# PROCESS CLASS

class Process:

    def __init__(self, process_name):
        # Name of process
        self.process_name = process_name
        
        try:
            # Creating the subprocess
            self.process = subprocess.Popen(
                    [process_name], 
                    stdout=subprocess.PIPE, 
                    stderr=subprocess.PIPE,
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
        return self.process.communicate(data)

    def interactive(self):
        pass
        # ISTG there's too much to do HERE
        # Tbh i don't even know how to start



