#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Repacks an Antigravity Android APK with the built-in Russian UI translator
(assets/web/generated/patches/ru_i18n.js + patched assets/web/index.html),
strips old META-INF signatures, preserves exact compression modes, applies
strict ZIP alignment (4-byte for stored entries, 4096-byte for stored .so),
and verifies alignment ready for apksigner v1/v2/v3 signing.
"""

import os
import sys
import zipfile

SCRIPT_TAG = '    <script src="./generated/patches/ru_i18n.js"></script>'
ANCHOR_TAG = '    <script src="./generated/patches/theme_sync.js"></script>'


def is_old_sig(name: str) -> bool:
    if not name.startswith("META-INF/"):
        return False
    upper = name.upper()
    return (
        upper == "META-INF/MANIFEST.MF"
        or upper.endswith((".SF", ".RSA", ".DSA", ".EC"))
    )


def patch_index_html(raw: bytes) -> bytes:
    html = raw.decode("utf-8")
    if "ru_i18n.js" in html:
        return raw
    if ANCHOR_TAG in html:
        html = html.replace(ANCHOR_TAG, ANCHOR_TAG + "\n" + SCRIPT_TAG, 1)
    elif '<script defer src="./generated/main.js"></script>' in html:
        html = html.replace(
            '<script defer src="./generated/main.js"></script>',
            SCRIPT_TAG + '\n    <script defer src="./generated/main.js"></script>',
            1,
        )
    else:
        raise RuntimeError("Could not find injection anchor in assets/web/index.html")
    return html.encode("utf-8")


def write_aligned_entry(zout: zipfile.ZipFile, zinfo: zipfile.ZipInfo, data: bytes):
    """Write an entry to zout, padding extra field for ZIP_STORED alignment."""
    # Reset any old alignment padding or data descriptors
    zinfo.flag_bits &= ~0x08  # no data descriptor
    fname_len = len(zinfo.filename.encode("utf-8"))

    if zinfo.compress_type == zipfile.ZIP_STORED:
        align = 4096 if zinfo.filename.endswith(".so") else 4
        # Strip any prior zero-only extra padding if clean
        extra = b""
        cur_pos = zout.fp.tell()
        data_offset = cur_pos + 30 + fname_len + len(extra)
        rem = data_offset % align
        if rem != 0:
            pad = align - rem
            extra = b"\x00" * pad
        zinfo.extra = extra
    else:
        zinfo.extra = b""

    zout.writestr(zinfo, data, compress_type=zinfo.compress_type)


def verify_alignment(apk_path: str):
    with zipfile.ZipFile(apk_path, "r") as z:
        for info in z.infolist():
            if info.compress_type == zipfile.ZIP_STORED:
                # Read local header to compute exact data offset
                with open(apk_path, "rb") as f:
                    f.seek(info.header_offset + 26)
                    fn_len = int.from_bytes(f.read(2), "little")
                    ex_len = int.from_bytes(f.read(2), "little")
                data_off = info.header_offset + 30 + fn_len + ex_len
                align = 4096 if info.filename.endswith(".so") else 4
                if data_off % align != 0:
                    raise AssertionError(
                        f"Misaligned STORED entry {info.filename}: offset={data_off}, align={align}"
                    )
        assert "assets/web/generated/patches/ru_i18n.js" in z.namelist(), "ru_i18n.js missing in APK"
        html = z.read("assets/web/index.html").decode("utf-8")
        assert "./generated/patches/ru_i18n.js" in html, "ru_i18n.js not referenced in assets/web/index.html"
    print(f"Alignment & content verification PASSED: {apk_path}")


def repack(src_apk: str, ru_js_path: str, out_unsigned_apk: str):
    with open(ru_js_path, "rb") as f:
        ru_js_bytes = f.read()

    injected_index = False
    added_ru_js = False

    with zipfile.ZipFile(src_apk, "r") as zin, zipfile.ZipFile(
        out_unsigned_apk, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6
    ) as zout:
        for item in zin.infolist():
            name = item.filename
            if is_old_sig(name):
                continue

            data = zin.read(name)

            if name == "assets/web/index.html":
                data = patch_index_html(data)
                injected_index = True
            elif name == "assets/web/generated/patches/ru_i18n.js":
                data = ru_js_bytes
                added_ru_js = True

            new_info = zipfile.ZipInfo(filename=name, date_time=item.date_time)
            new_info.compress_type = item.compress_type
            new_info.external_attr = item.external_attr
            write_aligned_entry(zout, new_info, data)

        if not added_ru_js:
            ru_info = zipfile.ZipInfo(
                filename="assets/web/generated/patches/ru_i18n.js",
                date_time=(2026, 12, 23, 12, 0, 0),
            )
            ru_info.compress_type = zipfile.ZIP_DEFLATED
            ru_info.external_attr = 0o644 << 16
            write_aligned_entry(zout, ru_info, ru_js_bytes)
            added_ru_js = True

    if not injected_index:
        raise RuntimeError("assets/web/index.html was not found in source APK!")

    print(f"Repacked unsigned aligned APK: {out_unsigned_apk} ({os.path.getsize(out_unsigned_apk):,} bytes)")
    verify_alignment(out_unsigned_apk)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(f"Usage: {sys.argv[0]} <src.apk> <ru_i18n.js> <out_unsigned.apk>", file=sys.stderr)
        sys.exit(1)
    repack(sys.argv[1], sys.argv[2], sys.argv[3])
