import subprocess


def who_am_i() -> str:
    """
    find username
    @return:
    str username
    """
    whoami_command = ['whoami']
    result = subprocess.run(whoami_command, capture_output=True, text=True)
    username = result.stdout.strip()
    return username

def process_count(username: str) -> int:
    ps_command = ['ps', '-u', username, '--noheaders']
    result = subprocess.run(ps_command, text=True, capture_output=True)
    procs_count = len(result.stdout.splitlines())
    # количество процессов, запущенных из-под
    # текущего пользователя username
    return procs_count


def total_memory_usage(root_pid: int) -> float:
    # суммарное потребление памяти древа процессов
    # с корнем root_pid в процентах
    pass


if __name__ == '__main__':
    name = who_am_i()
    print(process_count(name))
