import sys
from zipfile import ZipFile

source, baseline, output = sys.argv[1:]
native_root = 'lib/arm64-v8a/'
with ZipFile(source) as current, ZipFile(baseline) as previous:
    for name in ('librustdesk.so', 'libflutter.so'):
        path = native_root + name
        if current.read(path) != previous.read(path):
            raise SystemExit('Unexpected native module change: ' + name)
    with ZipFile(output, 'w') as result:
        for entry in current.infolist():
            name = entry.filename
            if name.startswith('META-INF/') and (
                name.upper().endswith(('.RSA', '.DSA', '.EC', '.SF'))
                or name.upper() == 'META-INF/MANIFEST.MF'
            ):
                continue
            data = (previous.read(name) if name == native_root + 'libc++_shared.so'
                    else current.read(name))
            result.writestr(entry, data)
print('Preserved verified native libraries; UI payload retained.')
