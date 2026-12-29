Last updated: 2026-12-08

# مكتبة agent_coach_cli للغة APL

مكتبة agentcoach للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentcoach`.

## التثبيت

```
عمار مكتبة تحميل agent_coach_cli
```

أو من داخل مشروعك:

```apl
استورد agentcoach
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentcoach`، فلازم تكون متسطبة:

```
pip install agent-coach-cli
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 61، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينتكوتش_باثس_جودج_وركدير` | `agentcoach.paths.judge_workdir` | دالة |
| `اجينتكوتش_باثس_كوتش_هوم` | `agentcoach.paths.coach_home` | دالة |
| `اجينتكوتش_باثس_هيستوري_دير` | `agentcoach.paths.history_dir` | دالة |
| `اجينتكوتش_تعريب_ت` | `agentcoach.i18n.t` | دالة |
| `اجينتكوتش_تعريب_ديتيكت_لانج` | `agentcoach.i18n.detect_lang` | دالة |
| `اجينتكوتش_جودج_اوتبوت_ستشيما` | `agentcoach.judge.output_schema` | دالة |
| `اجينتكوتش_جودج_بويلد_برومبت` | `agentcoach.judge.build_prompt` | دالة |
| `اجينتكوتش_جودج_جودج_سيسيون` | `agentcoach.judge.judge_session` | دالة |
| `اجينتكوتش_جودج_جودج_كثير` | `agentcoach.judge.judge_many` | دالة |
| `اجينتكوتش_جودج_ريندير_ترانسكريبت` | `agentcoach.judge.render_transcript` | دالة |
| `اجينتكوتش_جودج_سوماريز_جابس` | `agentcoach.judge.summarize_gaps` | دالة |
| `اجينتكوتش_رانك_اكتيفيتي_بونوس` | `agentcoach.rank.activity_bonus` | دالة |
| `اجينتكوتش_رانك_بيلود` | `agentcoach.rank.payload` | دالة |
| `اجينتكوتش_رانك_تير_من` | `agentcoach.rank.tier_of` | دالة |
| `اجينتكوتش_رانك_سيسيون_سكور` | `agentcoach.rank.session_score` | دالة |
| `اجينتكوتش_رانك_نافذة_سيسيونس` | `agentcoach.rank.window_sessions` | دالة |
| `اجينتكوتش_رانك_ويكلي` | `agentcoach.rank.weekly` | دالة |
| `اجينتكوتش_رانك_يسوي_ورل` | `agentcoach.rank.issue_url` | دالة |
| `اجينتكوتش_روبريك_حمّل_روبريك` | `agentcoach.rubric.load_rubric` | دالة |
| `اجينتكوتش_روبريك_ديم_يدس` | `agentcoach.rubric.dim_ids` | دالة |
| `اجينتكوتش_روبريك_لوكاليز` | `agentcoach.rubric.localize` | دالة |
| `اجينتكوتش_ريبورت_ريندير` | `agentcoach.report.render` | دالة |
| `اجينتكوتش_ريداكت_ريداكت` | `agentcoach.redact.redact` | دالة |
| `اجينتكوتش_ستور_اجريجات` | `agentcoach.store.aggregate` | دالة |
| `اجينتكوتش_ستور_بويلد_شغّل` | `agentcoach.store.build_run` | دالة |
| `اجينتكوتش_ستور_حمّل_رونس` | `agentcoach.store.load_runs` | دالة |
| `اجينتكوتش_ستور_ساف_شغّل` | `agentcoach.store.save_run` | دالة |
| `اجينتكوتش_ستور_ميس_سوماري` | `agentcoach.store.miss_summary` | دالة |
| `اجينتكوتش_سيتوب_اوديت_إلى_جسون` | `agentcoach.setup_audit.to_json` | دالة |
| `اجينتكوتش_سيتوب_اوديت_اوديت` | `agentcoach.setup_audit.audit` | دالة |
| `اجينتكوتش_سيتوب_اوديت_تشيك` | `agentcoach.setup_audit.Check` | دالة |
| `اجينتكوتش_سيتوب_اوديت_سكور` | `agentcoach.setup_audit.score` | دالة |
| `اجينتكوتش_سيتوب_اوديت_سيتوب` | `agentcoach.setup_audit.Setup` | دالة |
| `اجينتكوتش_سيتوب_اوديت_سيتوب_افتراضي_نمط` | `agentcoach.setup_audit.Setup.default_mode` | دالة |
| `اجينتكوتش_سيتوب_اوديت_سيتوب_بيرم` | `agentcoach.setup_audit.Setup.perm` | دالة |
| `اجينتكوتش_سيتوب_اوديت_سيتوب_حمّل` | `agentcoach.setup_audit.Setup.load` | دالة |
| `اجينتكوتش_سيتوب_اوديت_سيتوب_ساندبوكس_عند` | `agentcoach.setup_audit.Setup.sandbox_on` | دالة |
| `اجينتكوتش_سيتوب_اوديت_سيتوب_هوكس` | `agentcoach.setup_audit.Setup.hooks` | دالة |
| `اجينتكوتش_كارد_ريندير_كارد` | `agentcoach.card.render_card` | دالة |
| `اجينتكوتش_كلي_كمد_رانك` | `agentcoach.cli.cmd_rank` | دالة |
| `اجينتكوتش_كلي_كمد_ريبورت` | `agentcoach.cli.cmd_report` | دالة |
| `اجينتكوتش_كلي_كمد_سكان` | `agentcoach.cli.cmd_scan` | دالة |
| `اجينتكوتش_كلي_كمد_سوماري` | `agentcoach.cli.cmd_summary` | دالة |
| `اجينتكوتش_كلي_كمد_سيتوب` | `agentcoach.cli.cmd_setup` | دالة |
| `اجينتكوتش_كلي_كمد_شغّل` | `agentcoach.cli.cmd_run` | دالة |
| `اجينتكوتش_كلي_كمد_هيستوري` | `agentcoach.cli.cmd_history` | دالة |
| `اجينتكوتش_كلي_مين` | `agentcoach.cli.main` | دالة |
| `اجينتكوتش_كوليكت_بارس_كلاود_ملف` | `agentcoach.collect.parse_claude_file` | دالة |
| `اجينتكوتش_كوليكت_بارس_كوديكس_ملف` | `agentcoach.collect.parse_codex_file` | دالة |
| `اجينتكوتش_كوليكت_بيك_عينة` | `agentcoach.collect.pick_sample` | دالة |
| `اجينتكوتش_كوليكت_تكرار_كلاود` | `agentcoach.collect.iter_claude` | دالة |
| `اجينتكوتش_كوليكت_تكرار_كوديكس` | `agentcoach.collect.iter_codex` | دالة |
| `اجينتكوتش_كوليكت_تورن` | `agentcoach.collect.Turn` | دالة |
| `اجينتكوتش_كوليكت_سيسيون` | `agentcoach.collect.Session` | دالة |
| `اجينتكوتش_كوليكت_سيسيون_إلى_قاموس` | `agentcoach.collect.Session.to_dict` | دالة |
| `اجينتكوتش_كوليكت_سيسيون_موديل_ميكس` | `agentcoach.collect.Session.model_mix` | دالة |
| `اجينتكوتش_كوليكت_كلاود_روت` | `agentcoach.collect.claude_root` | دالة |
| `اجينتكوتش_كوليكت_كوديكس_روت` | `agentcoach.collect.codex_root` | دالة |
| `اجينتكوتش_كوليكت_كوليكت` | `agentcoach.collect.collect` | دالة |
| `اجينتكوتش_كوليكت_نو_وتك` | `agentcoach.collect.now_utc` | دالة |
| `اجينتكوتش_هيوريستيكس_سكور_سيسيون` | `agentcoach.heuristics.score_session` | دالة |
| `اجينتكوتش_جودج_MAX_TURN_CHARS` | `agentcoach.judge.MAX_TURN_CHARS` | ثابت |
| `اجينتكوتش_جودج_MAX_سيسيون_CHARS` | `agentcoach.judge.MAX_SESSION_CHARS` | ثابت |
| `اجينتكوتش_رانك_BONUS_CAP` | `agentcoach.rank.BONUS_CAP` | ثابت |
| `اجينتكوتش_رانك_BONUS_FULL_AT` | `agentcoach.rank.BONUS_FULL_AT` | ثابت |
| `اجينتكوتش_رانك_MIN_كونفيرساتيونس` | `agentcoach.rank.MIN_CONVERSATIONS` | ثابت |
| `اجينتكوتش_رانك_ستشيما` | `agentcoach.rank.SCHEMA` | ثابت |
| `اجينتكوتش_رانك_نافذة_DAYS` | `agentcoach.rank.WINDOW_DAYS` | ثابت |
| `اجينتكوتش_ريبورت_تيمبلات` | `agentcoach.report.TEMPLATE` | ثابت |
| `اجينتكوتش_سيتوب_اوديت_FAIL` | `agentcoach.setup_audit.FAIL` | ثابت |
| `اجينتكوتش_سيتوب_اوديت_NA` | `agentcoach.setup_audit.NA` | ثابت |
| `اجينتكوتش_سيتوب_اوديت_PASS` | `agentcoach.setup_audit.PASS` | ثابت |
| `اجينتكوتش_سيتوب_اوديت_WARN` | `agentcoach.setup_audit.WARN` | ثابت |
| `اجينتكوتش_كارد_REPO_URL` | `agentcoach.card.REPO_URL` | ثابت |
