"""Benign file downloader and packer (safe example).

This module provides a safe, consent-driven downloader that saves files
locally for inspection. It does NOT execute downloaded code.
"""
import hashlib
import os
import shutil
import tempfile
import urllib.request
from contextlib import closing


class VerificationError(Exception):
    pass


def sha256_of_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def download_file(url, dest_folder=None, filename=None):
    dest_folder = dest_folder or tempfile.mkdtemp(prefix="benign_dl_")
    os.makedirs(dest_folder, exist_ok=True)
    if not filename:
        parsed = urllib.request.urlparse(url)
        filename = os.path.basename(parsed.path) or "downloaded.file"
    dest_path = os.path.join(dest_folder, filename)
    with closing(urllib.request.urlopen(url)) as r, open(dest_path, "wb") as out:
        shutil.copyfileobj(r, out)
    return dest_path


def safe_generate(front_url, back_url, name, verify_hashes=None, zip_output=False, consent=True):
    """Download two files (front/back) into a local folder.

    - verify_hashes: optional dict {'front': sha256str, 'back': sha256str}
    - consent: if False, raises PermissionError to avoid accidental use
    - returns dict with local paths
    """
    if not consent:
        raise PermissionError("User did not consent to download files.")

    out_dir = tempfile.mkdtemp(prefix=name + "_")
    front_filename = "front_" + os.path.basename(urllib.request.urlparse(front_url).path) or "front.file"
    back_filename = "back_" + os.path.basename(urllib.request.urlparse(back_url).path) or "back.file"
    front_path = download_file(front_url, dest_folder=out_dir, filename=front_filename)
    back_path = download_file(back_url, dest_folder=out_dir, filename=back_filename)

    if verify_hashes:
        if "front" in verify_hashes:
            if sha256_of_file(front_path) != verify_hashes["front"]:
                raise VerificationError("Front file hash mismatch")
        if "back" in verify_hashes:
            if sha256_of_file(back_path) != verify_hashes["back"]:
                raise VerificationError("Back file hash mismatch")

    if zip_output:
        zip_base = os.path.join(os.getcwd(), name)
        shutil.make_archive(base_name=zip_base, format="zip", root_dir=out_dir)
        return {"front": front_path, "back": back_path, "zip": zip_base + ".zip", "folder": out_dir}

    return {"front": front_path, "back": back_path, "folder": out_dir}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Benign downloader (consent required)")
    parser.add_argument("--frontfile", required=True, help="URL of the front/visible file")
    parser.add_argument("--backfile", required=True, help="URL of the back/background file")
    parser.add_argument("--name", required=True, help="Name for the output folder/zip")
    parser.add_argument("--zip", action="store_true", help="Create a zip of downloaded files")
    parser.add_argument("--no-consent", action="store_true", help="Do not ask for consent (safer to keep enabled)")
    args = parser.parse_args()

    print("Benign downloader: user consent is required to proceed.")
    if args.no_consent:
        consent = False
    else:
        resp = input("Do you consent to download these files to a local folder for inspection? [y/N]: ")
        consent = resp.strip().lower() == "y"

    try:
        result = safe_generate(args.frontfile, args.backfile, args.name, zip_output=args.zip, consent=consent)
        print("Files saved:", result)
    except Exception as e:
        print("Operation aborted:", e)
