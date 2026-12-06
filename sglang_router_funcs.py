"""مولّد تلقائياً — مكتبة sglang_router لـ APL.

مكتبة sglang_router للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sglang_router، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SGLANG_ROUTER_FUNCS = {
    "سجلانج_راوتير_راوتير_ارجس_راوتير_ارجس": "sglang_router.router_args.RouterArgs",
    "سجلانج_راوتير_راوتير_ارجس_راوتير_ارجس_أضف_كلي_ارجس": "sglang_router.router_args.RouterArgs.add_cli_args",
    "سجلانج_راوتير_راوتير_ارجس_راوتير_ارجس_فروم_كلي_ارجس": "sglang_router.router_args.RouterArgs.from_cli_args",
    "سجلانج_راوتير_راوتير_باكيند_فروم_نص": "sglang_router.router.backend_from_str",
    "سجلانج_راوتير_راوتير_بوليسي_فروم_نص": "sglang_router.router.policy_from_str",
    "سجلانج_راوتير_راوتير_بويلد_كونترول_بلان_اوث_إعداد": "sglang_router.router.build_control_plane_auth_config",
    "سجلانج_راوتير_راوتير_راوتير": "sglang_router.router.Router",
    "سجلانج_راوتير_راوتير_راوتير_بدء": "sglang_router.router.Router.start",
    "سجلانج_راوتير_راوتير_راوتير_فروم_ارجس": "sglang_router.router.Router.from_args",
    "سجلانج_راوتير_راوتير_رول_فروم_نص": "sglang_router.router.role_from_str",
    "سجلانج_راوتير_راوتير_هيستوري_باكيند_فروم_نص": "sglang_router.router.history_backend_from_str",
    "سجلانج_راوتير_سجلانج_راوتير_رس_جلب_افيلابل_تول_استدعاء_بارسيرس": "sglang_router.sglang_router_rs.get_available_tool_call_parsers",
    "سجلانج_راوتير_سجلانج_راوتير_رس_جلب_فيربوس_فيرسيون_نص": "sglang_router.sglang_router_rs.get_verbose_version_string",
    "سجلانج_راوتير_سجلانج_راوتير_رس_جلب_فيرسيون_نص": "sglang_router.sglang_router_rs.get_version_string",
    "سجلانج_راوتير_كلي_إنشاء_بارسير": "sglang_router.cli.create_parser",
    "سجلانج_راوتير_كلي_مين": "sglang_router.cli.main",
    "سجلانج_راوتير_لاونتش_راوتير_بارس_راوتير_ارجس": "sglang_router.launch_router.parse_router_args",
    "سجلانج_راوتير_لاونتش_راوتير_كوستوم_هيلب_فورماتير": "sglang_router.launch_router.CustomHelpFormatter",
    "سجلانج_راوتير_لاونتش_راوتير_لاونتش_راوتير": "sglang_router.launch_router.launch_router",
    "سجلانج_راوتير_لاونتش_راوتير_مين": "sglang_router.launch_router.main",
    "سجلانج_راوتير_ميني_لب_جلب_سيرفير_معلومات": "sglang_router.mini_lb.get_server_info",
    "سجلانج_راوتير_ميني_لب_جلب_موديل_معلومات": "sglang_router.mini_lb.get_model_info",
    "سجلانج_راوتير_ميني_لب_جلب_موديلس": "sglang_router.mini_lb.get_models",
    "سجلانج_راوتير_ميني_لب_فلوش_ذاكرة_مؤقتة": "sglang_router.mini_lb.flush_cache",
    "سجلانج_راوتير_ميني_لب_موديل_معلومات": "sglang_router.mini_lb.model_info",
    "سجلانج_راوتير_ميني_لب_ميب_وراب_يبف_6_ادريس": "sglang_router.mini_lb.maybe_wrap_ipv6_address",
    "سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير": "sglang_router.mini_lb.MiniLoadBalancer",
    "سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير_بدء": "sglang_router.mini_lb.MiniLoadBalancer.start",
    "سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير_جينيرات": "sglang_router.mini_lb.MiniLoadBalancer.generate",
    "سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير_جينيرات_تدفق": "sglang_router.mini_lb.MiniLoadBalancer.generate_stream",
    "سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير_سيليكت_زوج": "sglang_router.mini_lb.MiniLoadBalancer.select_pair",
    "سجلانج_راوتير_ميني_لب_هاندل_تشات_كومبليتيون_ريكويست": "sglang_router.mini_lb.handle_chat_completion_request",
    "سجلانج_راوتير_ميني_لب_هاندل_جينيرات_ريكويست": "sglang_router.mini_lb.handle_generate_request",
    "سجلانج_راوتير_ميني_لب_هاندل_كومبليتيون_ريكويست": "sglang_router.mini_lb.handle_completion_request",
    "سجلانج_راوتير_ميني_لب_هيلث_تشيك": "sglang_router.mini_lb.health_check",
    "سجلانج_راوتير_ميني_لب_هيلث_جينيرات": "sglang_router.mini_lb.health_generate",
}

SGLANG_ROUTER_CONSTS = {
    "سجلانج_راوتير_ميني_لب_يوهتب_تدفق_READ_CHUNK_SIZE": "sglang_router.mini_lb.AIOHTTP_STREAM_READ_CHUNK_SIZE",
}

IMPORT_MODULES = ['sglang_router', 'sglang_router.cli', 'sglang_router.launch_router', 'sglang_router.mini_lb', 'sglang_router.router', 'sglang_router.router_args', 'sglang_router.sglang_router_rs']
IMPORT_CHECK = r"(?<![\w.])(?:sglang_router)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SGLANG_ROUTER_HELP = [
    "# sglang_router - مكتبة sglang_router للغة APL",
]

_SGLANG_ROUTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sglang_router_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SGLANG_ROUTER_CONSTS:
        return SGLANG_ROUTER_CONSTS[word]
    if word in SGLANG_ROUTER_FUNCS:
        return SGLANG_ROUTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SGLANG_ROUTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SGLANG_ROUTER_TOKEN.sub(_sglang_router_replace, text)
