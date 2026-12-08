"""مولّد تلقائياً — مكتبة task_manager_cli لـ APL.

مكتبة task_manager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية task_manager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TASK_MANAGER_CLI_FUNCS = {
    "تاسك_ماناجير_ماناجير_تاسك_ماناجير": "task_manager.manager.TaskManager",
    "تاسك_ماناجير_ماناجير_تاسك_ماناجير_أضف_تاسك": "task_manager.manager.TaskManager.add_task",
    "تاسك_ماناجير_ماناجير_تاسك_ماناجير_أضف_ديبيندينسي": "task_manager.manager.TaskManager.add_dependency",
    "تاسك_ماناجير_ماناجير_تاسك_ماناجير_أضف_سوبتاسك": "task_manager.manager.TaskManager.add_subtask",
    "تاسك_ماناجير_ماناجير_تاسك_ماناجير_جلب_التالي_تاسكس": "task_manager.manager.TaskManager.get_next_tasks",
    "تاسك_ماناجير_ماناجير_تاسك_ماناجير_جلب_تاسك_تري": "task_manager.manager.TaskManager.get_task_tree",
    "تاسك_ماناجير_ماناجير_تاسك_ماناجير_حدّث_تاسك_ستاتوس": "task_manager.manager.TaskManager.update_task_status",
    "تاسك_ماناجير_موديلس_بريوريتي": "task_manager.models.Priority",
    "تاسك_ماناجير_موديلس_تاسك": "task_manager.models.Task",
    "تاسك_ماناجير_موديلس_تاسك_ستاتوس": "task_manager.models.TaskStatus",
    "تاسك_ماناجير_موديلس_سوب_تاسك": "task_manager.models.SubTask",
}

TASK_MANAGER_CLI_CONSTS = {
    "تاسك_ماناجير_موديلس_بريوريتي_HIGH": "task_manager.models.Priority.HIGH",
    "تاسك_ماناجير_موديلس_بريوريتي_LOW": "task_manager.models.Priority.LOW",
    "تاسك_ماناجير_موديلس_بريوريتي_ميديوم": "task_manager.models.Priority.MEDIUM",
    "تاسك_ماناجير_موديلس_تاسك_ستاتوس_DONE": "task_manager.models.TaskStatus.DONE",
    "تاسك_ماناجير_موديلس_تاسك_ستاتوس_IN_بروجريس": "task_manager.models.TaskStatus.IN_PROGRESS",
    "تاسك_ماناجير_موديلس_تاسك_ستاتوس_بلوكيد": "task_manager.models.TaskStatus.BLOCKED",
    "تاسك_ماناجير_موديلس_تاسك_ستاتوس_بيندينج": "task_manager.models.TaskStatus.PENDING",
    "تاسك_ماناجير_موديلس_تاسك_ستاتوس_ديفيريد": "task_manager.models.TaskStatus.DEFERRED",
}

IMPORT_MODULES = ['task_manager', 'task_manager.manager', 'task_manager.models']
IMPORT_CHECK = r"(?<![\w.])(?:task_manager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TASK_MANAGER_CLI_HELP = [
    "# task_manager_cli - مكتبة task_manager للغة APL",
]

_TASK_MANAGER_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _task_manager_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TASK_MANAGER_CLI_CONSTS:
        return TASK_MANAGER_CLI_CONSTS[word]
    if word in TASK_MANAGER_CLI_FUNCS:
        return TASK_MANAGER_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TASK_MANAGER_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TASK_MANAGER_CLI_TOKEN.sub(_task_manager_cli_replace, text)
