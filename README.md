Last updated: 2026-12-08

# مكتبة task_manager_cli للغة APL

مكتبة task_manager للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `task_manager`.

## التثبيت

```
عمار مكتبة تحميل task_manager_cli
```

أو من داخل مشروعك:

```apl
استورد task_manager
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `task_manager`، فلازم تكون متسطبة:

```
pip install task-manager-cli
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 11، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاسك_ماناجير_ماناجير_تاسك_ماناجير` | `task_manager.manager.TaskManager` | دالة |
| `تاسك_ماناجير_ماناجير_تاسك_ماناجير_أضف_تاسك` | `task_manager.manager.TaskManager.add_task` | دالة |
| `تاسك_ماناجير_ماناجير_تاسك_ماناجير_أضف_ديبيندينسي` | `task_manager.manager.TaskManager.add_dependency` | دالة |
| `تاسك_ماناجير_ماناجير_تاسك_ماناجير_أضف_سوبتاسك` | `task_manager.manager.TaskManager.add_subtask` | دالة |
| `تاسك_ماناجير_ماناجير_تاسك_ماناجير_جلب_التالي_تاسكس` | `task_manager.manager.TaskManager.get_next_tasks` | دالة |
| `تاسك_ماناجير_ماناجير_تاسك_ماناجير_جلب_تاسك_تري` | `task_manager.manager.TaskManager.get_task_tree` | دالة |
| `تاسك_ماناجير_ماناجير_تاسك_ماناجير_حدّث_تاسك_ستاتوس` | `task_manager.manager.TaskManager.update_task_status` | دالة |
| `تاسك_ماناجير_موديلس_بريوريتي` | `task_manager.models.Priority` | دالة |
| `تاسك_ماناجير_موديلس_تاسك` | `task_manager.models.Task` | دالة |
| `تاسك_ماناجير_موديلس_تاسك_ستاتوس` | `task_manager.models.TaskStatus` | دالة |
| `تاسك_ماناجير_موديلس_سوب_تاسك` | `task_manager.models.SubTask` | دالة |
| `تاسك_ماناجير_موديلس_بريوريتي_HIGH` | `task_manager.models.Priority.HIGH` | ثابت |
| `تاسك_ماناجير_موديلس_بريوريتي_LOW` | `task_manager.models.Priority.LOW` | ثابت |
| `تاسك_ماناجير_موديلس_بريوريتي_ميديوم` | `task_manager.models.Priority.MEDIUM` | ثابت |
| `تاسك_ماناجير_موديلس_تاسك_ستاتوس_DONE` | `task_manager.models.TaskStatus.DONE` | ثابت |
| `تاسك_ماناجير_موديلس_تاسك_ستاتوس_IN_بروجريس` | `task_manager.models.TaskStatus.IN_PROGRESS` | ثابت |
| `تاسك_ماناجير_موديلس_تاسك_ستاتوس_بلوكيد` | `task_manager.models.TaskStatus.BLOCKED` | ثابت |
| `تاسك_ماناجير_موديلس_تاسك_ستاتوس_بيندينج` | `task_manager.models.TaskStatus.PENDING` | ثابت |
| `تاسك_ماناجير_موديلس_تاسك_ستاتوس_ديفيريد` | `task_manager.models.TaskStatus.DEFERRED` | ثابت |
