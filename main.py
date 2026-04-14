# Импортируем библиотеку subprocess
import subprocess

# Определяем функцию git_config_list, которая будет выполнять команду Git 
# (нужно в консоль вывести результат работы команды git: git config --global --list)
def git_config_list():
    result = subprocess.run(['git', 'config', '--global', '--list'], stdout = subprocess.PIPE, text=True)
    output = result.stdout
    print(output)
    # Удаляем заглушку, создаем переменную result:
    # Используем subprocess.run для выполнения команды в переменной result
    # Выводим результат выполнения команды result.stdout
    
git_config_list()
# вызываем git_config_list()
