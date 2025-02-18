import subprocess
import time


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
    with open('total_memory_usage.log', 'a') as fi:
        try:
            fi.write('Time - {:.4} with rootpid - {}\n'.format(time.time(), root_pid))
            pstree_command = f"pstree -p {root_pid} | grep -o '([0-9]\\+)' | grep -o '[0-9]\\+'"

            pids = subprocess.run(pstree_command, capture_output=True, text=True, shell=True)
            pids = pids.stdout.splitlines()


            if str(root_pid) not in pids:
                pids.append(str(root_pid))

            total_memory = 0

            for pid in pids:
                fi.write(pid + '\n')
                print(pid)
                ps_command = f"ps -o rss= -p {pid}"
                memory_usage = subprocess.run(ps_command, capture_output=True, text=True, shell=True)
                if memory_usage.stdout.strip():
                    total_memory += int(memory_usage.stdout.strip())

            total_memory *= 1024

            fi.write(f'Total root_proc memory: {total_memory}\n')

            mem_command = "grep MemTotal /proc/meminfo | awk '{print $2}'"

            total_system_memory_ps = subprocess.run(
                mem_command,
                capture_output=True,
                text=True,
                shell=True
            )

            total_system_memory = int(total_system_memory_ps.stdout.strip()) * 1024

            fi.write(f'Total system memory - {total_system_memory}\n')

            memory_usage_percent = (total_memory / total_system_memory) * 100

            fi.write(f'Memory usage percent - {memory_usage_percent}\n')

            return memory_usage_percent

        except Exception as e:
            raise RuntimeError(f'Error {e}')


    # суммарное потребление памяти древа процессов
    # с корнем root_pid в процентах



if __name__ == '__main__':
    name = who_am_i()
    print(process_count(name))

    print('{:.4}%'.format(total_memory_usage(3642)))
