"""مولّد تلقائياً — مكتبة nanoarrow لـ APL.

مكتبة nanoarrow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nanoarrow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NANOARROW_FUNCS = {
    "نانورو_اري_تدفق_اري_تدفق": "nanoarrow.array_stream.ArrayStream",
    "نانورو_اري_تدفق_اري_تدفق_أغلق": "nanoarrow.array_stream.ArrayStream.close",
    "نانورو_اري_تدفق_اري_تدفق_اقرأ_التالي": "nanoarrow.array_stream.ArrayStream.read_next",
    "نانورو_اري_تدفق_اري_تدفق_اقرأ_كل": "nanoarrow.array_stream.ArrayStream.read_all",
    "نانورو_اري_تدفق_اري_تدفق_تكرار_بي": "nanoarrow.array_stream.ArrayStream.iter_py",
    "نانورو_اري_تدفق_اري_تدفق_تكرار_تشونكس": "nanoarrow.array_stream.ArrayStream.iter_chunks",
    "نانورو_اري_تدفق_اري_تدفق_تكرار_توبليس": "nanoarrow.array_stream.ArrayStream.iter_tuples",
    "نانورو_اري_تدفق_اري_تدفق_ستشيما": "nanoarrow.array_stream.ArrayStream.schema",
    "نانورو_اري_تدفق_اري_تدفق_فروم_ريدابل": "nanoarrow.array_stream.ArrayStream.from_readable",
    "نانورو_اري_تدفق_اري_تدفق_فروم_مسار": "nanoarrow.array_stream.ArrayStream.from_path",
    "نانورو_اري_تدفق_اري_تدفق_فروم_ورل": "nanoarrow.array_stream.ArrayStream.from_url",
    "نانورو_ديفيك_ريسولف": "nanoarrow.device.resolve",
    "نانورو_ديفيك_ك_ديفيك_اري": "nanoarrow.device.c_device_array",
    "نانورو_ديفيك_كبو": "nanoarrow.device.cpu",
    "نانورو_فيسيتور_إلى_بولين_بوفير_كونفيرتير": "nanoarrow.visitor.ToBooleanBufferConverter",
    "نانورو_فيسيتور_إلى_بولين_بوفير_كونفيرتير_بداية": "nanoarrow.visitor.ToBooleanBufferConverter.begin",
    "نانورو_فيسيتور_إلى_بولين_بوفير_كونفيرتير_فيسيت_مقطع_عرض": "nanoarrow.visitor.ToBooleanBufferConverter.visit_chunk_view",
    "نانورو_فيسيتور_إلى_بولين_بوفير_كونفيرتير_فينيش": "nanoarrow.visitor.ToBooleanBufferConverter.finish",
    "نانورو_فيسيتور_إلى_بي_بوفير_كونفيرتير": "nanoarrow.visitor.ToPyBufferConverter",
    "نانورو_فيسيتور_إلى_بي_بوفير_كونفيرتير_بداية": "nanoarrow.visitor.ToPyBufferConverter.begin",
    "نانورو_فيسيتور_إلى_بي_بوفير_كونفيرتير_فيسيت_مقطع_عرض": "nanoarrow.visitor.ToPyBufferConverter.visit_chunk_view",
    "نانورو_فيسيتور_إلى_بي_بوفير_كونفيرتير_فينيش": "nanoarrow.visitor.ToPyBufferConverter.finish",
    "نانورو_فيسيتور_إلى_بي_تسلسل_كونفيرتير": "nanoarrow.visitor.ToPySequenceConverter",
    "نانورو_فيسيتور_إلى_بي_تسلسل_كونفيرتير_بداية": "nanoarrow.visitor.ToPySequenceConverter.begin",
    "نانورو_فيسيتور_إلى_بي_تسلسل_كونفيرتير_فيسيت_مقطع_عرض": "nanoarrow.visitor.ToPySequenceConverter.visit_chunk_view",
    "نانورو_فيسيتور_إلى_بي_تسلسل_كونفيرتير_فينيش": "nanoarrow.visitor.ToPySequenceConverter.finish",
    "نانورو_فيسيتور_إلى_بي_قائمة_كونفيرتير": "nanoarrow.visitor.ToPyListConverter",
    "نانورو_فيسيتور_إلى_بي_قائمة_كونفيرتير_بداية": "nanoarrow.visitor.ToPyListConverter.begin",
    "نانورو_فيسيتور_إلى_بي_قائمة_كونفيرتير_فيسيت_مقطع_عرض": "nanoarrow.visitor.ToPyListConverter.visit_chunk_view",
    "نانورو_فيسيتور_إلى_بي_قائمة_كونفيرتير_فينيش": "nanoarrow.visitor.ToPyListConverter.finish",
    "نانورو_فيسيتور_إلى_كولومنس_بيسيكوينك_كونفيرتير": "nanoarrow.visitor.ToColumnsPysequenceConverter",
    "نانورو_فيسيتور_إلى_كولومنس_بيسيكوينك_كونفيرتير_بداية": "nanoarrow.visitor.ToColumnsPysequenceConverter.begin",
    "نانورو_فيسيتور_إلى_كولومنس_بيسيكوينك_كونفيرتير_فيسيت_مقطع_عرض": "nanoarrow.visitor.ToColumnsPysequenceConverter.visit_chunk_view",
    "نانورو_فيسيتور_إلى_كولومنس_بيسيكوينك_كونفيرتير_فينيش": "nanoarrow.visitor.ToColumnsPysequenceConverter.finish",
    "نانورو_فيسيتور_إلى_نولابل_تسلسل_كونفيرتير": "nanoarrow.visitor.ToNullableSequenceConverter",
    "نانورو_فيسيتور_إلى_نولابل_تسلسل_كونفيرتير_بداية": "nanoarrow.visitor.ToNullableSequenceConverter.begin",
    "نانورو_فيسيتور_إلى_نولابل_تسلسل_كونفيرتير_فيسيت_مقطع_عرض": "nanoarrow.visitor.ToNullableSequenceConverter.visit_chunk_view",
    "نانورو_فيسيتور_إلى_نولابل_تسلسل_كونفيرتير_فينيش": "nanoarrow.visitor.ToNullableSequenceConverter.finish",
    "نانورو_فيسيتور_اري_عرض_فيسيتابل": "nanoarrow.visitor.ArrayViewVisitable",
    "نانورو_فيسيتور_اري_عرض_فيسيتابل_إلى_بيسيكوينك": "nanoarrow.visitor.ArrayViewVisitable.to_pysequence",
    "نانورو_فيسيتور_اري_عرض_فيسيتابل_إلى_بيليست": "nanoarrow.visitor.ArrayViewVisitable.to_pylist",
    "نانورو_فيسيتور_اري_عرض_فيسيتابل_إلى_كولومنس_بيسيكوينك": "nanoarrow.visitor.ArrayViewVisitable.to_columns_pysequence",
    "نانورو_فيسيتور_اري_عرض_فيسيتور": "nanoarrow.visitor.ArrayViewVisitor",
    "نانورو_فيسيتور_اري_عرض_فيسيتور_بداية": "nanoarrow.visitor.ArrayViewVisitor.begin",
    "نانورو_فيسيتور_اري_عرض_فيسيتور_فيسيت": "nanoarrow.visitor.ArrayViewVisitor.visit",
    "نانورو_فيسيتور_اري_عرض_فيسيتور_فيسيت_مقطع_عرض": "nanoarrow.visitor.ArrayViewVisitor.visit_chunk_view",
    "نانورو_فيسيتور_اري_عرض_فيسيتور_فينيش": "nanoarrow.visitor.ArrayViewVisitor.finish",
    "نانورو_فيسيتور_نولس_اس_سينتينيل": "nanoarrow.visitor.nulls_as_sentinel",
    "نانورو_فيسيتور_نولس_سيبارات": "nanoarrow.visitor.nulls_separate",
    "نانورو_فيسيتور_نولس_فوربيد": "nanoarrow.visitor.nulls_forbid",
    "نانورو_مكرر_اري_عرض_أساس_مكرر": "nanoarrow.iterator.ArrayViewBaseIterator",
    "نانورو_مكرر_اري_عرض_أساس_مكرر_ستشيما": "nanoarrow.iterator.ArrayViewBaseIterator.schema",
    "نانورو_مكرر_بي_مكرر": "nanoarrow.iterator.PyIterator",
    "نانورو_مكرر_بي_مكرر_جلب_مكرر": "nanoarrow.iterator.PyIterator.get_iterator",
    "نانورو_مكرر_تكرار_اري_عروض": "nanoarrow.iterator.iter_array_views",
    "نانورو_مكرر_تكرار_بي": "nanoarrow.iterator.iter_py",
    "نانورو_مكرر_تكرار_توبليس": "nanoarrow.iterator.iter_tuples",
    "نانورو_مكرر_رو_صف_مكرر": "nanoarrow.iterator.RowTupleIterator",
    "نانورو_مكرر_لوسي_كونفيرسيون_وارنينج": "nanoarrow.iterator.LossyConversionWarning",
    "نانورو_مكرر_ونريجيستيريد_يكستينسيون_وارنينج": "nanoarrow.iterator.UnregisteredExtensionWarning",
    "نانورو_مكرر_ينفاليد_اري_وارنينج": "nanoarrow.iterator.InvalidArrayWarning",
    "نانورو_يبك_تدفق_وريتير": "nanoarrow.ipc.StreamWriter",
    "نانورو_يبك_تدفق_وريتير_أغلق": "nanoarrow.ipc.StreamWriter.close",
    "نانورو_يبك_تدفق_وريتير_اكتب_اري": "nanoarrow.ipc.StreamWriter.write_array",
    "نانورو_يبك_تدفق_وريتير_اكتب_تدفق": "nanoarrow.ipc.StreamWriter.write_stream",
    "نانورو_يبك_تدفق_وريتير_ريليس": "nanoarrow.ipc.StreamWriter.release",
    "نانورو_يبك_تدفق_وريتير_سيرياليز_تدفق": "nanoarrow.ipc.StreamWriter.serialize_stream",
    "نانورو_يبك_تدفق_وريتير_فروم_مسار": "nanoarrow.ipc.StreamWriter.from_path",
    "نانورو_يبك_تدفق_وريتير_فروم_وريتابل": "nanoarrow.ipc.StreamWriter.from_writable",
    "نانورو_يبك_ينبوت_تدفق": "nanoarrow.ipc.InputStream",
    "نانورو_يبك_ينبوت_تدفق_فروم_ريدابل": "nanoarrow.ipc.InputStream.from_readable",
    "نانورو_يبك_ينبوت_تدفق_فروم_مسار": "nanoarrow.ipc.InputStream.from_path",
    "نانورو_يبك_ينبوت_تدفق_فروم_ورل": "nanoarrow.ipc.InputStream.from_url",
    "نانورو_يبك_ينبوت_تدفق_يكسامبل": "nanoarrow.ipc.InputStream.example",
    "نانورو_يبك_ينبوت_تدفق_يكسامبل_بايتات": "nanoarrow.ipc.InputStream.example_bytes",
    "نانورو_يكستينسيون_ريجيستير": "nanoarrow.extension.register",
    "نانورو_يكستينسيون_ريجيستير_يكستينسيون": "nanoarrow.extension.register_extension",
    "نانورو_يكستينسيون_ريسولف_يكستينسيون": "nanoarrow.extension.resolve_extension",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8": "nanoarrow.extension_canonical.bool8",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8_تسلسل_كونفيرتير": "nanoarrow.extension_canonical.Bool8SequenceConverter",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون": "nanoarrow.extension_canonical.Bool8Extension",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_بارامس": "nanoarrow.extension_canonical.Bool8Extension.get_params",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_بوفير_ابيندير": "nanoarrow.extension_canonical.Bool8Extension.get_buffer_appender",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_بيتير": "nanoarrow.extension_canonical.Bool8Extension.get_pyiter",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_تسلسل_ابيندير": "nanoarrow.extension_canonical.Bool8Extension.get_sequence_appender",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_تسلسل_كونفيرتير": "nanoarrow.extension_canonical.Bool8Extension.get_sequence_converter",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_ستشيما": "nanoarrow.extension_canonical.Bool8Extension.get_schema",
    "نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_يتيرابل_ابيندير": "nanoarrow.extension_canonical.Bool8Extension.get_iterable_appender",
    "نانورو_يكستينسيون_ونريجيستير_يكستينسيون": "nanoarrow.extension.unregister_extension",
    "نانورو_يكستينسيون_يكستينسيون": "nanoarrow.extension.Extension",
    "نانورو_يكستينسيون_يكستينسيون_جلب_بارامس": "nanoarrow.extension.Extension.get_params",
    "نانورو_يكستينسيون_يكستينسيون_جلب_بوفير_ابيندير": "nanoarrow.extension.Extension.get_buffer_appender",
    "نانورو_يكستينسيون_يكستينسيون_جلب_بيتير": "nanoarrow.extension.Extension.get_pyiter",
    "نانورو_يكستينسيون_يكستينسيون_جلب_تسلسل_كونفيرتير": "nanoarrow.extension.Extension.get_sequence_converter",
    "نانورو_يكستينسيون_يكستينسيون_جلب_ستشيما": "nanoarrow.extension.Extension.get_schema",
    "نانورو_يكستينسيون_يكستينسيون_جلب_يتيرابل_ابيندير": "nanoarrow.extension.Extension.get_iterable_appender",
}

NANOARROW_CONSTS = {
}

IMPORT_MODULES = ['nanoarrow', 'nanoarrow.array', 'nanoarrow.array_stream', 'nanoarrow.c_array', 'nanoarrow.c_array_stream', 'nanoarrow.c_buffer', 'nanoarrow.c_schema', 'nanoarrow.device', 'nanoarrow.extension', 'nanoarrow.extension_canonical', 'nanoarrow.ipc', 'nanoarrow.iterator', 'nanoarrow.schema', 'nanoarrow.visitor']
IMPORT_CHECK = r"(?<![\w.])(?:nanoarrow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NANOARROW_HELP = [
    "# nanoarrow - مكتبة nanoarrow للغة APL",
]

_NANOARROW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nanoarrow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NANOARROW_CONSTS:
        return NANOARROW_CONSTS[word]
    if word in NANOARROW_FUNCS:
        return NANOARROW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NANOARROW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NANOARROW_TOKEN.sub(_nanoarrow_replace, text)
