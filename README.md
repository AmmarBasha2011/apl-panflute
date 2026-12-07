# مكتبة panflute للغة APL

مكتبة panflute للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `panflute`.

## التثبيت

```
عمار مكتبة تحميل panflute
```

أو من داخل مشروعك:

```apl
استورد panflute
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `panflute`، فلازم تكون متسطبة:

```
pip install panflute
```

## الكلمات اللي بتضيفها

**137 عنصراً عربياً** (الدوال: 128، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بانفلوت_أساس_بلوك` | `panflute.base.Block` | دالة |
| `بانفلوت_أساس_ميتا_قيمة` | `panflute.base.MetaValue` | دالة |
| `بانفلوت_أساس_يليمينت` | `panflute.base.Element` | دالة |
| `بانفلوت_أساس_يليمينت_إلى_جسون` | `panflute.base.Element.to_json` | دالة |
| `بانفلوت_أساس_يليمينت_انسيستور` | `panflute.base.Element.ancestor` | دالة |
| `بانفلوت_أساس_يليمينت_ريبلاك_كيورد` | `panflute.base.Element.replace_keyword` | دالة |
| `بانفلوت_أساس_يليمينت_والك` | `panflute.base.Element.walk` | دالة |
| `بانفلوت_أساس_يليمينت_وفسيت` | `panflute.base.Element.offset` | دالة |
| `بانفلوت_أساس_ينلين` | `panflute.base.Inline` | دالة |
| `بانفلوت_اوتوفيلتير_اوتورون_فيلتيرس` | `panflute.autofilter.autorun_filters` | دالة |
| `بانفلوت_اوتوفيلتير_جلب_صفّي_ديرس` | `panflute.autofilter.get_filter_dirs` | دالة |
| `بانفلوت_اوتوفيلتير_ستديو` | `panflute.autofilter.stdio` | دالة |
| `بانفلوت_اوتوفيلتير_مين` | `panflute.autofilter.main` | دالة |
| `بانفلوت_تابل_يليمينتس_بودي_فروم_جسون` | `panflute.table_elements.body_from_json` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل` | `panflute.table_elements.Table` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_بودي` | `panflute.table_elements.TableBody` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_رأس` | `panflute.table_elements.TableHead` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_رأس_إلى_جسون` | `panflute.table_elements.TableHead.to_json` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_رو` | `panflute.table_elements.TableRow` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_رو_إلى_جسون` | `panflute.table_elements.TableRow.to_json` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_سيل` | `panflute.table_elements.TableCell` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_سيل_إلى_جسون` | `panflute.table_elements.TableCell.to_json` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_فروم_جسون` | `panflute.table_elements.table_from_json` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_فوت` | `panflute.table_elements.TableFoot` | دالة |
| `بانفلوت_تابل_يليمينتس_تابل_فوت_إلى_جسون` | `panflute.table_elements.TableFoot.to_json` | دالة |
| `بانفلوت_تابل_يليمينتس_رو_فروم_جسون` | `panflute.table_elements.row_from_json` | دالة |
| `بانفلوت_تابل_يليمينتس_سيل_فروم_جسون` | `panflute.table_elements.cell_from_json` | دالة |
| `بانفلوت_تابل_يليمينتس_عدد_كولومنس_ين_رو` | `panflute.table_elements.count_columns_in_row` | دالة |
| `بانفلوت_تابل_يليمينتس_كابتيون` | `panflute.table_elements.Caption` | دالة |
| `بانفلوت_تابل_يليمينتس_كابتيون_إلى_جسون` | `panflute.table_elements.Caption.to_json` | دالة |
| `بانفلوت_تابل_يليمينتس_كولسبيك_إلى_جسون` | `panflute.table_elements.colspec_to_json` | دالة |
| `بانفلوت_تولس_باندوك_فيرسيون` | `panflute.tools.PandocVersion` | دالة |
| `بانفلوت_تولس_جلب_خيار` | `panflute.tools.get_option` | دالة |
| `بانفلوت_تولس_سترينجيفي` | `panflute.tools.stringify` | دالة |
| `بانفلوت_تولس_شغّل_باندوك` | `panflute.tools.run_pandoc` | دالة |
| `بانفلوت_تولس_شيل` | `panflute.tools.shell` | دالة |
| `بانفلوت_تولس_كونفيرت_نص` | `panflute.tools.convert_text` | دالة |
| `بانفلوت_تولس_ميتا_2_بويلتين` | `panflute.tools.meta2builtin` | دالة |
| `بانفلوت_تولس_يامل_صفّي` | `panflute.tools.yaml_filter` | دالة |
| `بانفلوت_تولس_ينير_كونفيرت_نص` | `panflute.tools.inner_convert_text` | دالة |
| `بانفلوت_كونتينيرس_إلى_جسون_غلاف` | `panflute.containers.to_json_wrapper` | دالة |
| `بانفلوت_كونتينيرس_اتاتش` | `panflute.containers.attach` | دالة |
| `بانفلوت_كونتينيرس_قائمة_كونتينير` | `panflute.containers.ListContainer` | دالة |
| `بانفلوت_كونتينيرس_قائمة_كونتينير_أدرج` | `panflute.containers.ListContainer.insert` | دالة |
| `بانفلوت_كونتينيرس_قائمة_كونتينير_إلى_جسون` | `panflute.containers.ListContainer.to_json` | دالة |
| `بانفلوت_كونتينيرس_قائمة_كونتينير_والك` | `panflute.containers.ListContainer.walk` | دالة |
| `بانفلوت_كونتينيرس_قاموس_كونتينير` | `panflute.containers.DictContainer` | دالة |
| `بانفلوت_كونتينيرس_قاموس_كونتينير_إلى_جسون` | `panflute.containers.DictContainer.to_json` | دالة |
| `بانفلوت_كونتينيرس_قاموس_كونتينير_والك` | `panflute.containers.DictContainer.walk` | دالة |
| `بانفلوت_وتيلس_تشيك_جمّع` | `panflute.utils.check_group` | دالة |
| `بانفلوت_وتيلس_تشيك_نوع` | `panflute.utils.check_type` | دالة |
| `بانفلوت_وتيلس_تشيك_نوع_ور_قيمة` | `panflute.utils.check_type_or_value` | دالة |
| `بانفلوت_وتيلس_جلب_كالير_اسم` | `panflute.utils.get_caller_name` | دالة |
| `بانفلوت_وتيلس_حمّل_باندوك_ريدير_خيارات` | `panflute.utils.load_pandoc_reader_options` | دالة |
| `بانفلوت_وتيلس_حمّل_باندوك_فيرسيون` | `panflute.utils.load_pandoc_version` | دالة |
| `بانفلوت_وتيلس_ديبوج` | `panflute.utils.debug` | دالة |
| `بانفلوت_وتيلس_ديكود_يكا` | `panflute.utils.decode_ica` | دالة |
| `بانفلوت_وتيلس_كونتيكست_يمبورت` | `panflute.utils.ContextImport` | دالة |
| `بانفلوت_وتيلس_ينكود_قاموس` | `panflute.utils.encode_dict` | دالة |
| `بانفلوت_يليمينتس_بارا` | `panflute.elements.Para` | دالة |
| `بانفلوت_يليمينتس_بلوك_كوت` | `panflute.elements.BlockQuote` | دالة |
| `بانفلوت_يليمينتس_بلين` | `panflute.elements.Plain` | دالة |
| `بانفلوت_يليمينتس_بوليت_قائمة` | `panflute.elements.BulletList` | دالة |
| `بانفلوت_يليمينتس_بويلتين_2_ميتا` | `panflute.elements.builtin2meta` | دالة |
| `بانفلوت_يليمينتس_دوك` | `panflute.elements.Doc` | دالة |
| `بانفلوت_يليمينتس_دوك_إلى_جسون` | `panflute.elements.Doc.to_json` | دالة |
| `بانفلوت_يليمينتس_دوك_جلب_ميتاداتا` | `panflute.elements.Doc.get_metadata` | دالة |
| `بانفلوت_يليمينتس_ديف` | `panflute.elements.Div` | دالة |
| `بانفلوت_يليمينتس_ديفينيتيون` | `panflute.elements.Definition` | دالة |
| `بانفلوت_يليمينتس_ديفينيتيون_إلى_جسون` | `panflute.elements.Definition.to_json` | دالة |
| `بانفلوت_يليمينتس_ديفينيتيون_عنصر` | `panflute.elements.DefinitionItem` | دالة |
| `بانفلوت_يليمينتس_ديفينيتيون_عنصر_إلى_جسون` | `panflute.elements.DefinitionItem.to_json` | دالة |
| `بانفلوت_يليمينتس_ديفينيتيون_قائمة` | `panflute.elements.DefinitionList` | دالة |
| `بانفلوت_يليمينتس_راو_بلوك` | `panflute.elements.RawBlock` | دالة |
| `بانفلوت_يليمينتس_راو_ينلين` | `panflute.elements.RawInline` | دالة |
| `بانفلوت_يليمينتس_سباك` | `panflute.elements.Space` | دالة |
| `بانفلوت_يليمينتس_سباك_إلى_جسون` | `panflute.elements.Space.to_json` | دالة |
| `بانفلوت_يليمينتس_سبان` | `panflute.elements.Span` | دالة |
| `بانفلوت_يليمينتس_سترونج` | `panflute.elements.Strong` | دالة |
| `بانفلوت_يليمينتس_ستريكياوت` | `panflute.elements.Strikeout` | دالة |
| `بانفلوت_يليمينتس_سطر_بريك` | `panflute.elements.LineBreak` | دالة |
| `بانفلوت_يليمينتس_سطر_بريك_إلى_جسون` | `panflute.elements.LineBreak.to_json` | دالة |
| `بانفلوت_يليمينتس_سطر_بلوك` | `panflute.elements.LineBlock` | دالة |
| `بانفلوت_يليمينتس_سطر_عنصر` | `panflute.elements.LineItem` | دالة |
| `بانفلوت_يليمينتس_سطر_عنصر_إلى_جسون` | `panflute.elements.LineItem.to_json` | دالة |
| `بانفلوت_يليمينتس_سمال_كابس` | `panflute.elements.SmallCaps` | دالة |
| `بانفلوت_يليمينتس_سوبسكريبت` | `panflute.elements.Subscript` | دالة |
| `بانفلوت_يليمينتس_سوبيرسكريبت` | `panflute.elements.Superscript` | دالة |
| `بانفلوت_يليمينتس_سوفت_بريك` | `panflute.elements.SoftBreak` | دالة |
| `بانفلوت_يليمينتس_سوفت_بريك_إلى_جسون` | `panflute.elements.SoftBreak.to_json` | دالة |
| `بانفلوت_يليمينتس_سيت` | `panflute.elements.Cite` | دالة |
| `بانفلوت_يليمينتس_سيتاتيون` | `panflute.elements.Citation` | دالة |
| `بانفلوت_يليمينتس_سيتاتيون_إلى_جسون` | `panflute.elements.Citation.to_json` | دالة |
| `بانفلوت_يليمينتس_سيتاتيون_إلى_جسون_ليجاسي` | `panflute.elements.Citation.to_json_legacy` | دالة |
| `بانفلوت_يليمينتس_فروم_جسون` | `panflute.elements.from_json` | دالة |
| `بانفلوت_يليمينتس_فيجور` | `panflute.elements.Figure` | دالة |
| `بانفلوت_يليمينتس_قائمة_عنصر` | `panflute.elements.ListItem` | دالة |
| `بانفلوت_يليمينتس_قائمة_عنصر_إلى_جسون` | `panflute.elements.ListItem.to_json` | دالة |
| `بانفلوت_يليمينتس_كوتيد` | `panflute.elements.Quoted` | دالة |
| `بانفلوت_يليمينتس_كود` | `panflute.elements.Code` | دالة |
| `بانفلوت_يليمينتس_كود_بلوك` | `panflute.elements.CodeBlock` | دالة |
| `بانفلوت_يليمينتس_لينك` | `panflute.elements.Link` | دالة |
| `بانفلوت_يليمينتس_ماث` | `panflute.elements.Math` | دالة |
| `بانفلوت_يليمينتس_ميتا_بلوكس` | `panflute.elements.MetaBlocks` | دالة |
| `بانفلوت_يليمينتس_ميتا_طبّق` | `panflute.elements.MetaMap` | دالة |
| `بانفلوت_يليمينتس_ميتا_قائمة` | `panflute.elements.MetaList` | دالة |
| `بانفلوت_يليمينتس_ميتا_قائمة_أدرج` | `panflute.elements.MetaList.insert` | دالة |
| `بانفلوت_يليمينتس_ميتا_قائمة_فهرس` | `panflute.elements.MetaList.index` | دالة |
| `بانفلوت_يليمينتس_ميتا_منطقي` | `panflute.elements.MetaBool` | دالة |
| `بانفلوت_يليمينتس_ميتا_نص` | `panflute.elements.MetaString` | دالة |
| `بانفلوت_يليمينتس_ميتا_ينلينيس` | `panflute.elements.MetaInlines` | دالة |
| `بانفلوت_يليمينتس_نص` | `panflute.elements.Str` | دالة |
| `بانفلوت_يليمينتس_نوت` | `panflute.elements.Note` | دالة |
| `بانفلوت_يليمينتس_نول` | `panflute.elements.Null` | دالة |
| `بانفلوت_يليمينتس_نول_إلى_جسون` | `panflute.elements.Null.to_json` | دالة |
| `بانفلوت_يليمينتس_هوريزونتال_رول` | `panflute.elements.HorizontalRule` | دالة |
| `بانفلوت_يليمينتس_هوريزونتال_رول_إلى_جسون` | `panflute.elements.HorizontalRule.to_json` | دالة |
| `بانفلوت_يليمينتس_هيدير` | `panflute.elements.Header` | دالة |
| `بانفلوت_يليمينتس_ورديريد_قائمة` | `panflute.elements.OrderedList` | دالة |
| `بانفلوت_يليمينتس_ونديرلين` | `panflute.elements.Underline` | دالة |
| `بانفلوت_يليمينتس_يماج` | `panflute.elements.Image` | دالة |
| `بانفلوت_يليمينتس_يمف` | `panflute.elements.Emph` | دالة |
| `بانفلوت_يو_إلى_JSON_صفّي` | `panflute.io.toJSONFilter` | دالة |
| `بانفلوت_يو_إلى_JSON_فيلتيرس` | `panflute.io.toJSONFilters` | دالة |
| `بانفلوت_يو_حمّل` | `panflute.io.load` | دالة |
| `بانفلوت_يو_شغّل_صفّي` | `panflute.io.run_filter` | دالة |
| `بانفلوت_يو_شغّل_فيلتيرس` | `panflute.io.run_filters` | دالة |
| `بانفلوت_يو_فرّغ` | `panflute.io.dump` | دالة |
| `بانفلوت_أساس_TYPE_تشيكينج` | `panflute.base.TYPE_CHECKING` | ثابت |
| `بانفلوت_تابل_يليمينتس_TYPE_تشيكينج` | `panflute.table_elements.TYPE_CHECKING` | ثابت |
| `بانفلوت_تولس_PIPE` | `panflute.tools.PIPE` | ثابت |
| `بانفلوت_تولس_TYPE_تشيكينج` | `panflute.tools.TYPE_CHECKING` | ثابت |
| `بانفلوت_تولس_ديفنول` | `panflute.tools.DEVNULL` | ثابت |
| `بانفلوت_كونتينيرس_TYPE_تشيكينج` | `panflute.containers.TYPE_CHECKING` | ثابت |
| `بانفلوت_وتيلس_TYPE_تشيكينج` | `panflute.utils.TYPE_CHECKING` | ثابت |
| `بانفلوت_يليمينتس_TYPE_تشيكينج` | `panflute.elements.TYPE_CHECKING` | ثابت |
| `بانفلوت_يو_TYPE_تشيكينج` | `panflute.io.TYPE_CHECKING` | ثابت |
