"""
Помимо того чтобы логи писать, нужно их ещё и уметь читать,
иначе мы будем как в известном анекдоте, писателями, а не читателями.

Для вас мы написали простую функцию обхода binary tree по уровням.
Также в репозитории есть файл с логами, написанными этой программой.

Напишите функцию restore_tree, которая принимает на вход путь до файла с логами
    и восстанавливать исходное BinaryTree.

Функция должна возвращать корень восстановленного дерева

def restore_tree(path_to_log_file: str) -> BinaryTreeNode:
    pass

Примечание: гарантируется, что все значения, хранящиеся в бинарном дереве уникальны
"""
import itertools
import logging
import random
from collections import deque
from dataclasses import dataclass
from typing import Optional
import re

logger = logging.getLogger("tree_walk")


@dataclass
class BinaryTreeNode:
    val: int
    left: Optional["BinaryTreeNode"] = None
    right: Optional["BinaryTreeNode"] = None

    def __repr__(self):
        return f"<BinaryTreeNode[{self.val}]>"


def walk(root: BinaryTreeNode):
    queue = deque([root])

    while queue:
        node = queue.popleft()

        logger.info(f"Visiting {node!r}")

        if node.left:
            logger.debug(
                f"{node!r} left is not empty. Adding {node.left!r} to the queue"
            )
            queue.append(node.left)

        if node.right:
            logger.debug(
                f"{node!r} right is not empty. Adding {node.right!r} to the queue"
            )
            queue.append(node.right)


counter = itertools.count(random.randint(1, 10 ** 6))


def get_tree(max_depth: int, level: int = 1) -> Optional[BinaryTreeNode]:
    if max_depth == 0:
        return None

    node_left = get_tree(max_depth - 1, level=level + 1)
    node_right = get_tree(max_depth - 1, level=level + 1)
    node = BinaryTreeNode(val=next(counter), left=node_left, right=node_right)

    return node


def restore_tree(path_to_log_file: str) -> BinaryTreeNode:
    """
    Func for restore tree with logs.

    @param path_to_log_file: 'str' path to log file
    @return: BinaryTreeNode
    """

    exp: str = r'\d+'
    count: int = 0
    root_dict = dict()
    parent_key = None
    with open(path_to_log_file, 'r') as file:

        for i_line in file:
            roots_list = re.findall(exp, i_line)
            if count == 0:
                parent_key = roots_list[0]
                count += 1

            if 'INFO' in i_line:
                number = roots_list[0]
                if number not in root_dict:
                    root_dict[number] = BinaryTreeNode(int(number), left=None, right=None)

            if "DEBUG" in i_line:
                par_rt, child_root = roots_list[0], roots_list[1]
                if child_root not in root_dict:
                    root_dict[child_root] = BinaryTreeNode(int(child_root), left=None, right=None)
                if 'left is not empty' in i_line:
                    root_dict[par_rt].left = root_dict[child_root]
                if 'right is not empty' in i_line:
                    root_dict[par_rt].right = root_dict[child_root]

    return root_dict[parent_key]







if __name__ == "__main__":
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(levelname)s:%(message)s",
        filename="walk_log_6.txt",
    )

    # root = get_tree(7)
    root = restore_tree('walk_log_2.txt')
    print(root)
    walk(root)
