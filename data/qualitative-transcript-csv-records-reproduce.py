"""Fictional CELL-R41. Python standard library only; no file or network input."""
import csv
import io
import json

HEADER = ['turn', 'speaker', 'text', 'note']
ROWS = [
    ['T01', 'P-A', 'I said "wait, please."\r\nThen I left.', 'fictional'],
    ['T02', 'P-B', 'The gate stayed shut.', 'fictional'],
    ['T03', 'P-A', '  No, I did not.  ', ''],
]

def encode(rows, quoting=csv.QUOTE_MINIMAL):
    stream = io.StringIO(newline='')
    writer = csv.writer(stream, lineterminator='\r\n', quoting=quoting)
    writer.writerow(HEADER)
    writer.writerows(rows)
    return stream.getvalue()

def decode(text):
    return list(csv.reader(io.StringIO(text, newline=''), strict=True))

def check_table(table):
    if not table or table[0] != HEADER:
        raise ValueError('Unexpected header')
    if any(len(row) != len(HEADER) for row in table[1:]):
        raise ValueError('Unexpected field count')
    return table[1:]

def run():
    checks = []
    def ck(name, condition):
        assert condition, name
        checks.append(name)
    text = encode(ROWS)
    table = decode(text)
    actual = check_table(table)
    ck('three logical data records', len(actual) == 3)
    ck('all fields roundtrip exactly', actual == ROWS)
    ck('five physical lines including header', len(text.splitlines()) == 5)
    ck('physical line count is not record count', len(text.splitlines()) - 1 != len(actual))
    ck('embedded CRLF retained', '\r\n' in actual[0][2])
    ck('embedded double quote retained', '"wait, please."' in actual[0][2])
    ck('CSV escaping doubles embedded quotes', '""wait, please.""' in text)
    ck('comma does not add a parsed field', len(actual[0]) == 4)
    naive = [line.split(',') for line in text.splitlines()]
    ck('naive splitting breaks field widths', any(len(row) != 4 for row in naive))
    ck('naive splitting does not preserve records', naive[1:] != ROWS)
    ck('empty final field retained', actual[2][3] == '')
    ck('leading and trailing spaces retained', actual[2][2] == '  No, I did not.  ')
    all_quoted = encode(ROWS, csv.QUOTE_ALL)
    ck('alternate quoting changes bytes', all_quoted.encode() != text.encode())
    ck('alternate quoting preserves values', check_table(decode(all_quoted)) == ROWS)
    flattened = [row[:] for row in ROWS]
    flattened[0][2] = flattened[0][2].replace('\r\n', ' ')
    ck('flattening retains record count', len(check_table(decode(encode(flattened)))) == 3)
    ck('flattening changes transcript text', flattened[0][2] != ROWS[0][2])
    trimmed = [row[:] for row in ROWS]
    trimmed[2][2] = trimmed[2][2].strip()
    ck('trimming changes literal field', trimmed[2][2] != ROWS[2][2])
    try:
        check_table([HEADER, ['T04', 'P-A', 'invented']])
    except ValueError:
        ck('short row rejected', True)
    else:
        ck('short row rejected', False)
    try:
        check_table([['speaker', 'turn', 'text', 'note'], *ROWS])
    except ValueError:
        ck('reordered header rejected', True)
    else:
        ck('reordered header rejected', False)
    ck('source rows not mutated', ROWS[0][2] == 'I said "wait, please."\r\nThen I left.' and ROWS[2][2] == '  No, I did not.  ')
    return dict(fixture='CELL-R41', assertions=len(checks), checks=checks,
                logicalDataRecords=len(actual), physicalLinesIncludingHeader=len(text.splitlines()),
                fieldCount=4, parsedRows=actual, serializedCSV=text,
                allQuotedSameValues=True, flattenedSameCountDifferentText=True,
                scope='Authored strings and Python csv component only; no spreadsheet/QDA import, recording, ASR or listening review.')

if __name__ == '__main__':
    print(json.dumps(run(), indent=2, ensure_ascii=False))
