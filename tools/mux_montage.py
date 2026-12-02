#!/usr/bin/env python3
"""Pack VP8 chunks recorded in the browser (one .b64 file per clip) into a single WebM.

Clip file: base64 of repeated records [u32 timestamp_ms][u8 key][u32 len][data].
Usage: tools/mux_montage.py media/montage.webm clip1.b64 clip2.b64 ...
"""
import base64, struct, sys, json


def vint_size(n):
    for length in range(1, 9):
        if n < (1 << (7 * length)) - 1:
            return ((1 << (7 * length)) | n).to_bytes(length, 'big')
    raise ValueError(n)


def el(id_hex, payload):
    return bytes.fromhex(id_hex) + vint_size(len(payload)) + payload


def uint(id_hex, v):
    n = max(1, (v.bit_length() + 7) // 8)
    return el(id_hex, v.to_bytes(n, 'big'))


def read_clip(path):
    raw = open(path, 'rb').read().strip()
    if raw.startswith(b'"'):
        raw = json.loads(raw)
        raw = raw.encode() if isinstance(raw, str) else raw
    data = base64.b64decode(raw)
    out, i = [], 0
    while i < len(data):
        ts, key, n = struct.unpack('>IBI', data[i:i + 9]); i += 9
        out.append((ts, key, data[i:i + n])); i += n
    return out


def main():
    out, clips = sys.argv[1], sys.argv[2:]
    frames, off = [], 0
    for p in clips:
        c = read_clip(p)
        if not c:
            continue
        base = c[0][0]
        for ts, key, d in c:
            frames.append((off + ts - base, key, d))
        off = frames[-1][0] + 33
    clusters = b''
    i = 0
    while i < len(frames):
        t0 = frames[i][0]
        body = uint('E7', t0)
        j = i
        while j < len(frames) and (j == i or (not frames[j][1] and frames[j][0] - t0 < 30000)):
            ts, key, d = frames[j]
            block = bytes([0x81]) + struct.pack('>h', ts - t0) + bytes([0x80 if key else 0]) + d
            body += el('A3', block)
            j += 1
        clusters += el('1F43B675', body)
        i = j
    ebml = el('1A45DFA3', uint('4286', 1) + uint('42F7', 1) + uint('42F2', 4) + uint('42F3', 8) + el('4282', b'webm') + uint('4287', 2) + uint('4285', 2))
    info = el('1549A966', uint('2AD7B1', 1000000) + el('4D80', b'cinderwatch') + el('5741', b'cinderwatch') + el('4489', struct.pack('>d', float(off))))
    video = el('E0', uint('B0', 960) + uint('BA', 540))
    tracks = el('1654AE6B', el('AE', uint('D7', 1) + uint('73C5', 1) + uint('83', 1) + el('86', b'V_VP8') + uint('9C', 0) + video))
    seg = el('18538067', info + tracks + clusters)
    open(out, 'wb').write(ebml + seg)
    print('frames', len(frames), 'ms', off, 'bytes', len(ebml + seg))


if __name__ == '__main__':
    main()
