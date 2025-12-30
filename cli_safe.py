"""Simple CLI wrapper for the benign downloader."""
import argparse
from benign_generator import safe_generate, VerificationError


def main():
    parser = argparse.ArgumentParser(description="Safe downloader CLI")
    parser.add_argument("--frontfile", required=True)
    parser.add_argument("--backfile", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--zip", action="store_true")
    parser.add_argument("--no-consent", action="store_true")
    parser.add_argument("--verify-front", help="Optional SHA256 for front file")
    parser.add_argument("--verify-back", help="Optional SHA256 for back file")
    args = parser.parse_args()

    consent = False if args.no_consent else (input("Do you consent? [y/N]: ").strip().lower() == "y")

    verify = {}
    if args.verify_front:
        verify["front"] = args.verify_front
    if args.verify_back:
        verify["back"] = args.verify_back

    try:
        result = safe_generate(args.frontfile, args.backfile, args.name, verify_hashes=verify or None, zip_output=args.zip, consent=consent)
        print("Done.")
        print(result)
    except VerificationError as e:
        print("Verification failed:", e)
    except PermissionError as e:
        print("Consent required:", e)
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
