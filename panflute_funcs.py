"""مولّد تلقائياً — مكتبة panflute لـ APL.

مكتبة panflute للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية panflute، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANFLUTE_FUNCS = {
    "بانفلوت_أساس_بلوك": "panflute.base.Block",
    "بانفلوت_أساس_ميتا_قيمة": "panflute.base.MetaValue",
    "بانفلوت_أساس_يليمينت": "panflute.base.Element",
    "بانفلوت_أساس_يليمينت_إلى_جسون": "panflute.base.Element.to_json",
    "بانفلوت_أساس_يليمينت_انسيستور": "panflute.base.Element.ancestor",
    "بانفلوت_أساس_يليمينت_ريبلاك_كيورد": "panflute.base.Element.replace_keyword",
    "بانفلوت_أساس_يليمينت_والك": "panflute.base.Element.walk",
    "بانفلوت_أساس_يليمينت_وفسيت": "panflute.base.Element.offset",
    "بانفلوت_أساس_ينلين": "panflute.base.Inline",
    "بانفلوت_اوتوفيلتير_اوتورون_فيلتيرس": "panflute.autofilter.autorun_filters",
    "بانفلوت_اوتوفيلتير_جلب_صفّي_ديرس": "panflute.autofilter.get_filter_dirs",
    "بانفلوت_اوتوفيلتير_ستديو": "panflute.autofilter.stdio",
    "بانفلوت_اوتوفيلتير_مين": "panflute.autofilter.main",
    "بانفلوت_تابل_يليمينتس_بودي_فروم_جسون": "panflute.table_elements.body_from_json",
    "بانفلوت_تابل_يليمينتس_تابل": "panflute.table_elements.Table",
    "بانفلوت_تابل_يليمينتس_تابل_بودي": "panflute.table_elements.TableBody",
    "بانفلوت_تابل_يليمينتس_تابل_رأس": "panflute.table_elements.TableHead",
    "بانفلوت_تابل_يليمينتس_تابل_رأس_إلى_جسون": "panflute.table_elements.TableHead.to_json",
    "بانفلوت_تابل_يليمينتس_تابل_رو": "panflute.table_elements.TableRow",
    "بانفلوت_تابل_يليمينتس_تابل_رو_إلى_جسون": "panflute.table_elements.TableRow.to_json",
    "بانفلوت_تابل_يليمينتس_تابل_سيل": "panflute.table_elements.TableCell",
    "بانفلوت_تابل_يليمينتس_تابل_سيل_إلى_جسون": "panflute.table_elements.TableCell.to_json",
    "بانفلوت_تابل_يليمينتس_تابل_فروم_جسون": "panflute.table_elements.table_from_json",
    "بانفلوت_تابل_يليمينتس_تابل_فوت": "panflute.table_elements.TableFoot",
    "بانفلوت_تابل_يليمينتس_تابل_فوت_إلى_جسون": "panflute.table_elements.TableFoot.to_json",
    "بانفلوت_تابل_يليمينتس_رو_فروم_جسون": "panflute.table_elements.row_from_json",
    "بانفلوت_تابل_يليمينتس_سيل_فروم_جسون": "panflute.table_elements.cell_from_json",
    "بانفلوت_تابل_يليمينتس_عدد_كولومنس_ين_رو": "panflute.table_elements.count_columns_in_row",
    "بانفلوت_تابل_يليمينتس_كابتيون": "panflute.table_elements.Caption",
    "بانفلوت_تابل_يليمينتس_كابتيون_إلى_جسون": "panflute.table_elements.Caption.to_json",
    "بانفلوت_تابل_يليمينتس_كولسبيك_إلى_جسون": "panflute.table_elements.colspec_to_json",
    "بانفلوت_تولس_باندوك_فيرسيون": "panflute.tools.PandocVersion",
    "بانفلوت_تولس_جلب_خيار": "panflute.tools.get_option",
    "بانفلوت_تولس_سترينجيفي": "panflute.tools.stringify",
    "بانفلوت_تولس_شغّل_باندوك": "panflute.tools.run_pandoc",
    "بانفلوت_تولس_شيل": "panflute.tools.shell",
    "بانفلوت_تولس_كونفيرت_نص": "panflute.tools.convert_text",
    "بانفلوت_تولس_ميتا_2_بويلتين": "panflute.tools.meta2builtin",
    "بانفلوت_تولس_يامل_صفّي": "panflute.tools.yaml_filter",
    "بانفلوت_تولس_ينير_كونفيرت_نص": "panflute.tools.inner_convert_text",
    "بانفلوت_كونتينيرس_إلى_جسون_غلاف": "panflute.containers.to_json_wrapper",
    "بانفلوت_كونتينيرس_اتاتش": "panflute.containers.attach",
    "بانفلوت_كونتينيرس_قائمة_كونتينير": "panflute.containers.ListContainer",
    "بانفلوت_كونتينيرس_قائمة_كونتينير_أدرج": "panflute.containers.ListContainer.insert",
    "بانفلوت_كونتينيرس_قائمة_كونتينير_إلى_جسون": "panflute.containers.ListContainer.to_json",
    "بانفلوت_كونتينيرس_قائمة_كونتينير_والك": "panflute.containers.ListContainer.walk",
    "بانفلوت_كونتينيرس_قاموس_كونتينير": "panflute.containers.DictContainer",
    "بانفلوت_كونتينيرس_قاموس_كونتينير_إلى_جسون": "panflute.containers.DictContainer.to_json",
    "بانفلوت_كونتينيرس_قاموس_كونتينير_والك": "panflute.containers.DictContainer.walk",
    "بانفلوت_وتيلس_تشيك_جمّع": "panflute.utils.check_group",
    "بانفلوت_وتيلس_تشيك_نوع": "panflute.utils.check_type",
    "بانفلوت_وتيلس_تشيك_نوع_ور_قيمة": "panflute.utils.check_type_or_value",
    "بانفلوت_وتيلس_جلب_كالير_اسم": "panflute.utils.get_caller_name",
    "بانفلوت_وتيلس_حمّل_باندوك_ريدير_خيارات": "panflute.utils.load_pandoc_reader_options",
    "بانفلوت_وتيلس_حمّل_باندوك_فيرسيون": "panflute.utils.load_pandoc_version",
    "بانفلوت_وتيلس_ديبوج": "panflute.utils.debug",
    "بانفلوت_وتيلس_ديكود_يكا": "panflute.utils.decode_ica",
    "بانفلوت_وتيلس_كونتيكست_يمبورت": "panflute.utils.ContextImport",
    "بانفلوت_وتيلس_ينكود_قاموس": "panflute.utils.encode_dict",
    "بانفلوت_يليمينتس_بارا": "panflute.elements.Para",
    "بانفلوت_يليمينتس_بلوك_كوت": "panflute.elements.BlockQuote",
    "بانفلوت_يليمينتس_بلين": "panflute.elements.Plain",
    "بانفلوت_يليمينتس_بوليت_قائمة": "panflute.elements.BulletList",
    "بانفلوت_يليمينتس_بويلتين_2_ميتا": "panflute.elements.builtin2meta",
    "بانفلوت_يليمينتس_دوك": "panflute.elements.Doc",
    "بانفلوت_يليمينتس_دوك_إلى_جسون": "panflute.elements.Doc.to_json",
    "بانفلوت_يليمينتس_دوك_جلب_ميتاداتا": "panflute.elements.Doc.get_metadata",
    "بانفلوت_يليمينتس_ديف": "panflute.elements.Div",
    "بانفلوت_يليمينتس_ديفينيتيون": "panflute.elements.Definition",
    "بانفلوت_يليمينتس_ديفينيتيون_إلى_جسون": "panflute.elements.Definition.to_json",
    "بانفلوت_يليمينتس_ديفينيتيون_عنصر": "panflute.elements.DefinitionItem",
    "بانفلوت_يليمينتس_ديفينيتيون_عنصر_إلى_جسون": "panflute.elements.DefinitionItem.to_json",
    "بانفلوت_يليمينتس_ديفينيتيون_قائمة": "panflute.elements.DefinitionList",
    "بانفلوت_يليمينتس_راو_بلوك": "panflute.elements.RawBlock",
    "بانفلوت_يليمينتس_راو_ينلين": "panflute.elements.RawInline",
    "بانفلوت_يليمينتس_سباك": "panflute.elements.Space",
    "بانفلوت_يليمينتس_سباك_إلى_جسون": "panflute.elements.Space.to_json",
    "بانفلوت_يليمينتس_سبان": "panflute.elements.Span",
    "بانفلوت_يليمينتس_سترونج": "panflute.elements.Strong",
    "بانفلوت_يليمينتس_ستريكياوت": "panflute.elements.Strikeout",
    "بانفلوت_يليمينتس_سطر_بريك": "panflute.elements.LineBreak",
    "بانفلوت_يليمينتس_سطر_بريك_إلى_جسون": "panflute.elements.LineBreak.to_json",
    "بانفلوت_يليمينتس_سطر_بلوك": "panflute.elements.LineBlock",
    "بانفلوت_يليمينتس_سطر_عنصر": "panflute.elements.LineItem",
    "بانفلوت_يليمينتس_سطر_عنصر_إلى_جسون": "panflute.elements.LineItem.to_json",
    "بانفلوت_يليمينتس_سمال_كابس": "panflute.elements.SmallCaps",
    "بانفلوت_يليمينتس_سوبسكريبت": "panflute.elements.Subscript",
    "بانفلوت_يليمينتس_سوبيرسكريبت": "panflute.elements.Superscript",
    "بانفلوت_يليمينتس_سوفت_بريك": "panflute.elements.SoftBreak",
    "بانفلوت_يليمينتس_سوفت_بريك_إلى_جسون": "panflute.elements.SoftBreak.to_json",
    "بانفلوت_يليمينتس_سيت": "panflute.elements.Cite",
    "بانفلوت_يليمينتس_سيتاتيون": "panflute.elements.Citation",
    "بانفلوت_يليمينتس_سيتاتيون_إلى_جسون": "panflute.elements.Citation.to_json",
    "بانفلوت_يليمينتس_سيتاتيون_إلى_جسون_ليجاسي": "panflute.elements.Citation.to_json_legacy",
    "بانفلوت_يليمينتس_فروم_جسون": "panflute.elements.from_json",
    "بانفلوت_يليمينتس_فيجور": "panflute.elements.Figure",
    "بانفلوت_يليمينتس_قائمة_عنصر": "panflute.elements.ListItem",
    "بانفلوت_يليمينتس_قائمة_عنصر_إلى_جسون": "panflute.elements.ListItem.to_json",
    "بانفلوت_يليمينتس_كوتيد": "panflute.elements.Quoted",
    "بانفلوت_يليمينتس_كود": "panflute.elements.Code",
    "بانفلوت_يليمينتس_كود_بلوك": "panflute.elements.CodeBlock",
    "بانفلوت_يليمينتس_لينك": "panflute.elements.Link",
    "بانفلوت_يليمينتس_ماث": "panflute.elements.Math",
    "بانفلوت_يليمينتس_ميتا_بلوكس": "panflute.elements.MetaBlocks",
    "بانفلوت_يليمينتس_ميتا_طبّق": "panflute.elements.MetaMap",
    "بانفلوت_يليمينتس_ميتا_قائمة": "panflute.elements.MetaList",
    "بانفلوت_يليمينتس_ميتا_قائمة_أدرج": "panflute.elements.MetaList.insert",
    "بانفلوت_يليمينتس_ميتا_قائمة_فهرس": "panflute.elements.MetaList.index",
    "بانفلوت_يليمينتس_ميتا_منطقي": "panflute.elements.MetaBool",
    "بانفلوت_يليمينتس_ميتا_نص": "panflute.elements.MetaString",
    "بانفلوت_يليمينتس_ميتا_ينلينيس": "panflute.elements.MetaInlines",
    "بانفلوت_يليمينتس_نص": "panflute.elements.Str",
    "بانفلوت_يليمينتس_نوت": "panflute.elements.Note",
    "بانفلوت_يليمينتس_نول": "panflute.elements.Null",
    "بانفلوت_يليمينتس_نول_إلى_جسون": "panflute.elements.Null.to_json",
    "بانفلوت_يليمينتس_هوريزونتال_رول": "panflute.elements.HorizontalRule",
    "بانفلوت_يليمينتس_هوريزونتال_رول_إلى_جسون": "panflute.elements.HorizontalRule.to_json",
    "بانفلوت_يليمينتس_هيدير": "panflute.elements.Header",
    "بانفلوت_يليمينتس_ورديريد_قائمة": "panflute.elements.OrderedList",
    "بانفلوت_يليمينتس_ونديرلين": "panflute.elements.Underline",
    "بانفلوت_يليمينتس_يماج": "panflute.elements.Image",
    "بانفلوت_يليمينتس_يمف": "panflute.elements.Emph",
    "بانفلوت_يو_إلى_JSON_صفّي": "panflute.io.toJSONFilter",
    "بانفلوت_يو_إلى_JSON_فيلتيرس": "panflute.io.toJSONFilters",
    "بانفلوت_يو_حمّل": "panflute.io.load",
    "بانفلوت_يو_شغّل_صفّي": "panflute.io.run_filter",
    "بانفلوت_يو_شغّل_فيلتيرس": "panflute.io.run_filters",
    "بانفلوت_يو_فرّغ": "panflute.io.dump",
}

PANFLUTE_CONSTS = {
    "بانفلوت_أساس_TYPE_تشيكينج": "panflute.base.TYPE_CHECKING",
    "بانفلوت_تابل_يليمينتس_TYPE_تشيكينج": "panflute.table_elements.TYPE_CHECKING",
    "بانفلوت_تولس_PIPE": "panflute.tools.PIPE",
    "بانفلوت_تولس_TYPE_تشيكينج": "panflute.tools.TYPE_CHECKING",
    "بانفلوت_تولس_ديفنول": "panflute.tools.DEVNULL",
    "بانفلوت_كونتينيرس_TYPE_تشيكينج": "panflute.containers.TYPE_CHECKING",
    "بانفلوت_وتيلس_TYPE_تشيكينج": "panflute.utils.TYPE_CHECKING",
    "بانفلوت_يليمينتس_TYPE_تشيكينج": "panflute.elements.TYPE_CHECKING",
    "بانفلوت_يو_TYPE_تشيكينج": "panflute.io.TYPE_CHECKING",
}

IMPORT_MODULES = ['panflute', 'panflute.autofilter', 'panflute.base', 'panflute.containers', 'panflute.elements', 'panflute.io', 'panflute.table_elements', 'panflute.tools', 'panflute.utils']
IMPORT_CHECK = r"(?<![\w.])(?:panflute)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANFLUTE_HELP = [
    "# panflute - مكتبة panflute للغة APL",
]

_PANFLUTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _panflute_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANFLUTE_CONSTS:
        return PANFLUTE_CONSTS[word]
    if word in PANFLUTE_FUNCS:
        return PANFLUTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANFLUTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANFLUTE_TOKEN.sub(_panflute_replace, text)
