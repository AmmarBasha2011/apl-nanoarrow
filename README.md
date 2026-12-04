# مكتبة nanoarrow للغة APL

مكتبة nanoarrow للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nanoarrow`.

## التثبيت

```
عمار مكتبة تحميل nanoarrow
```

أو من داخل مشروعك:

```apl
استورد nanoarrow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nanoarrow`، فلازم تكون متسطبة:

```
pip install nanoarrow
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 96، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نانورو_اري_تدفق_اري_تدفق` | `nanoarrow.array_stream.ArrayStream` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_أغلق` | `nanoarrow.array_stream.ArrayStream.close` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_اقرأ_التالي` | `nanoarrow.array_stream.ArrayStream.read_next` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_اقرأ_كل` | `nanoarrow.array_stream.ArrayStream.read_all` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_تكرار_بي` | `nanoarrow.array_stream.ArrayStream.iter_py` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_تكرار_تشونكس` | `nanoarrow.array_stream.ArrayStream.iter_chunks` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_تكرار_توبليس` | `nanoarrow.array_stream.ArrayStream.iter_tuples` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_ستشيما` | `nanoarrow.array_stream.ArrayStream.schema` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_فروم_ريدابل` | `nanoarrow.array_stream.ArrayStream.from_readable` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_فروم_مسار` | `nanoarrow.array_stream.ArrayStream.from_path` | دالة |
| `نانورو_اري_تدفق_اري_تدفق_فروم_ورل` | `nanoarrow.array_stream.ArrayStream.from_url` | دالة |
| `نانورو_ديفيك_ريسولف` | `nanoarrow.device.resolve` | دالة |
| `نانورو_ديفيك_ك_ديفيك_اري` | `nanoarrow.device.c_device_array` | دالة |
| `نانورو_ديفيك_كبو` | `nanoarrow.device.cpu` | دالة |
| `نانورو_فيسيتور_إلى_بولين_بوفير_كونفيرتير` | `nanoarrow.visitor.ToBooleanBufferConverter` | دالة |
| `نانورو_فيسيتور_إلى_بولين_بوفير_كونفيرتير_بداية` | `nanoarrow.visitor.ToBooleanBufferConverter.begin` | دالة |
| `نانورو_فيسيتور_إلى_بولين_بوفير_كونفيرتير_فيسيت_مقطع_عرض` | `nanoarrow.visitor.ToBooleanBufferConverter.visit_chunk_view` | دالة |
| `نانورو_فيسيتور_إلى_بولين_بوفير_كونفيرتير_فينيش` | `nanoarrow.visitor.ToBooleanBufferConverter.finish` | دالة |
| `نانورو_فيسيتور_إلى_بي_بوفير_كونفيرتير` | `nanoarrow.visitor.ToPyBufferConverter` | دالة |
| `نانورو_فيسيتور_إلى_بي_بوفير_كونفيرتير_بداية` | `nanoarrow.visitor.ToPyBufferConverter.begin` | دالة |
| `نانورو_فيسيتور_إلى_بي_بوفير_كونفيرتير_فيسيت_مقطع_عرض` | `nanoarrow.visitor.ToPyBufferConverter.visit_chunk_view` | دالة |
| `نانورو_فيسيتور_إلى_بي_بوفير_كونفيرتير_فينيش` | `nanoarrow.visitor.ToPyBufferConverter.finish` | دالة |
| `نانورو_فيسيتور_إلى_بي_تسلسل_كونفيرتير` | `nanoarrow.visitor.ToPySequenceConverter` | دالة |
| `نانورو_فيسيتور_إلى_بي_تسلسل_كونفيرتير_بداية` | `nanoarrow.visitor.ToPySequenceConverter.begin` | دالة |
| `نانورو_فيسيتور_إلى_بي_تسلسل_كونفيرتير_فيسيت_مقطع_عرض` | `nanoarrow.visitor.ToPySequenceConverter.visit_chunk_view` | دالة |
| `نانورو_فيسيتور_إلى_بي_تسلسل_كونفيرتير_فينيش` | `nanoarrow.visitor.ToPySequenceConverter.finish` | دالة |
| `نانورو_فيسيتور_إلى_بي_قائمة_كونفيرتير` | `nanoarrow.visitor.ToPyListConverter` | دالة |
| `نانورو_فيسيتور_إلى_بي_قائمة_كونفيرتير_بداية` | `nanoarrow.visitor.ToPyListConverter.begin` | دالة |
| `نانورو_فيسيتور_إلى_بي_قائمة_كونفيرتير_فيسيت_مقطع_عرض` | `nanoarrow.visitor.ToPyListConverter.visit_chunk_view` | دالة |
| `نانورو_فيسيتور_إلى_بي_قائمة_كونفيرتير_فينيش` | `nanoarrow.visitor.ToPyListConverter.finish` | دالة |
| `نانورو_فيسيتور_إلى_كولومنس_بيسيكوينك_كونفيرتير` | `nanoarrow.visitor.ToColumnsPysequenceConverter` | دالة |
| `نانورو_فيسيتور_إلى_كولومنس_بيسيكوينك_كونفيرتير_بداية` | `nanoarrow.visitor.ToColumnsPysequenceConverter.begin` | دالة |
| `نانورو_فيسيتور_إلى_كولومنس_بيسيكوينك_كونفيرتير_فيسيت_مقطع_عرض` | `nanoarrow.visitor.ToColumnsPysequenceConverter.visit_chunk_view` | دالة |
| `نانورو_فيسيتور_إلى_كولومنس_بيسيكوينك_كونفيرتير_فينيش` | `nanoarrow.visitor.ToColumnsPysequenceConverter.finish` | دالة |
| `نانورو_فيسيتور_إلى_نولابل_تسلسل_كونفيرتير` | `nanoarrow.visitor.ToNullableSequenceConverter` | دالة |
| `نانورو_فيسيتور_إلى_نولابل_تسلسل_كونفيرتير_بداية` | `nanoarrow.visitor.ToNullableSequenceConverter.begin` | دالة |
| `نانورو_فيسيتور_إلى_نولابل_تسلسل_كونفيرتير_فيسيت_مقطع_عرض` | `nanoarrow.visitor.ToNullableSequenceConverter.visit_chunk_view` | دالة |
| `نانورو_فيسيتور_إلى_نولابل_تسلسل_كونفيرتير_فينيش` | `nanoarrow.visitor.ToNullableSequenceConverter.finish` | دالة |
| `نانورو_فيسيتور_اري_عرض_فيسيتابل` | `nanoarrow.visitor.ArrayViewVisitable` | دالة |
| `نانورو_فيسيتور_اري_عرض_فيسيتابل_إلى_بيسيكوينك` | `nanoarrow.visitor.ArrayViewVisitable.to_pysequence` | دالة |
| `نانورو_فيسيتور_اري_عرض_فيسيتابل_إلى_بيليست` | `nanoarrow.visitor.ArrayViewVisitable.to_pylist` | دالة |
| `نانورو_فيسيتور_اري_عرض_فيسيتابل_إلى_كولومنس_بيسيكوينك` | `nanoarrow.visitor.ArrayViewVisitable.to_columns_pysequence` | دالة |
| `نانورو_فيسيتور_اري_عرض_فيسيتور` | `nanoarrow.visitor.ArrayViewVisitor` | دالة |
| `نانورو_فيسيتور_اري_عرض_فيسيتور_بداية` | `nanoarrow.visitor.ArrayViewVisitor.begin` | دالة |
| `نانورو_فيسيتور_اري_عرض_فيسيتور_فيسيت` | `nanoarrow.visitor.ArrayViewVisitor.visit` | دالة |
| `نانورو_فيسيتور_اري_عرض_فيسيتور_فيسيت_مقطع_عرض` | `nanoarrow.visitor.ArrayViewVisitor.visit_chunk_view` | دالة |
| `نانورو_فيسيتور_اري_عرض_فيسيتور_فينيش` | `nanoarrow.visitor.ArrayViewVisitor.finish` | دالة |
| `نانورو_فيسيتور_نولس_اس_سينتينيل` | `nanoarrow.visitor.nulls_as_sentinel` | دالة |
| `نانورو_فيسيتور_نولس_سيبارات` | `nanoarrow.visitor.nulls_separate` | دالة |
| `نانورو_فيسيتور_نولس_فوربيد` | `nanoarrow.visitor.nulls_forbid` | دالة |
| `نانورو_مكرر_اري_عرض_أساس_مكرر` | `nanoarrow.iterator.ArrayViewBaseIterator` | دالة |
| `نانورو_مكرر_اري_عرض_أساس_مكرر_ستشيما` | `nanoarrow.iterator.ArrayViewBaseIterator.schema` | دالة |
| `نانورو_مكرر_بي_مكرر` | `nanoarrow.iterator.PyIterator` | دالة |
| `نانورو_مكرر_بي_مكرر_جلب_مكرر` | `nanoarrow.iterator.PyIterator.get_iterator` | دالة |
| `نانورو_مكرر_تكرار_اري_عروض` | `nanoarrow.iterator.iter_array_views` | دالة |
| `نانورو_مكرر_تكرار_بي` | `nanoarrow.iterator.iter_py` | دالة |
| `نانورو_مكرر_تكرار_توبليس` | `nanoarrow.iterator.iter_tuples` | دالة |
| `نانورو_مكرر_رو_صف_مكرر` | `nanoarrow.iterator.RowTupleIterator` | دالة |
| `نانورو_مكرر_لوسي_كونفيرسيون_وارنينج` | `nanoarrow.iterator.LossyConversionWarning` | دالة |
| `نانورو_مكرر_ونريجيستيريد_يكستينسيون_وارنينج` | `nanoarrow.iterator.UnregisteredExtensionWarning` | دالة |
| `نانورو_مكرر_ينفاليد_اري_وارنينج` | `nanoarrow.iterator.InvalidArrayWarning` | دالة |
| `نانورو_يبك_تدفق_وريتير` | `nanoarrow.ipc.StreamWriter` | دالة |
| `نانورو_يبك_تدفق_وريتير_أغلق` | `nanoarrow.ipc.StreamWriter.close` | دالة |
| `نانورو_يبك_تدفق_وريتير_اكتب_اري` | `nanoarrow.ipc.StreamWriter.write_array` | دالة |
| `نانورو_يبك_تدفق_وريتير_اكتب_تدفق` | `nanoarrow.ipc.StreamWriter.write_stream` | دالة |
| `نانورو_يبك_تدفق_وريتير_ريليس` | `nanoarrow.ipc.StreamWriter.release` | دالة |
| `نانورو_يبك_تدفق_وريتير_سيرياليز_تدفق` | `nanoarrow.ipc.StreamWriter.serialize_stream` | دالة |
| `نانورو_يبك_تدفق_وريتير_فروم_مسار` | `nanoarrow.ipc.StreamWriter.from_path` | دالة |
| `نانورو_يبك_تدفق_وريتير_فروم_وريتابل` | `nanoarrow.ipc.StreamWriter.from_writable` | دالة |
| `نانورو_يبك_ينبوت_تدفق` | `nanoarrow.ipc.InputStream` | دالة |
| `نانورو_يبك_ينبوت_تدفق_فروم_ريدابل` | `nanoarrow.ipc.InputStream.from_readable` | دالة |
| `نانورو_يبك_ينبوت_تدفق_فروم_مسار` | `nanoarrow.ipc.InputStream.from_path` | دالة |
| `نانورو_يبك_ينبوت_تدفق_فروم_ورل` | `nanoarrow.ipc.InputStream.from_url` | دالة |
| `نانورو_يبك_ينبوت_تدفق_يكسامبل` | `nanoarrow.ipc.InputStream.example` | دالة |
| `نانورو_يبك_ينبوت_تدفق_يكسامبل_بايتات` | `nanoarrow.ipc.InputStream.example_bytes` | دالة |
| `نانورو_يكستينسيون_ريجيستير` | `nanoarrow.extension.register` | دالة |
| `نانورو_يكستينسيون_ريجيستير_يكستينسيون` | `nanoarrow.extension.register_extension` | دالة |
| `نانورو_يكستينسيون_ريسولف_يكستينسيون` | `nanoarrow.extension.resolve_extension` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8` | `nanoarrow.extension_canonical.bool8` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8_تسلسل_كونفيرتير` | `nanoarrow.extension_canonical.Bool8SequenceConverter` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون` | `nanoarrow.extension_canonical.Bool8Extension` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_بارامس` | `nanoarrow.extension_canonical.Bool8Extension.get_params` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_بوفير_ابيندير` | `nanoarrow.extension_canonical.Bool8Extension.get_buffer_appender` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_بيتير` | `nanoarrow.extension_canonical.Bool8Extension.get_pyiter` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_تسلسل_ابيندير` | `nanoarrow.extension_canonical.Bool8Extension.get_sequence_appender` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_تسلسل_كونفيرتير` | `nanoarrow.extension_canonical.Bool8Extension.get_sequence_converter` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_ستشيما` | `nanoarrow.extension_canonical.Bool8Extension.get_schema` | دالة |
| `نانورو_يكستينسيون_كانونيكال_منطقي_8_يكستينسيون_جلب_يتيرابل_ابيندير` | `nanoarrow.extension_canonical.Bool8Extension.get_iterable_appender` | دالة |
| `نانورو_يكستينسيون_ونريجيستير_يكستينسيون` | `nanoarrow.extension.unregister_extension` | دالة |
| `نانورو_يكستينسيون_يكستينسيون` | `nanoarrow.extension.Extension` | دالة |
| `نانورو_يكستينسيون_يكستينسيون_جلب_بارامس` | `nanoarrow.extension.Extension.get_params` | دالة |
| `نانورو_يكستينسيون_يكستينسيون_جلب_بوفير_ابيندير` | `nanoarrow.extension.Extension.get_buffer_appender` | دالة |
| `نانورو_يكستينسيون_يكستينسيون_جلب_بيتير` | `nanoarrow.extension.Extension.get_pyiter` | دالة |
| `نانورو_يكستينسيون_يكستينسيون_جلب_تسلسل_كونفيرتير` | `nanoarrow.extension.Extension.get_sequence_converter` | دالة |
| `نانورو_يكستينسيون_يكستينسيون_جلب_ستشيما` | `nanoarrow.extension.Extension.get_schema` | دالة |
| `نانورو_يكستينسيون_يكستينسيون_جلب_يتيرابل_ابيندير` | `nanoarrow.extension.Extension.get_iterable_appender` | دالة |
