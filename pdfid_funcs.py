"""مولّد تلقائياً — مكتبة pdfid لـ APL.

مكتبة pdfid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdfid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDFID_FUNCS = {
    "بدفيد_بدفيد_PDFID_2_قاموس": "pdfid.pdfid.PDFID2Dict",
    "بدفيد_بدفيد_PD_في_D": "pdfid.pdfid.PDFiD",
    "بدفيد_بدفيد_PD_في_D_2_JSON": "pdfid.pdfid.PDFiD2JSON",
    "بدفيد_بدفيد_PD_في_D_2_نص": "pdfid.pdfid.PDFiD2String",
    "بدفيد_بدفيد_PD_في_D_مين": "pdfid.pdfid.PDFiDMain",
    "بدفيد_بدفيد_XML_أضف_اتريبوت": "pdfid.pdfid.XMLAddAttribute",
    "بدفيد_بدفيد_أضف_بلوجين": "pdfid.pdfid.AddPlugin",
    "بدفيد_بدفيد_بارس_INI_ملف": "pdfid.pdfid.ParseINIFile",
    "بدفيد_بدفيد_بروسيس_عند": "pdfid.pdfid.ProcessAt",
    "بدفيد_بدفيد_بروسيس_ملف": "pdfid.pdfid.ProcessFile",
    "بدفيد_بدفيد_برينت": "pdfid.pdfid.Print",
    "بدفيد_بدفيد_جد_PDF_هيدير_ريلاكسيد": "pdfid.pdfid.FindPDFHeaderRelaxed",
    "بدفيد_بدفيد_جلب_OTP_بارسير": "pdfid.pdfid.GetOTPParser",
    "بدفيد_بدفيد_جلب_سكريبت_مسار": "pdfid.pdfid.GetScriptPath",
    "بدفيد_بدفيد_جلب_فاك_خيارات": "pdfid.pdfid.get_fake_options",
    "بدفيد_بدفيد_حدّث_كلمات": "pdfid.pdfid.UpdateWords",
    "بدفيد_بدفيد_حمّل_بلوجينس": "pdfid.pdfid.LoadPlugins",
    "بدفيد_بدفيد_سكان": "pdfid.pdfid.Scan",
    "بدفيد_بدفيد_سواب_اسم": "pdfid.pdfid.SwapName",
    "بدفيد_بدفيد_سواب_كاس": "pdfid.pdfid.SwapCase",
    "بدفيد_بدفيد_ف_ينتروبي": "pdfid.pdfid.fEntropy",
    "بدفيد_بدفيد_ك2بيب3": "pdfid.pdfid.C2BIP3",
    "بدفيد_بدفيد_ك_CVE_2009_3459": "pdfid.pdfid.cCVE_2009_3459",
    "بدفيد_بدفيد_ك_CVE_2009_3459_تشيك": "pdfid.pdfid.cCVE_2009_3459.Check",
    "بدفيد_بدفيد_ك_PDF_تاريخ": "pdfid.pdfid.cPDFDate",
    "بدفيد_بدفيد_ك_PDF_تاريخ_بارس": "pdfid.pdfid.cPDFDate.parse",
    "بدفيد_بدفيد_ك_PD_في_D": "pdfid.pdfid.cPDFiD",
    "بدفيد_بدفيد_ك_بدفيوف": "pdfid.pdfid.cPDFEOF",
    "بدفيد_بدفيد_ك_بدفيوف_بارس": "pdfid.pdfid.cPDFEOF.parse",
    "بدفيد_بدفيد_ك_بلوجين_بارينت": "pdfid.pdfid.cPluginParent",
    "بدفيد_بدفيد_ك_بيناري_ملف": "pdfid.pdfid.cBinaryFile",
    "بدفيد_بدفيد_ك_بيناري_ملف_بايتات": "pdfid.pdfid.cBinaryFile.bytes",
    "بدفيد_بدفيد_ك_بيناري_ملف_بيت": "pdfid.pdfid.cBinaryFile.byte",
    "بدفيد_بدفيد_ك_بيناري_ملف_ونجيت": "pdfid.pdfid.cBinaryFile.unget",
    "بدفيد_بدفيد_ك_بيناري_ملف_ونجيتس": "pdfid.pdfid.cBinaryFile.ungets",
    "بدفيد_بدفيد_ك_عدد": "pdfid.pdfid.cCount",
    "بدفيد_بدفيد_ك_يكسباند_فيلينام_ارجومينتس": "pdfid.pdfid.cExpandFilenameArguments",
    "بدفيد_بدفيد_ك_يكسباند_فيلينام_ارجومينتس_تشيك_يف_فيليس_ار_فاليد": "pdfid.pdfid.cExpandFilenameArguments.CheckIfFilesAreValid",
    "بدفيد_بدفيد_ك_يكسباند_فيلينام_ارجومينتس_جلوب": "pdfid.pdfid.cExpandFilenameArguments.Glob",
    "بدفيد_بدفيد_ك_يكسباند_فيلينام_ارجومينتس_فيليناميس": "pdfid.pdfid.cExpandFilenameArguments.Filenames",
    "بدفيد_بدفيد_ك_ينتروبي": "pdfid.pdfid.cEntropy",
    "بدفيد_بدفيد_ك_ينتروبي_أضف": "pdfid.pdfid.cEntropy.add",
    "بدفيد_بدفيد_ك_ينتروبي_احذف_ينسيد_تدفق": "pdfid.pdfid.cEntropy.removeInsideStream",
    "بدفيد_بدفيد_ك_ينتروبي_كالك": "pdfid.pdfid.cEntropy.calc",
    "بدفيد_بدفيد_كوت": "pdfid.pdfid.Quote",
    "بدفيد_بدفيد_ماك_CSV_سطر": "pdfid.pdfid.MakeCSVLine",
    "بدفيد_بدفيد_ملف_2_سترينجس": "pdfid.pdfid.File2Strings",
    "بدفيد_بدفيد_مين": "pdfid.pdfid.Main",
    "بدفيد_بدفيد_هيكسكود_2_نص": "pdfid.pdfid.Hexcode2String",
    "بدفيد_بدفيد_هيكسكود_اسم_2_نص": "pdfid.pdfid.HexcodeName2String",
}

PDFID_CONSTS = {
}

IMPORT_MODULES = ['pdfid', 'pdfid.pdfid']
IMPORT_CHECK = r"(?<![\w.])(?:pdfid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDFID_HELP = [
    "# pdfid - مكتبة pdfid للغة APL",
]

_PDFID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdfid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDFID_CONSTS:
        return PDFID_CONSTS[word]
    if word in PDFID_FUNCS:
        return PDFID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDFID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDFID_TOKEN.sub(_pdfid_replace, text)
