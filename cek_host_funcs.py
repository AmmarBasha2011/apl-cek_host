"""مولّد تلقائياً — مكتبة cek_host لـ APL.

مكتبة cek_host للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cek_host، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CEK_HOST_FUNCS = {
    "سيك_هوست_باوند_باوند_اسك": "cek_host.bound.BoundAsk",
    "سيك_هوست_ديجيست_ارجس_هاش": "cek_host.digest.args_hash",
    "سيك_هوست_ديجيست_سيك_1_هيكس": "cek_host.digest.cek1_hex",
    "سيك_هوست_ديجيست_كانون": "cek_host.digest.canon",
    "سيك_هوست_ديجيست_نتيجة_ديجيست": "cek_host.digest.result_digest",
    "سيك_هوست_روست_وراب_جد_سيك_بين": "cek_host.rust_wrap.find_cek_bin",
    "سيك_هوست_روست_وراب_روست_هوست_كيرنيل": "cek_host.rust_wrap.RustHostKernel",
    "سيك_هوست_روست_وراب_روست_هوست_كيرنيل_سوبميت_ينتينت": "cek_host.rust_wrap.RustHostKernel.submit_intent",
    "سيك_هوست_روست_وراب_روست_هوست_كيرنيل_مينت": "cek_host.rust_wrap.RustHostKernel.mint",
    "سيك_هوست_روست_وراب_هوست_جسون": "cek_host.rust_wrap.host_json",
    "سيك_هوست_ستروكتور_ستروكتور_خطأ": "cek_host.structure.StructureError",
    "سيك_هوست_ستروكتور_فاليدات_دومين_اسم": "cek_host.structure.validate_domain_name",
    "سيك_هوست_ستروكتور_فاليدات_زوج": "cek_host.structure.validate_pair",
    "سيك_هوست_ستروكتور_فاليدات_وب_اسم": "cek_host.structure.validate_op_name",
    "سيك_هوست_سكافولد_إنشاء_اب": "cek_host.scaffold.create_app",
    "سيك_هوست_كاب_ريساورك_من": "cek_host.cap.resource_of",
    "سيك_هوست_كاب_سكوب_الوس": "cek_host.cap.scope_allows",
    "سيك_هوست_كاب_كاب_خطأ": "cek_host.cap.CapError",
    "سيك_هوست_كاب_كاب_سيرفيك": "cek_host.cap.CapService",
    "سيك_هوست_كاب_كاب_سيرفيك_اتينوات": "cek_host.cap.CapService.attenuate",
    "سيك_هوست_كاب_كاب_سيرفيك_ديكود": "cek_host.cap.CapService.decode",
    "سيك_هوست_كاب_كاب_سيرفيك_فيريفي": "cek_host.cap.CapService.verify",
    "سيك_هوست_كاب_كاب_سيرفيك_كوميت_ونك": "cek_host.cap.CapService.commit_once",
    "سيك_هوست_كاب_كاب_سيرفيك_مينت": "cek_host.cap.CapService.mint",
    "سيك_هوست_كاب_كاب_سيرفيك_نو_فن": "cek_host.cap.CapService.now_fn",
    "سيك_هوست_كاتالوج_اسم_هل_توكين": "cek_host.catalog.name_is_token",
    "سيك_هوست_كاتالوج_افتراضي_ستامب_أزواج": "cek_host.catalog.default_stamp_pairs",
    "سيك_هوست_كاتالوج_باك_من": "cek_host.catalog.pack_of",
    "سيك_هوست_كاتالوج_باك_من_زوج": "cek_host.catalog.pack_of_pair",
    "سيك_هوست_كاتالوج_باك_هل_سكوبيد": "cek_host.catalog.pack_is_scoped",
    "سيك_هوست_كاتالوج_بروجيكت": "cek_host.catalog.project",
    "سيك_هوست_كاتالوج_بروجيكت_وير": "cek_host.catalog.project_wire",
    "سيك_هوست_كاتالوج_زوج_فروم_فق": "cek_host.catalog.pair_from_fq",
    "سيك_هوست_كاتالوج_فق_من": "cek_host.catalog.fq_of",
    "سيك_هوست_كاتالوج_نمط_جلب_كاتالوج_نمط": "cek_host.catalog_mode.get_catalog_mode",
    "سيك_هوست_كاتالوج_نمط_هل_صارم": "cek_host.catalog_mode.is_strict",
    "سيك_هوست_كاتالوج_نورماليز_ستامب": "cek_host.catalog.normalize_stamp",
    "سيك_هوست_كاتالوج_هل_باسيلين": "cek_host.catalog.is_baseline",
    "سيك_هوست_كاتالوج_هل_دومين_زوج": "cek_host.catalog.is_domain_pair",
    "سيك_هوست_كاتالوج_ونديكلاريد_زوج": "cek_host.catalog.UndeclaredPair",
    "سيك_هوست_كاتالوج_ين_ستامب": "cek_host.catalog.in_stamp",
    "سيك_هوست_كاتالوج_ين_سيسيون": "cek_host.catalog.in_session",
    "سيك_هوست_كاتالوج_ين_كاتالوج": "cek_host.catalog.in_catalog",
    "سيك_هوست_كلي_ديبريكاتيد_مين": "cek_host.cli.deprecated_main",
    "سيك_هوست_كلي_مين": "cek_host.cli.main",
    "سيك_هوست_لينيج_اعكس_اكتيفيتي": "cek_host.lineage.reverse_activity",
    "سيك_هوست_لينيج_اعكس_اوتكوم": "cek_host.lineage.ReverseOutcome",
    "سيك_هوست_لينيج_اعكس_اوتكوم_إلى_قاموس": "cek_host.lineage.ReverseOutcome.to_dict",
    "سيك_هوست_لينيج_اعكس_كلاس_فور": "cek_host.lineage.reverse_class_for",
    "سيك_هوست_لينيج_لينيج_باكيند": "cek_host.lineage.LineageBackend",
    "سيك_هوست_لينيج_لينيج_باكيند_انوتات_لانديد_لاتيست": "cek_host.lineage.LineageBackend.annotate_landed_latest",
    "سيك_هوست_لينيج_لينيج_باكيند_فور_اكتيفيتي": "cek_host.lineage.LineageBackend.for_activity",
    "سيك_هوست_لينيج_لينيج_باكيند_كوميت": "cek_host.lineage.LineageBackend.commit",
    "سيك_هوست_لينيج_لينيج_باكيند_لابيل": "cek_host.lineage.LineageBackend.label",
    "سيك_هوست_لينيج_لينيج_باكيند_مارك_ينديد": "cek_host.lineage.LineageBackend.mark_ended",
    "سيك_هوست_لينيج_لينيج_باكيند_هل_ينديد": "cek_host.lineage.LineageBackend.is_ended",
    "سيك_هوست_لينيج_لينيج_خطأ": "cek_host.lineage.LineageError",
    "سيك_هوست_لينيج_ملف_لينيج_باكيند": "cek_host.lineage.FileLineageBackend",
    "سيك_هوست_لينيج_ملف_لينيج_باكيند_أسقط": "cek_host.lineage.FileLineageBackend.drop",
    "سيك_هوست_لينيج_ملف_لينيج_باكيند_انوتات_لانديد_لاتيست": "cek_host.lineage.FileLineageBackend.annotate_landed_latest",
    "سيك_هوست_لينيج_ملف_لينيج_باكيند_فور_اكتيفيتي": "cek_host.lineage.FileLineageBackend.for_activity",
    "سيك_هوست_لينيج_ملف_لينيج_باكيند_كوميت": "cek_host.lineage.FileLineageBackend.commit",
    "سيك_هوست_لينيج_ملف_لينيج_باكيند_لابيل": "cek_host.lineage.FileLineageBackend.label",
    "سيك_هوست_لينيج_ملف_لينيج_باكيند_مارك_ينديد": "cek_host.lineage.FileLineageBackend.mark_ended",
    "سيك_هوست_لينيج_ملف_لينيج_باكيند_هل_ينديد": "cek_host.lineage.FileLineageBackend.is_ended",
    "سيك_هوست_لينيج_ميموري_لينيج_باكيند": "cek_host.lineage.MemoryLineageBackend",
    "سيك_هوست_لينيج_ميموري_لينيج_باكيند_أسقط": "cek_host.lineage.MemoryLineageBackend.drop",
    "سيك_هوست_لينيج_ميموري_لينيج_باكيند_انوتات_لانديد_لاتيست": "cek_host.lineage.MemoryLineageBackend.annotate_landed_latest",
    "سيك_هوست_لينيج_ميموري_لينيج_باكيند_فور_اكتيفيتي": "cek_host.lineage.MemoryLineageBackend.for_activity",
    "سيك_هوست_لينيج_ميموري_لينيج_باكيند_كوميت": "cek_host.lineage.MemoryLineageBackend.commit",
    "سيك_هوست_لينيج_ميموري_لينيج_باكيند_لابيل": "cek_host.lineage.MemoryLineageBackend.label",
    "سيك_هوست_لينيج_ميموري_لينيج_باكيند_مارك_دون": "cek_host.lineage.MemoryLineageBackend.mark_down",
    "سيك_هوست_لينيج_ميموري_لينيج_باكيند_مارك_ينديد": "cek_host.lineage.MemoryLineageBackend.mark_ended",
    "سيك_هوست_لينيج_ميموري_لينيج_باكيند_هل_ينديد": "cek_host.lineage.MemoryLineageBackend.is_ended",
    "سيك_هوست_لينيج_ينفيرس_وبس": "cek_host.lineage.inverse_ops",
    "سيك_هوست_هوست_بروجيكت_بروجيكت_اكتيون": "cek_host.host_project.project_action",
    "سيك_هوست_هوست_بروجيكت_ريسولف_وبس": "cek_host.host_project.resolve_ops",
    "سيك_هوست_هوست_فيريفي_تشيك_جينيراتيون": "cek_host.host_verify.check_generation",
    "سيك_هوست_هوست_فيريفي_تشيك_يد_25519": "cek_host.host_verify.check_ed25519",
    "سيك_هوست_هوست_كيرنيل_نتيجة": "cek_host.host.KernelResult",
    "سيك_هوست_هوست_كيرنيل_نتيجة_إلى_قاموس": "cek_host.host.KernelResult.to_dict",
    "سيك_هوست_هوست_كيرنيل_نتيجة_يكسبلين": "cek_host.host.KernelResult.explain",
    "سيك_هوست_هوست_هوست": "cek_host.host.Host",
    "سيك_هوست_هوست_هوست_اتينوات": "cek_host.host.Host.attenuate",
    "سيك_هوست_هوست_هوست_اسينك_تشيك": "cek_host.host.Host.async_check",
    "سيك_هوست_هوست_هوست_اسينك_سوبميت": "cek_host.host.Host.async_submit",
    "سيك_هوست_هوست_هوست_اسينك_سوبميت_وبس": "cek_host.host.Host.async_submit_ops",
    "سيك_هوست_هوست_هوست_برود": "cek_host.host.Host.prod",
    "سيك_هوست_هوست_هوست_تشيك": "cek_host.host.Host.check",
    "سيك_هوست_هوست_هوست_دوكتور": "cek_host.host.Host.doctor",
    "سيك_هوست_هوست_هوست_ديف": "cek_host.host.Host.dev",
    "سيك_هوست_هوست_هوست_ريبورت_ريسيبت": "cek_host.host.Host.report_receipt",
    "سيك_هوست_هوست_هوست_سوبميت": "cek_host.host.Host.submit",
    "سيك_هوست_هوست_هوست_سوبميت_وبس": "cek_host.host.Host.submit_ops",
    "سيك_هوست_هوست_هوست_لينيج_لابيل": "cek_host.host.Host.lineage_label",
    "سيك_هوست_هوست_هوست_مينت": "cek_host.host.Host.mint",
    "سيك_هوست_هوست_هوست_نهاية_اكتيفيتي": "cek_host.host.Host.end_activity",
    "سيك_هوست_هوست_هوست_ونك_لابيل": "cek_host.host.Host.once_label",
    "سيك_هوست_هوست_هوست_يديم_لابيل": "cek_host.host.Host.idem_label",
    "سيك_هوست_هوست_هوست_يكسبلين": "cek_host.host.Host.explain",
    "سيك_هوست_ونك_ستور_دون": "cek_host.once.StoreDown",
    "سيك_هوست_ونك_ملف_ونك_باكيند": "cek_host.once.FileOnceBackend",
    "سيك_هوست_ونك_ملف_ونك_باكيند_كوميت": "cek_host.once.FileOnceBackend.commit",
    "سيك_هوست_ونك_ملف_ونك_باكيند_لابيل": "cek_host.once.FileOnceBackend.label",
    "سيك_هوست_ونك_ملف_ونك_باكيند_ينسور_افيلابل": "cek_host.once.FileOnceBackend.ensure_available",
    "سيك_هوست_ونك_ميموري_ونك_باكيند": "cek_host.once.MemoryOnceBackend",
    "سيك_هوست_ونك_ميموري_ونك_باكيند_كوميت": "cek_host.once.MemoryOnceBackend.commit",
    "سيك_هوست_ونك_ميموري_ونك_باكيند_لابيل": "cek_host.once.MemoryOnceBackend.label",
    "سيك_هوست_ونك_ميموري_ونك_باكيند_مارك_دون": "cek_host.once.MemoryOnceBackend.mark_down",
    "سيك_هوست_ونك_ميموري_ونك_باكيند_ينسور_افيلابل": "cek_host.once.MemoryOnceBackend.ensure_available",
    "سيك_هوست_ونك_ونك_باكيند": "cek_host.once.OnceBackend",
    "سيك_هوست_ونك_ونك_باكيند_كوميت": "cek_host.once.OnceBackend.commit",
    "سيك_هوست_ونك_ونك_باكيند_لابيل": "cek_host.once.OnceBackend.label",
    "سيك_هوست_ونك_ونك_باكيند_ينسور_افيلابل": "cek_host.once.OnceBackend.ensure_available",
    "سيك_هوست_ونك_ونك_وسيد": "cek_host.once.OnceUsed",
    "سيك_هوست_يد_25519_بوبليك_مفتاح": "cek_host.ed25519.public_key",
    "سيك_هوست_يد_25519_سيجن": "cek_host.ed25519.sign",
    "سيك_هوست_يد_25519_فيريفي": "cek_host.ed25519.verify",
    "سيك_هوست_يديم_ديجيست_من_وك": "cek_host.idem.digest_of_ok",
    "سيك_هوست_يديم_ملف_يديم_باكيند": "cek_host.idem.FileIdemBackend",
    "سيك_هوست_يديم_ملف_يديم_باكيند_بوت_ور_تشيك": "cek_host.idem.FileIdemBackend.put_or_check",
    "سيك_هوست_يديم_ملف_يديم_باكيند_جلب": "cek_host.idem.FileIdemBackend.get",
    "سيك_هوست_يديم_ملف_يديم_باكيند_فورجيت": "cek_host.idem.FileIdemBackend.forget",
    "سيك_هوست_يديم_ملف_يديم_باكيند_لابيل": "cek_host.idem.FileIdemBackend.label",
    "سيك_هوست_يديم_ميموري_يديم_باكيند": "cek_host.idem.MemoryIdemBackend",
    "سيك_هوست_يديم_ميموري_يديم_باكيند_بوت_ور_تشيك": "cek_host.idem.MemoryIdemBackend.put_or_check",
    "سيك_هوست_يديم_ميموري_يديم_باكيند_جلب": "cek_host.idem.MemoryIdemBackend.get",
    "سيك_هوست_يديم_ميموري_يديم_باكيند_فورجيت": "cek_host.idem.MemoryIdemBackend.forget",
    "سيك_هوست_يديم_ميموري_يديم_باكيند_لابيل": "cek_host.idem.MemoryIdemBackend.label",
    "سيك_هوست_يديم_ميموري_يديم_باكيند_مارك_دون": "cek_host.idem.MemoryIdemBackend.mark_down",
    "سيك_هوست_يديم_يديم_باكيند": "cek_host.idem.IdemBackend",
    "سيك_هوست_يديم_يديم_باكيند_بوت_ور_تشيك": "cek_host.idem.IdemBackend.put_or_check",
    "سيك_هوست_يديم_يديم_باكيند_جلب": "cek_host.idem.IdemBackend.get",
    "سيك_هوست_يديم_يديم_باكيند_لابيل": "cek_host.idem.IdemBackend.label",
    "سيك_هوست_يديم_يديم_كونفليكت": "cek_host.idem.IdemConflict",
}

CEK_HOST_CONSTS = {
    "سيك_هوست_DEV_سيكريت": "cek_host.DEV_SECRET",
    "سيك_هوست_LAW_جينيراتيون": "cek_host.LAW_GENERATION",
    "سيك_هوست_MIN_سيكريت_LEN": "cek_host.MIN_SECRET_LEN",
    "سيك_هوست_ديجيست_ديجيست_ALG": "cek_host.digest.DIGEST_ALG",
    "سيك_هوست_ستروكتور_MAX_NS_DOTS": "cek_host.structure.MAX_NS_DOTS",
    "سيك_هوست_سكافولد_APP_PY": "cek_host.scaffold.APP_PY",
    "سيك_هوست_سكافولد_ريدم": "cek_host.scaffold.README",
    "سيك_هوست_لينيج_NON_ريفيرسيبل": "cek_host.lineage.NON_REVERSIBLE",
    "سيك_هوست_لينيج_ينفيرس": "cek_host.lineage.INVERSE",
    "سيك_هوست_هوست_DEV_سيكريت": "cek_host.host.DEV_SECRET",
    "سيك_هوست_هوست_LAW_جينيراتيون": "cek_host.host.LAW_GENERATION",
    "سيك_هوست_هوست_MIN_سيكريت_LEN": "cek_host.host.MIN_SECRET_LEN",
}

IMPORT_MODULES = ['cek_host', 'cek_host.bound', 'cek_host.cap', 'cek_host.catalog', 'cek_host.catalog_mode', 'cek_host.cli', 'cek_host.digest', 'cek_host.doctor', 'cek_host.ed25519', 'cek_host.explain', 'cek_host.host', 'cek_host.host_project', 'cek_host.host_verify', 'cek_host.idem', 'cek_host.lineage', 'cek_host.once', 'cek_host.rust_wrap', 'cek_host.scaffold', 'cek_host.structure']
IMPORT_CHECK = r"(?<![\w.])(?:cek_host)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CEK_HOST_HELP = [
    "# cek_host - مكتبة cek_host للغة APL",
]

_CEK_HOST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cek_host_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CEK_HOST_CONSTS:
        return CEK_HOST_CONSTS[word]
    if word in CEK_HOST_FUNCS:
        return CEK_HOST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CEK_HOST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CEK_HOST_TOKEN.sub(_cek_host_replace, text)
