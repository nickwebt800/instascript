"""Authored fictional counting-unit control; no study input or network."""
import json
import unicodedata

source = 'P-A: \U0001f642 The door stays shut.'
quote = 'The door stays shut.'
start = source.index(quote)
end = start + len(quote)
unit_start = len(source[:start].encode('utf-16-le')) // 2
unit_end = len(source[:end].encode('utf-16-le')) // 2
checks = {
    'codepoint_start': start == 7,
    'utf16_start': unit_start == 8,
    'codepoint_selection': source[start:end] == quote,
    'utf16_selection': source.encode('utf-16-le')[2*unit_start:2*unit_end].decode('utf-16-le') == quote,
    'wrong_unit_changes_selection': source[unit_start:unit_end] != quote,
    'NFC_leaves_source_unchanged': unicodedata.normalize('NFC', source) == source,
    'ASCII_quote_units_agree': len(quote) == len(quote.encode('utf-16-le')) // 2,
    'source_preserved': source == 'P-A: \U0001f642 The door stays shut.',
}
assert all(checks.values()), checks
print(json.dumps(dict(fixture='UNIT-R48 authored fiction', source=source,
    quote=quote, codepointSpan=[start,end], utf16Span=[unit_start,unit_end],
    wrongSelection=source[unit_start:unit_end], assertions=len(checks), checks=checks),
    ensure_ascii=True, indent=2))
