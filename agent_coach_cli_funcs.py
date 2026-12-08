"""مولّد تلقائياً — مكتبة agent_coach_cli لـ APL.

مكتبة agentcoach للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentcoach، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENT_COACH_CLI_FUNCS = {
    "اجينتكوتش_باثس_جودج_وركدير": "agentcoach.paths.judge_workdir",
    "اجينتكوتش_باثس_كوتش_هوم": "agentcoach.paths.coach_home",
    "اجينتكوتش_باثس_هيستوري_دير": "agentcoach.paths.history_dir",
    "اجينتكوتش_تعريب_ت": "agentcoach.i18n.t",
    "اجينتكوتش_تعريب_ديتيكت_لانج": "agentcoach.i18n.detect_lang",
    "اجينتكوتش_جودج_اوتبوت_ستشيما": "agentcoach.judge.output_schema",
    "اجينتكوتش_جودج_بويلد_برومبت": "agentcoach.judge.build_prompt",
    "اجينتكوتش_جودج_جودج_سيسيون": "agentcoach.judge.judge_session",
    "اجينتكوتش_جودج_جودج_كثير": "agentcoach.judge.judge_many",
    "اجينتكوتش_جودج_ريندير_ترانسكريبت": "agentcoach.judge.render_transcript",
    "اجينتكوتش_جودج_سوماريز_جابس": "agentcoach.judge.summarize_gaps",
    "اجينتكوتش_رانك_اكتيفيتي_بونوس": "agentcoach.rank.activity_bonus",
    "اجينتكوتش_رانك_بيلود": "agentcoach.rank.payload",
    "اجينتكوتش_رانك_تير_من": "agentcoach.rank.tier_of",
    "اجينتكوتش_رانك_سيسيون_سكور": "agentcoach.rank.session_score",
    "اجينتكوتش_رانك_نافذة_سيسيونس": "agentcoach.rank.window_sessions",
    "اجينتكوتش_رانك_ويكلي": "agentcoach.rank.weekly",
    "اجينتكوتش_رانك_يسوي_ورل": "agentcoach.rank.issue_url",
    "اجينتكوتش_روبريك_حمّل_روبريك": "agentcoach.rubric.load_rubric",
    "اجينتكوتش_روبريك_ديم_يدس": "agentcoach.rubric.dim_ids",
    "اجينتكوتش_روبريك_لوكاليز": "agentcoach.rubric.localize",
    "اجينتكوتش_ريبورت_ريندير": "agentcoach.report.render",
    "اجينتكوتش_ريداكت_ريداكت": "agentcoach.redact.redact",
    "اجينتكوتش_ستور_اجريجات": "agentcoach.store.aggregate",
    "اجينتكوتش_ستور_بويلد_شغّل": "agentcoach.store.build_run",
    "اجينتكوتش_ستور_حمّل_رونس": "agentcoach.store.load_runs",
    "اجينتكوتش_ستور_ساف_شغّل": "agentcoach.store.save_run",
    "اجينتكوتش_ستور_ميس_سوماري": "agentcoach.store.miss_summary",
    "اجينتكوتش_سيتوب_اوديت_إلى_جسون": "agentcoach.setup_audit.to_json",
    "اجينتكوتش_سيتوب_اوديت_اوديت": "agentcoach.setup_audit.audit",
    "اجينتكوتش_سيتوب_اوديت_تشيك": "agentcoach.setup_audit.Check",
    "اجينتكوتش_سيتوب_اوديت_سكور": "agentcoach.setup_audit.score",
    "اجينتكوتش_سيتوب_اوديت_سيتوب": "agentcoach.setup_audit.Setup",
    "اجينتكوتش_سيتوب_اوديت_سيتوب_افتراضي_نمط": "agentcoach.setup_audit.Setup.default_mode",
    "اجينتكوتش_سيتوب_اوديت_سيتوب_بيرم": "agentcoach.setup_audit.Setup.perm",
    "اجينتكوتش_سيتوب_اوديت_سيتوب_حمّل": "agentcoach.setup_audit.Setup.load",
    "اجينتكوتش_سيتوب_اوديت_سيتوب_ساندبوكس_عند": "agentcoach.setup_audit.Setup.sandbox_on",
    "اجينتكوتش_سيتوب_اوديت_سيتوب_هوكس": "agentcoach.setup_audit.Setup.hooks",
    "اجينتكوتش_كارد_ريندير_كارد": "agentcoach.card.render_card",
    "اجينتكوتش_كلي_كمد_رانك": "agentcoach.cli.cmd_rank",
    "اجينتكوتش_كلي_كمد_ريبورت": "agentcoach.cli.cmd_report",
    "اجينتكوتش_كلي_كمد_سكان": "agentcoach.cli.cmd_scan",
    "اجينتكوتش_كلي_كمد_سوماري": "agentcoach.cli.cmd_summary",
    "اجينتكوتش_كلي_كمد_سيتوب": "agentcoach.cli.cmd_setup",
    "اجينتكوتش_كلي_كمد_شغّل": "agentcoach.cli.cmd_run",
    "اجينتكوتش_كلي_كمد_هيستوري": "agentcoach.cli.cmd_history",
    "اجينتكوتش_كلي_مين": "agentcoach.cli.main",
    "اجينتكوتش_كوليكت_بارس_كلاود_ملف": "agentcoach.collect.parse_claude_file",
    "اجينتكوتش_كوليكت_بارس_كوديكس_ملف": "agentcoach.collect.parse_codex_file",
    "اجينتكوتش_كوليكت_بيك_عينة": "agentcoach.collect.pick_sample",
    "اجينتكوتش_كوليكت_تكرار_كلاود": "agentcoach.collect.iter_claude",
    "اجينتكوتش_كوليكت_تكرار_كوديكس": "agentcoach.collect.iter_codex",
    "اجينتكوتش_كوليكت_تورن": "agentcoach.collect.Turn",
    "اجينتكوتش_كوليكت_سيسيون": "agentcoach.collect.Session",
    "اجينتكوتش_كوليكت_سيسيون_إلى_قاموس": "agentcoach.collect.Session.to_dict",
    "اجينتكوتش_كوليكت_سيسيون_موديل_ميكس": "agentcoach.collect.Session.model_mix",
    "اجينتكوتش_كوليكت_كلاود_روت": "agentcoach.collect.claude_root",
    "اجينتكوتش_كوليكت_كوديكس_روت": "agentcoach.collect.codex_root",
    "اجينتكوتش_كوليكت_كوليكت": "agentcoach.collect.collect",
    "اجينتكوتش_كوليكت_نو_وتك": "agentcoach.collect.now_utc",
    "اجينتكوتش_هيوريستيكس_سكور_سيسيون": "agentcoach.heuristics.score_session",
}

AGENT_COACH_CLI_CONSTS = {
    "اجينتكوتش_جودج_MAX_TURN_CHARS": "agentcoach.judge.MAX_TURN_CHARS",
    "اجينتكوتش_جودج_MAX_سيسيون_CHARS": "agentcoach.judge.MAX_SESSION_CHARS",
    "اجينتكوتش_رانك_BONUS_CAP": "agentcoach.rank.BONUS_CAP",
    "اجينتكوتش_رانك_BONUS_FULL_AT": "agentcoach.rank.BONUS_FULL_AT",
    "اجينتكوتش_رانك_MIN_كونفيرساتيونس": "agentcoach.rank.MIN_CONVERSATIONS",
    "اجينتكوتش_رانك_ستشيما": "agentcoach.rank.SCHEMA",
    "اجينتكوتش_رانك_نافذة_DAYS": "agentcoach.rank.WINDOW_DAYS",
    "اجينتكوتش_ريبورت_تيمبلات": "agentcoach.report.TEMPLATE",
    "اجينتكوتش_سيتوب_اوديت_FAIL": "agentcoach.setup_audit.FAIL",
    "اجينتكوتش_سيتوب_اوديت_NA": "agentcoach.setup_audit.NA",
    "اجينتكوتش_سيتوب_اوديت_PASS": "agentcoach.setup_audit.PASS",
    "اجينتكوتش_سيتوب_اوديت_WARN": "agentcoach.setup_audit.WARN",
    "اجينتكوتش_كارد_REPO_URL": "agentcoach.card.REPO_URL",
}

IMPORT_MODULES = ['agentcoach', 'agentcoach.card', 'agentcoach.cli', 'agentcoach.collect', 'agentcoach.heuristics', 'agentcoach.i18n', 'agentcoach.judge', 'agentcoach.paths', 'agentcoach.rank', 'agentcoach.redact', 'agentcoach.report', 'agentcoach.rubric', 'agentcoach.setup_audit', 'agentcoach.store']
IMPORT_CHECK = r"(?<![\w.])(?:agentcoach)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENT_COACH_CLI_HELP = [
    "# agent_coach_cli - مكتبة agentcoach للغة APL",
]

_AGENT_COACH_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agent_coach_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENT_COACH_CLI_CONSTS:
        return AGENT_COACH_CLI_CONSTS[word]
    if word in AGENT_COACH_CLI_FUNCS:
        return AGENT_COACH_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENT_COACH_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENT_COACH_CLI_TOKEN.sub(_agent_coach_cli_replace, text)
