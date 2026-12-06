# مكتبة sglang_router للغة APL

مكتبة sglang_router للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sglang_router`.

## التثبيت

```
عمار مكتبة تحميل sglang_router
```

أو من داخل مشروعك:

```apl
استورد sglang_router
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sglang_router`، فلازم تكون متسطبة:

```
pip install sglang-router
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 36، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سجلانج_راوتير_راوتير_ارجس_راوتير_ارجس` | `sglang_router.router_args.RouterArgs` | دالة |
| `سجلانج_راوتير_راوتير_ارجس_راوتير_ارجس_أضف_كلي_ارجس` | `sglang_router.router_args.RouterArgs.add_cli_args` | دالة |
| `سجلانج_راوتير_راوتير_ارجس_راوتير_ارجس_فروم_كلي_ارجس` | `sglang_router.router_args.RouterArgs.from_cli_args` | دالة |
| `سجلانج_راوتير_راوتير_باكيند_فروم_نص` | `sglang_router.router.backend_from_str` | دالة |
| `سجلانج_راوتير_راوتير_بوليسي_فروم_نص` | `sglang_router.router.policy_from_str` | دالة |
| `سجلانج_راوتير_راوتير_بويلد_كونترول_بلان_اوث_إعداد` | `sglang_router.router.build_control_plane_auth_config` | دالة |
| `سجلانج_راوتير_راوتير_راوتير` | `sglang_router.router.Router` | دالة |
| `سجلانج_راوتير_راوتير_راوتير_بدء` | `sglang_router.router.Router.start` | دالة |
| `سجلانج_راوتير_راوتير_راوتير_فروم_ارجس` | `sglang_router.router.Router.from_args` | دالة |
| `سجلانج_راوتير_راوتير_رول_فروم_نص` | `sglang_router.router.role_from_str` | دالة |
| `سجلانج_راوتير_راوتير_هيستوري_باكيند_فروم_نص` | `sglang_router.router.history_backend_from_str` | دالة |
| `سجلانج_راوتير_سجلانج_راوتير_رس_جلب_افيلابل_تول_استدعاء_بارسيرس` | `sglang_router.sglang_router_rs.get_available_tool_call_parsers` | دالة |
| `سجلانج_راوتير_سجلانج_راوتير_رس_جلب_فيربوس_فيرسيون_نص` | `sglang_router.sglang_router_rs.get_verbose_version_string` | دالة |
| `سجلانج_راوتير_سجلانج_راوتير_رس_جلب_فيرسيون_نص` | `sglang_router.sglang_router_rs.get_version_string` | دالة |
| `سجلانج_راوتير_كلي_إنشاء_بارسير` | `sglang_router.cli.create_parser` | دالة |
| `سجلانج_راوتير_كلي_مين` | `sglang_router.cli.main` | دالة |
| `سجلانج_راوتير_لاونتش_راوتير_بارس_راوتير_ارجس` | `sglang_router.launch_router.parse_router_args` | دالة |
| `سجلانج_راوتير_لاونتش_راوتير_كوستوم_هيلب_فورماتير` | `sglang_router.launch_router.CustomHelpFormatter` | دالة |
| `سجلانج_راوتير_لاونتش_راوتير_لاونتش_راوتير` | `sglang_router.launch_router.launch_router` | دالة |
| `سجلانج_راوتير_لاونتش_راوتير_مين` | `sglang_router.launch_router.main` | دالة |
| `سجلانج_راوتير_ميني_لب_جلب_سيرفير_معلومات` | `sglang_router.mini_lb.get_server_info` | دالة |
| `سجلانج_راوتير_ميني_لب_جلب_موديل_معلومات` | `sglang_router.mini_lb.get_model_info` | دالة |
| `سجلانج_راوتير_ميني_لب_جلب_موديلس` | `sglang_router.mini_lb.get_models` | دالة |
| `سجلانج_راوتير_ميني_لب_فلوش_ذاكرة_مؤقتة` | `sglang_router.mini_lb.flush_cache` | دالة |
| `سجلانج_راوتير_ميني_لب_موديل_معلومات` | `sglang_router.mini_lb.model_info` | دالة |
| `سجلانج_راوتير_ميني_لب_ميب_وراب_يبف_6_ادريس` | `sglang_router.mini_lb.maybe_wrap_ipv6_address` | دالة |
| `سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير` | `sglang_router.mini_lb.MiniLoadBalancer` | دالة |
| `سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير_بدء` | `sglang_router.mini_lb.MiniLoadBalancer.start` | دالة |
| `سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير_جينيرات` | `sglang_router.mini_lb.MiniLoadBalancer.generate` | دالة |
| `سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير_جينيرات_تدفق` | `sglang_router.mini_lb.MiniLoadBalancer.generate_stream` | دالة |
| `سجلانج_راوتير_ميني_لب_ميني_حمّل_بالانسير_سيليكت_زوج` | `sglang_router.mini_lb.MiniLoadBalancer.select_pair` | دالة |
| `سجلانج_راوتير_ميني_لب_هاندل_تشات_كومبليتيون_ريكويست` | `sglang_router.mini_lb.handle_chat_completion_request` | دالة |
| `سجلانج_راوتير_ميني_لب_هاندل_جينيرات_ريكويست` | `sglang_router.mini_lb.handle_generate_request` | دالة |
| `سجلانج_راوتير_ميني_لب_هاندل_كومبليتيون_ريكويست` | `sglang_router.mini_lb.handle_completion_request` | دالة |
| `سجلانج_راوتير_ميني_لب_هيلث_تشيك` | `sglang_router.mini_lb.health_check` | دالة |
| `سجلانج_راوتير_ميني_لب_هيلث_جينيرات` | `sglang_router.mini_lb.health_generate` | دالة |
| `سجلانج_راوتير_ميني_لب_يوهتب_تدفق_READ_CHUNK_SIZE` | `sglang_router.mini_lb.AIOHTTP_STREAM_READ_CHUNK_SIZE` | ثابت |
