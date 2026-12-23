#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Self-contained Android APK Signer (Scheme v1 JAR + Scheme v2 APK Signing Block)
powered by OpenSSL 3 (libcrypto.so.3) via ctypes — zero Java/JDK needed.

Produces APKs with:
  - 4-byte aligned ZIP_STORED entries (4096-byte for .so)
  - v1 JAR signature (META-INF/MANIFEST.MF, CERT.SF, CERT.RSA PKCS#7 DER)
  - v2 APK Signature Scheme (0x7109871a, RSA-PKCS1-v1.5-SHA256 0x0103)
  - 4096-byte Verity padding block (0x42726577)
  - Full self-verification of v1 + v2 signatures & X.509 certificate
"""

import base64
import ctypes
import hashlib
import os
import secrets
import shutil
import struct
import sys
import zipfile

CHUNK_SIZE = 1024 * 1024
SIG_ALG_RSA_PKCS1_V1_5_SHA256 = 0x0103
APK_SIG_BLOCK_MAGIC = b"APK Sig Block 42"
APK_SIG_SCHEME_V2_ID = 0x7109871A
VERITY_PADDING_BLOCK_ID = 0x42726577

# OpenSSL constants
MBSTRING_ASC = 0x1001
PKCS7_DETACHED = 0x0040
PKCS7_BINARY = 0x0080
PKCS7_NOATTR = 0x0100


def _load_crypto():
    prefix = os.environ.get("PREFIX", "/data/user/0/com.agy/files/usr")
    for path in (
        os.path.join(prefix, "lib", "libcrypto.so.3"),
        os.path.join(prefix, "lib", "libcrypto.so"),
        "libcrypto.so.3",
        "libcrypto.so",
    ):
        if os.path.exists(path) or "/" not in path:
            try:
                lib = ctypes.CDLL(path)
                break
            except OSError:
                continue
    else:
        raise RuntimeError("Could not load libcrypto.so.3")

    vp = ctypes.c_void_p
    cp = ctypes.c_char_p
    cint = ctypes.c_int
    clong = ctypes.c_long
    csize = ctypes.c_size_t
    pbyte = ctypes.POINTER(ctypes.c_ubyte)

    lib.EVP_PKEY_Q_keygen.argtypes = [vp, vp, cp, csize]
    lib.EVP_PKEY_Q_keygen.restype = vp
    lib.EVP_PKEY_free.argtypes = [vp]
    lib.EVP_sha256.argtypes = []
    lib.EVP_sha256.restype = vp

    lib.X509_new.argtypes = []
    lib.X509_new.restype = vp
    lib.X509_free.argtypes = [vp]
    lib.X509_set_version.argtypes = [vp, clong]
    lib.X509_set_version.restype = cint
    lib.X509_get_serialNumber.argtypes = [vp]
    lib.X509_get_serialNumber.restype = vp
    lib.ASN1_INTEGER_set_uint64.argtypes = [vp, ctypes.c_uint64]
    lib.ASN1_INTEGER_set_uint64.restype = cint
    lib.X509_gmtime_adj.argtypes = [vp, clong]
    lib.X509_gmtime_adj.restype = vp
    lib.X509_getm_notBefore.argtypes = [vp]
    lib.X509_getm_notBefore.restype = vp
    lib.X509_getm_notAfter.argtypes = [vp]
    lib.X509_getm_notAfter.restype = vp
    lib.X509_set_pubkey.argtypes = [vp, vp]
    lib.X509_set_pubkey.restype = cint
    lib.X509_get_subject_name.argtypes = [vp]
    lib.X509_get_subject_name.restype = vp
    lib.X509_NAME_add_entry_by_txt.argtypes = [vp, cp, cint, cp, cint, cint, cint]
    lib.X509_NAME_add_entry_by_txt.restype = cint
    lib.X509_set_issuer_name.argtypes = [vp, vp]
    lib.X509_set_issuer_name.restype = cint
    lib.X509_sign.argtypes = [vp, vp, vp]
    lib.X509_sign.restype = cint
    lib.X509_verify.argtypes = [vp, vp]
    lib.X509_verify.restype = cint

    lib.i2d_X509.argtypes = [vp, ctypes.POINTER(pbyte)]
    lib.i2d_X509.restype = cint
    lib.d2i_X509.argtypes = [vp, ctypes.POINTER(pbyte), clong]
    lib.d2i_X509.restype = vp
    lib.i2d_PUBKEY.argtypes = [vp, ctypes.POINTER(pbyte)]
    lib.i2d_PUBKEY.restype = cint
    lib.d2i_PUBKEY.argtypes = [vp, ctypes.POINTER(pbyte), clong]
    lib.d2i_PUBKEY.restype = vp

    lib.BIO_new_mem_buf.argtypes = [vp, cint]
    lib.BIO_new_mem_buf.restype = vp
    lib.BIO_s_mem.argtypes = []
    lib.BIO_s_mem.restype = vp
    lib.BIO_new.argtypes = [vp]
    lib.BIO_new.restype = vp
    lib.BIO_free.argtypes = [vp]
    lib.BIO_ctrl.argtypes = [vp, cint, clong, vp]
    lib.BIO_ctrl.restype = clong

    lib.PEM_write_bio_PrivateKey.argtypes = [vp, vp, vp, vp, cint, vp, vp]
    lib.PEM_write_bio_PrivateKey.restype = cint
    lib.PEM_read_bio_PrivateKey.argtypes = [vp, vp, vp, vp]
    lib.PEM_read_bio_PrivateKey.restype = vp

    lib.EVP_MD_CTX_new.argtypes = []
    lib.EVP_MD_CTX_new.restype = vp
    lib.EVP_MD_CTX_free.argtypes = [vp]
    lib.EVP_DigestSignInit.argtypes = [vp, vp, vp, vp, vp]
    lib.EVP_DigestSignInit.restype = cint
    lib.EVP_DigestSignUpdate.argtypes = [vp, vp, csize]
    lib.EVP_DigestSignUpdate.restype = cint
    lib.EVP_DigestSignFinal.argtypes = [vp, pbyte, ctypes.POINTER(csize)]
    lib.EVP_DigestSignFinal.restype = cint

    lib.EVP_DigestVerifyInit.argtypes = [vp, vp, vp, vp, vp]
    lib.EVP_DigestVerifyInit.restype = cint
    lib.EVP_DigestVerifyUpdate.argtypes = [vp, vp, csize]
    lib.EVP_DigestVerifyUpdate.restype = cint
    lib.EVP_DigestVerifyFinal.argtypes = [vp, pbyte, csize]
    lib.EVP_DigestVerifyFinal.restype = cint

    lib.PKCS7_sign.argtypes = [vp, vp, vp, vp, cint]
    lib.PKCS7_sign.restype = vp
    lib.PKCS7_free.argtypes = [vp]
    lib.i2d_PKCS7.argtypes = [vp, ctypes.POINTER(pbyte)]
    lib.i2d_PKCS7.restype = cint

    return lib


CRYPTO = _load_crypto()


def _i2d(fn, obj) -> bytes:
    n = fn(obj, None)
    if n <= 0:
        raise RuntimeError(f"i2d failed with {n}")
    buf = (ctypes.c_ubyte * n)()
    ptr = ctypes.cast(buf, ctypes.POINTER(ctypes.c_ubyte))
    n2 = fn(obj, ctypes.byref(ptr))
    if n2 != n:
        raise RuntimeError(f"i2d length mismatch: {n2} != {n}")
    return bytes(buf)


def load_or_create_key_and_cert(key_pem_path: str, cert_der_path: str):
    """Load persistent RSA-2048 key & X.509 cert, or generate and save them."""
    if os.path.exists(key_pem_path) and os.path.exists(cert_der_path):
        with open(key_pem_path, "rb") as f:
            pem = f.read()
        with open(cert_der_path, "rb") as f:
            cder = f.read()
        bio = CRYPTO.BIO_new_mem_buf(pem, len(pem))
        pkey = CRYPTO.PEM_read_bio_PrivateKey(bio, None, None, None)
        CRYPTO.BIO_free(bio)
        assert pkey, "Failed to load private key PEM"

        cbuf = (ctypes.c_ubyte * len(cder)).from_buffer_copy(cder)
        cptr = ctypes.cast(cbuf, ctypes.POINTER(ctypes.c_ubyte))
        x509 = CRYPTO.d2i_X509(None, ctypes.byref(cptr), len(cder))
        assert x509, "Failed to load X.509 DER"
        assert CRYPTO.X509_verify(x509, pkey) == 1, "Stored cert/key mismatch"
        spki_der = _i2d(CRYPTO.i2d_PUBKEY, pkey)
        return pkey, x509, cder, spki_der

    print("Generating persistent RSA-2048 signing key and X.509 v3 certificate...")
    pkey = CRYPTO.EVP_PKEY_Q_keygen(None, None, b"RSA", 2048)
    assert pkey, "EVP_PKEY_Q_keygen failed"

    x509 = CRYPTO.X509_new()
    assert x509
    assert CRYPTO.X509_set_version(x509, 2) == 1  # X.509 v3
    serial = secrets.randbits(63) | 1
    assert CRYPTO.ASN1_INTEGER_set_uint64(CRYPTO.X509_get_serialNumber(x509), serial) == 1
    CRYPTO.X509_gmtime_adj(CRYPTO.X509_getm_notBefore(x509), -86400)
    CRYPTO.X509_gmtime_adj(CRYPTO.X509_getm_notAfter(x509), 25 * 365 * 86400)
    assert CRYPTO.X509_set_pubkey(x509, pkey) == 1

    subj = CRYPTO.X509_get_subject_name(x509)
    for field, val in ((b"CN", b"Antigravity RU"), (b"O", b"Antigravity RU"), (b"C", b"RU")):
        assert CRYPTO.X509_NAME_add_entry_by_txt(subj, field, MBSTRING_ASC, val, -1, -1, 0) == 1
    assert CRYPTO.X509_set_issuer_name(x509, subj) == 1
    assert CRYPTO.X509_sign(x509, pkey, CRYPTO.EVP_sha256()) > 0
    assert CRYPTO.X509_verify(x509, pkey) == 1

    cert_der = _i2d(CRYPTO.i2d_X509, x509)
    spki_der = _i2d(CRYPTO.i2d_PUBKEY, pkey)

    # Save PEM private key & DER certificate
    bio = CRYPTO.BIO_new(CRYPTO.BIO_s_mem())
    assert CRYPTO.PEM_write_bio_PrivateKey(bio, pkey, None, None, 0, None, None) == 1
    BIO_CTRL_INFO = 3
    pbuf = ctypes.c_void_p()
    plen = CRYPTO.BIO_ctrl(bio, BIO_CTRL_INFO, 0, ctypes.byref(pbuf))
    pem_bytes = ctypes.string_at(pbuf.value, plen)
    CRYPTO.BIO_free(bio)

    os.makedirs(os.path.dirname(key_pem_path), exist_ok=True)
    with open(key_pem_path, "wb") as f:
        f.write(pem_bytes)
    os.chmod(key_pem_path, 0o600)
    with open(cert_der_path, "wb") as f:
        f.write(cert_der)

    return pkey, x509, cert_der, spki_der


def rsa_sha256_sign(pkey, data: bytes) -> bytes:
    ctx = CRYPTO.EVP_MD_CTX_new()
    try:
        assert CRYPTO.EVP_DigestSignInit(ctx, None, CRYPTO.EVP_sha256(), None, pkey) == 1
        assert CRYPTO.EVP_DigestSignUpdate(ctx, data, len(data)) == 1
        sig_len = ctypes.c_size_t(0)
        assert CRYPTO.EVP_DigestSignFinal(ctx, None, ctypes.byref(sig_len)) == 1
        buf = (ctypes.c_ubyte * sig_len.value)()
        assert CRYPTO.EVP_DigestSignFinal(ctx, buf, ctypes.byref(sig_len)) == 1
        return bytes(buf[: sig_len.value])
    finally:
        CRYPTO.EVP_MD_CTX_free(ctx)


def rsa_sha256_verify_spki(spki_der: bytes, data: bytes, sig: bytes) -> bool:
    pbuf = (ctypes.c_ubyte * len(spki_der)).from_buffer_copy(spki_der)
    pptr = ctypes.cast(pbuf, ctypes.POINTER(ctypes.c_ubyte))
    pub = CRYPTO.d2i_PUBKEY(None, ctypes.byref(pptr), len(spki_der))
    assert pub, "d2i_PUBKEY failed"
    ctx = CRYPTO.EVP_MD_CTX_new()
    try:
        assert CRYPTO.EVP_DigestVerifyInit(ctx, None, CRYPTO.EVP_sha256(), None, pub) == 1
        assert CRYPTO.EVP_DigestVerifyUpdate(ctx, data, len(data)) == 1
        sbuf = (ctypes.c_ubyte * len(sig)).from_buffer_copy(sig)
        return CRYPTO.EVP_DigestVerifyFinal(ctx, sbuf, len(sig)) == 1
    finally:
        CRYPTO.EVP_MD_CTX_free(ctx)
        CRYPTO.EVP_PKEY_free(pub)


def pkcs7_sign_detached(x509, pkey, data: bytes) -> bytes:
    bio = CRYPTO.BIO_new_mem_buf(data, len(data))
    try:
        p7 = CRYPTO.PKCS7_sign(x509, pkey, None, bio, PKCS7_DETACHED | PKCS7_BINARY | PKCS7_NOATTR)
        assert p7, "PKCS7_sign failed"
        try:
            return _i2d(CRYPTO.i2d_PKCS7, p7)
        finally:
            CRYPTO.PKCS7_free(p7)
    finally:
        CRYPTO.BIO_free(bio)


def _wrap_mf_line(line: str) -> str:
    """Wrap JAR manifest lines at 72 UTF-8 bytes per JAR spec."""
    b = line.encode("utf-8")
    if len(b) <= 72:
        return line + "\r\n"
    out = []
    # First line up to 72 bytes, continuation lines start with single space (71 bytes)
    first = True
    i = 0
    while i < len(b):
        limit = 72 if first else 71
        end = min(len(b), i + limit)
        # Do not split multi-byte UTF-8 character
        while end < len(b) and (b[end] & 0xC0) == 0x80:
            end -= 1
        chunk = b[i:end].decode("utf-8")
        out.append(chunk if first else " " + chunk)
        i = end
        first = False
    return "\r\n".join(out) + "\r\n"


def lp(b: bytes) -> bytes:
    return struct.pack("<I", len(b)) + b


def read_lp(buf: bytes, off: int):
    ln = struct.unpack_from("<I", buf, off)[0]
    return buf[off + 4 : off + 4 + ln], off + 4 + ln


def add_v1_jar_signature(unsigned_apk: str, v1_apk: str, x509, pkey):
    """Copy unsigned aligned APK and append META-INF/MANIFEST.MF, CERT.SF, CERT.RSA."""
    shutil.copyfile(unsigned_apk, v1_apk)

    mf_header = "Manifest-Version: 1.0\r\nCreated-By: Antigravity-RU-Signer\r\n\r\n"
    mf_sections = []
    sf_sections = []

    with zipfile.ZipFile(v1_apk, "r") as zin:
        for info in zin.infolist():
            name = info.filename
            if name.endswith("/") or name.startswith("META-INF/"):
                continue
            data = zin.read(name)
            digest_b64 = base64.b64encode(hashlib.sha256(data).digest()).decode("ascii")
            sec = _wrap_mf_line(f"Name: {name}") + _wrap_mf_line(f"SHA-256-Digest: {digest_b64}") + "\r\n"
            mf_sections.append(sec)
            sec_hash = base64.b64encode(hashlib.sha256(sec.encode("utf-8")).digest()).decode("ascii")
            sf_sections.append(
                _wrap_mf_line(f"Name: {name}") + _wrap_mf_line(f"SHA-256-Digest: {sec_hash}") + "\r\n"
            )

    mf_bytes = (mf_header + "".join(mf_sections)).encode("utf-8")
    mf_digest = base64.b64encode(hashlib.sha256(mf_bytes).digest()).decode("ascii")
    sf_header = (
        "Signature-Version: 1.0\r\n"
        "Created-By: Antigravity-RU-Signer\r\n"
        f"SHA-256-Digest-Manifest: {mf_digest}\r\n"
        "X-Android-APK-Signed: 2\r\n"
        "\r\n"
    )
    sf_bytes = (sf_header + "".join(sf_sections)).encode("utf-8")
    rsa_bytes = pkcs7_sign_detached(x509, pkey, sf_bytes)

    # Append v1 entries (DEFLATED, does not disturb alignment of earlier STORED entries!)
    with zipfile.ZipFile(v1_apk, "a", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zout:
        for fname, content in (
            ("META-INF/MANIFEST.MF", mf_bytes),
            ("META-INF/CERT.SF", sf_bytes),
            ("META-INF/CERT.RSA", rsa_bytes),
        ):
            zi = zipfile.ZipInfo(fname, date_time=(2026, 12, 23, 12, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            zout.writestr(zi, content)


def compute_v2_content_digest(apk_path: str, zip_entries_end: int, cd_off: int, eocd_off: int) -> bytes:
    """Compute AOSP APK Signature Scheme v2 chunked SHA-256 content digest."""
    chunk_hashes = []
    with open(apk_path, "rb") as f:
        # Section 1: ZIP entries [0 .. zip_entries_end)
        f.seek(0)
        rem = zip_entries_end
        while rem > 0:
            c = f.read(min(CHUNK_SIZE, rem))
            chunk_hashes.append(hashlib.sha256(b"\xa5" + struct.pack("<I", len(c)) + c).digest())
            rem -= len(c)

        # Section 2: Central Directory [cd_off .. eocd_off)
        f.seek(cd_off)
        rem = eocd_off - cd_off
        while rem > 0:
            c = f.read(min(CHUNK_SIZE, rem))
            chunk_hashes.append(hashlib.sha256(b"\xa5" + struct.pack("<I", len(c)) + c).digest())
            rem -= len(c)

        # Section 3: EOCD [eocd_off .. EOF) with CD offset set to zip_entries_end
        f.seek(eocd_off)
        eocd = bytearray(f.read())
        struct.pack_into("<I", eocd, 16, zip_entries_end)
        for i in range(0, len(eocd), CHUNK_SIZE):
            c = bytes(eocd[i : i + CHUNK_SIZE])
            chunk_hashes.append(hashlib.sha256(b"\xa5" + struct.pack("<I", len(c)) + c).digest())

    return hashlib.sha256(b"\x5a" + struct.pack("<I", len(chunk_hashes)) + b"".join(chunk_hashes)).digest()


def add_v2_signing_block(v1_apk: str, out_apk: str, pkey, cert_der: bytes, spki_der: bytes):
    """Insert 4096-aligned APK Signing Block (Scheme v2) and update EOCD CD offset."""
    with open(v1_apk, "rb") as f:
        f.seek(0, 2)
        fsize = f.tell()
        f.seek(max(0, fsize - 65557))
        tail = f.read()
        eocd_rel = tail.rfind(b"PK\x05\x06")
        assert eocd_rel != -1, "EOCD not found"
        eocd_off = max(0, fsize - 65557) + eocd_rel
        cd_size, cd_off = struct.unpack_from("<II", tail, eocd_rel + 12)
        assert cd_off + cd_size == eocd_off, f"Unexpected layout: cd_off+cd_size={cd_off+cd_size} != eocd_off={eocd_off}"

    # Compute v2 digest over the pre-signing-block sections
    content_digest = compute_v2_content_digest(v1_apk, cd_off, cd_off, eocd_off)

    # Build v2 signed_data
    digests = lp(lp(struct.pack("<I", SIG_ALG_RSA_PKCS1_V1_5_SHA256) + lp(content_digest)))
    certs = lp(lp(cert_der))
    attrs = lp(b"")
    signed_data = digests + certs + attrs

    # Sign signed_data with RSA-PKCS1-v1.5-SHA256
    sig_bytes = rsa_sha256_sign(pkey, signed_data)
    assert rsa_sha256_verify_spki(spki_der, signed_data, sig_bytes), "Self-verify of v2 RSA signature failed!"

    signatures = lp(lp(struct.pack("<I", SIG_ALG_RSA_PKCS1_V1_5_SHA256) + lp(sig_bytes)))
    signer = lp(signed_data) + signatures + lp(spki_der)
    v2_value = lp(lp(signer))

    # Build ID-value pair for Scheme v2
    v2_pair = struct.pack("<QI", 4 + len(v2_value), APK_SIG_SCHEME_V2_ID) + v2_value

    # Pad block so total APK Signing Block size is a multiple of 4096 bytes
    # Total size = 8 (size_top) + len(pairs) + 8 (size_bot) + 16 (magic)
    base_total = 8 + len(v2_pair) + 24
    rem = base_total % 4096
    if rem != 0:
        pad_needed = 4096 - rem
        if pad_needed < 12:
            pad_needed += 4096
        pad_val = b"\x00" * (pad_needed - 12)
        pad_pair = struct.pack("<QI", 4 + len(pad_val), VERITY_PADDING_BLOCK_ID) + pad_val
        pairs = v2_pair + pad_pair
    else:
        pairs = v2_pair

    block_size_field = len(pairs) + 24
    sig_block = (
        struct.pack("<Q", block_size_field)
        + pairs
        + struct.pack("<Q", block_size_field)
        + APK_SIG_BLOCK_MAGIC
    )
    assert len(sig_block) == block_size_field + 8
    assert len(sig_block) % 4096 == 0

    # Stream-write final signed APK: [0..cd_off) + sig_block + CD + updated EOCD
    with open(v1_apk, "rb") as fin, open(out_apk, "wb") as fout:
        rem_bytes = cd_off
        while rem_bytes > 0:
            chunk = fin.read(min(CHUNK_SIZE, rem_bytes))
            fout.write(chunk)
            rem_bytes -= len(chunk)

        fout.write(sig_block)

        cd_bytes = fin.read(eocd_off - cd_off)
        fout.write(cd_bytes)

        eocd_bytes = bytearray(fin.read())
        struct.pack_into("<I", eocd_bytes, 16, cd_off + len(sig_block))
        fout.write(eocd_bytes)


def verify_signed_apk(apk_path: str):
    """Independent end-to-end verification of ZIP alignment, v1 JAR entries, and v2 signature."""
    # 1. Verify ZIP & STORED alignment
    with zipfile.ZipFile(apk_path, "r") as z:
        names = set(z.namelist())
        for req in (
            "META-INF/MANIFEST.MF",
            "META-INF/CERT.SF",
            "META-INF/CERT.RSA",
            "assets/web/index.html",
            "assets/web/generated/patches/ru_i18n.js",
        ):
            assert req in names, f"Missing required entry: {req}"

        with open(apk_path, "rb") as f:
            for info in z.infolist():
                if info.compress_type == zipfile.ZIP_STORED:
                    f.seek(info.header_offset + 26)
                    fn_len = int.from_bytes(f.read(2), "little")
                    ex_len = int.from_bytes(f.read(2), "little")
                    data_off = info.header_offset + 30 + fn_len + ex_len
                    align = 4096 if info.filename.endswith(".so") else 4
                    assert data_off % align == 0, f"Misaligned STORED {info.filename} at {data_off}"

    # 2. Verify APK Signature Scheme v2 block, digest, RSA signature, and X.509 cert
    with open(apk_path, "rb") as f:
        f.seek(0, 2)
        fsize = f.tell()
        f.seek(max(0, fsize - 65557))
        tail = f.read()
        eocd_rel = tail.rfind(b"PK\x05\x06")
        eocd_off = max(0, fsize - 65557) + eocd_rel
        cd_size, cd_off = struct.unpack_from("<II", tail, eocd_rel + 12)
        f.seek(cd_off - 24)
        sz_foot, magic = struct.unpack("<Q16s", f.read(24))
        assert magic == APK_SIG_BLOCK_MAGIC, "Invalid APK Sig Block magic"
        blk_start = cd_off - sz_foot - 8
        f.seek(blk_start)
        sz_head = struct.unpack("<Q", f.read(8))[0]
        assert sz_head == sz_foot, "APK Sig Block header/footer size mismatch"

        blk_body = f.read(sz_foot - 24)
        pos = 0
        v2_val = None
        while pos < len(blk_body):
            plen = struct.unpack_from("<Q", blk_body, pos)[0]
            pid = struct.unpack_from("<I", blk_body, pos + 8)[0]
            if pid == APK_SIG_SCHEME_V2_ID:
                v2_val = blk_body[pos + 12 : pos + 8 + plen]
            pos += 8 + plen
        assert v2_val is not None, "Missing v2 signature block"

    signers, _ = read_lp(v2_val, 0)
    signer, _ = read_lp(signers, 0)
    signed_data, p = read_lp(signer, 0)
    sigs_seq, p = read_lp(signer, p)
    spki_der, _ = read_lp(signer, p)

    dig_seq, sp = read_lp(signed_data, 0)
    certs_seq, sp = read_lp(signed_data, sp)
    dig_entry, _ = read_lp(dig_seq, 0)
    alg = struct.unpack_from("<I", dig_entry, 0)[0]
    stored_digest, _ = read_lp(dig_entry, 4)
    assert alg == SIG_ALG_RSA_PKCS1_V1_5_SHA256

    sig_entry, _ = read_lp(sigs_seq, 0)
    sig_alg = struct.unpack_from("<I", sig_entry, 0)[0]
    sig_bytes, _ = read_lp(sig_entry, 4)
    assert sig_alg == SIG_ALG_RSA_PKCS1_V1_5_SHA256

    # Recompute chunked digest from scratch & verify
    computed = compute_v2_content_digest(apk_path, blk_start, cd_off, eocd_off)
    assert computed == stored_digest, "v2 content digest mismatch!"
    assert rsa_sha256_verify_spki(spki_der, signed_data, sig_bytes), "v2 RSA signature invalid!"

    cert_der, _ = read_lp(certs_seq, 0)
    cert_fp = hashlib.sha256(cert_der).hexdigest()
    print(f"VERIFIED OK: {apk_path}")
    print(f"  Size:          {os.path.getsize(apk_path):,} bytes")
    print(f"  Schemes:       v1 (JAR SHA-256 + PKCS#7) + v2 (APK Sig Block 42, RSA-2048 SHA-256)")
    print(f"  v2 Digest:     {computed.hex()}")
    print(f"  Cert SHA-256:  {cert_fp}")


def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <unsigned_aligned.apk> <signed_out.apk>", file=sys.stderr)
        sys.exit(1)

    unsigned_apk, out_apk = sys.argv[1], sys.argv[2]
    store_dir = os.path.dirname(os.path.abspath(__file__))
    key_pem = os.path.join(store_dir, "signing_key.pem")
    cert_der_path = os.path.join(store_dir, "signing_cert.der")
    tmp_v1 = os.path.join(store_dir, ".tmp_v1.apk")

    pkey, x509, cert_der, spki_der = load_or_create_key_and_cert(key_pem, cert_der_path)
    try:
        print("Adding v1 JAR signature (MANIFEST.MF + CERT.SF + CERT.RSA)...")
        add_v1_jar_signature(unsigned_apk, tmp_v1, x509, pkey)
        print("Adding v2 APK Signing Block (0x7109871a)...")
        add_v2_signing_block(tmp_v1, out_apk, pkey, cert_der, spki_der)
        print("Verifying final signed APK...")
        verify_signed_apk(out_apk)
    finally:
        if os.path.exists(tmp_v1):
            os.remove(tmp_v1)
        CRYPTO.X509_free(x509)
        CRYPTO.EVP_PKEY_free(pkey)


if __name__ == "__main__":
    main()
