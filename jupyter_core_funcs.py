"""مولّد تلقائياً — مكتبة jupyter_core لـ APL.

مكتبة jupyter_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_CORE_FUNCS = {
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اب": "jupyter_core.application.JupyterApp",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اب_اكتب_افتراضي_إعداد": "jupyter_core.application.JupyterApp.write_default_config",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اب_بدء": "jupyter_core.application.JupyterApp.start",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اب_حمّل_إعداد_ملف": "jupyter_core.application.JupyterApp.load_config_file",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اب_لاونتش_ينستانك": "jupyter_core.application.JupyterApp.launch_instance",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اب_ميجرات_إعداد": "jupyter_core.application.JupyterApp.migrate_config",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اب_ينيتياليز": "jupyter_core.application.JupyterApp.initialize",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اسينك_اب": "jupyter_core.application.JupyterAsyncApp",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اسينك_اب_بدء_اسينك": "jupyter_core.application.JupyterAsyncApp.start_async",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اسينك_اب_لاونتش_ينستانك": "jupyter_core.application.JupyterAsyncApp.launch_instance",
    "جوبيتير_كور_ابليكاتيون_جوبيتير_اسينك_اب_ينيتياليز_اسينك": "jupyter_core.application.JupyterAsyncApp.initialize_async",
    "جوبيتير_كور_ابليكاتيون_نو_بدء": "jupyter_core.application.NoStart",
    "جوبيتير_كور_باثس_بريفير_ينفيرونمينت_وفير_وسير": "jupyter_core.paths.prefer_environment_over_user",
    "جوبيتير_كور_باثس_جلب_ملف_نمط": "jupyter_core.paths.get_file_mode",
    "جوبيتير_كور_باثس_جلب_هوم_دير": "jupyter_core.paths.get_home_dir",
    "جوبيتير_كور_باثس_جوبيتير_إعداد_دير": "jupyter_core.paths.jupyter_config_dir",
    "جوبيتير_كور_باثس_جوبيتير_إعداد_مسار": "jupyter_core.paths.jupyter_config_path",
    "جوبيتير_كور_باثس_جوبيتير_بيانات_دير": "jupyter_core.paths.jupyter_data_dir",
    "جوبيتير_كور_باثس_جوبيتير_رونتيم_دير": "jupyter_core.paths.jupyter_runtime_dir",
    "جوبيتير_كور_باثس_جوبيتير_مسار": "jupyter_core.paths.jupyter_path",
    "جوبيتير_كور_باثس_سيكور_اكتب": "jupyter_core.paths.secure_write",
    "جوبيتير_كور_باثس_هل_ملف_هيدين_بوسيكس": "jupyter_core.paths.is_file_hidden_posix",
    "جوبيتير_كور_باثس_هل_ملف_هيدين_وين": "jupyter_core.paths.is_file_hidden_win",
    "جوبيتير_كور_باثس_هل_هيدين": "jupyter_core.paths.is_hidden",
    "جوبيتير_كور_باثس_وس_بلاتفورم_ديرس": "jupyter_core.paths.use_platform_dirs",
    "جوبيتير_كور_باثس_وين_32_ريستريكت_ملف_إلى_وسير": "jupyter_core.paths.win32_restrict_file_to_user",
    "جوبيتير_كور_باثس_يسوي_ينسيكور_اكتب_وارنينج": "jupyter_core.paths.issue_insecure_write_warning",
    "جوبيتير_كور_باثس_يكسيستس": "jupyter_core.paths.exists",
    "جوبيتير_كور_باثس_ينفسيت": "jupyter_core.paths.envset",
    "جوبيتير_كور_تراوبليشوت_جلب_بيانات": "jupyter_core.troubleshoot.get_data",
    "جوبيتير_كور_تراوبليشوت_سوبس": "jupyter_core.troubleshoot.subs",
    "جوبيتير_كور_تراوبليشوت_مين": "jupyter_core.troubleshoot.main",
    "جوبيتير_كور_كوماند_جوبيتير_بارسير": "jupyter_core.command.JupyterParser",
    "جوبيتير_كور_كوماند_جوبيتير_بارسير_2": "jupyter_core.command.jupyter_parser",
    "جوبيتير_كور_كوماند_جوبيتير_بارسير_ارجكومبليت": "jupyter_core.command.JupyterParser.argcomplete",
    "جوبيتير_كور_كوماند_قائمة_سوبكوماندس": "jupyter_core.command.list_subcommands",
    "جوبيتير_كور_كوماند_مين": "jupyter_core.command.main",
    "جوبيتير_كور_ميجرات_جلب_يبيثون_دير": "jupyter_core.migrate.get_ipython_dir",
    "جوبيتير_كور_ميجرات_جوبيتير_ميجرات": "jupyter_core.migrate.JupyterMigrate",
    "جوبيتير_كور_ميجرات_جوبيتير_ميجرات_بدء": "jupyter_core.migrate.JupyterMigrate.start",
    "جوبيتير_كور_ميجرات_ميجرات": "jupyter_core.migrate.migrate",
    "جوبيتير_كور_ميجرات_ميجرات_إعداد": "jupyter_core.migrate.migrate_config",
    "جوبيتير_كور_ميجرات_ميجرات_دير": "jupyter_core.migrate.migrate_dir",
    "جوبيتير_كور_ميجرات_ميجرات_ستاتيك_كوستوم": "jupyter_core.migrate.migrate_static_custom",
    "جوبيتير_كور_ميجرات_ميجرات_ملف": "jupyter_core.migrate.migrate_file",
    "جوبيتير_كور_ميجرات_ميجرات_واحد": "jupyter_core.migrate.migrate_one",
    "جوبيتير_كور_وتيلس_ديبريكاتيون": "jupyter_core.utils.deprecation",
    "جوبيتير_كور_وتيلس_شغّل_تزامن": "jupyter_core.utils.run_sync",
    "جوبيتير_كور_وتيلس_ينسور_اسينك": "jupyter_core.utils.ensure_async",
    "جوبيتير_كور_وتيلس_ينسور_دير_يكسيستس": "jupyter_core.utils.ensure_dir_exists",
    "جوبيتير_كور_وتيلس_ينسور_يفينت_لوب": "jupyter_core.utils.ensure_event_loop",
}

JUPYTER_CORE_CONSTS = {
    "جوبيتير_كور_باثس_UF_هيدين": "jupyter_core.paths.UF_HIDDEN",
    "جوبيتير_كور_باثس_ابنام": "jupyter_core.paths.APPNAME",
}

IMPORT_MODULES = ['jupyter_core', 'jupyter_core.application', 'jupyter_core.command', 'jupyter_core.migrate', 'jupyter_core.paths', 'jupyter_core.troubleshoot', 'jupyter_core.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_CORE_HELP = [
    "# jupyter_core - مكتبة jupyter_core للغة APL",
]

_JUPYTER_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_CORE_CONSTS:
        return JUPYTER_CORE_CONSTS[word]
    if word in JUPYTER_CORE_FUNCS:
        return JUPYTER_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_CORE_TOKEN.sub(_jupyter_core_replace, text)
