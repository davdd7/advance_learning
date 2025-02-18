import os
import psutil


def get_username():
    return os.getlogin()


def process_count(username: str) -> int:
    count = 0

    for proc in psutil.process_iter(['username']):

        if username in str(proc.info['username']):
            count += 1

    # количество процессов, запущенных из-под
    # текущего пользователя username
    return count


def total_memory_usage(root_pid: int) -> float:
    # суммарное потребление памяти древа процессов
    # с корнем root_pid в процентах

    root_process = psutil.Process(root_pid)

    descendants = root_process.children(recursive=True)
    descendants.append(root_process)

    total_memory = sum(proc.memory_info().rss for proc in descendants)

    total_system_memory = psutil.virtual_memory().total

    memory_usage_percent = total_memory/total_system_memory * 100

    return memory_usage_percent

if __name__ == '__main__':
    username = get_username()

    print(process_count(username))

    some_pid = os.getpid()

    print('Memory usages {:.4}%'.format(
        total_memory_usage(some_pid)
    ))

