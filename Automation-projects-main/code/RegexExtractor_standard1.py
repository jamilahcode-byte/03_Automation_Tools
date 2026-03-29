import re
import sys
from datetime import datetime

class RegexExtractor:
    """
    A versatile class to extract emails, phones, URLs, and custom patterns from text.
    """

    def __init__(self, text):
        self.text = text

    def extract_emails(self):
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = set(re.findall(pattern, self.text))
        return emails

    def extract_phones(self):
        pattern = r'\+?\d[\d\s.-]{7,}\d'
        phones =  set(re.findall(pattern, self.text))
        return phones

    def extract_urls(self):
        pattern = r'https?://[^\s]+'
        urls = set(re.findall(pattern, self.text))
        return urls

    def extract_custom(self, pattern):
        try:
            return re.findall(pattern, self.text)
        except re.error as e:
            print(f"❌ Invalid regex pattern: {e}")
            return []


def save_log(summary):
    """Save extraction summary to a log file."""
    with open("extractor_log.txt", "a", encoding="utf-8") as log:
        log.write("\n=== Extraction Report ===\n")
        log.write(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        for k, v in summary.items():
            log.write(f"{k}: {v}\n")
        log.write("=" * 40 + "\n")


def main():
    print("🔍 Welcome to the Regex Extractor Tool")
    print("=" * 40)
    print(" REGEX EXTRACTOR TOOLS ".center(40, "="))
    print("=" * 40)
    print("\nType or paste your text below (press Enter twice to finish): ")

    # Get multiline input
    lines = []
    while True:
        line = input()
        if not line:
            break
        lines.append(line)
    text = " ".join(lines)

    if not text.strip():
        print("❌ Error: Empty text! Please provide input.")
        sys.exit()

    extractor = RegexExtractor(text)
    summary = {"Emails": 0, "Phones": 0, "URLs": 0, "Custom Matches": 0}
    
    while True:
        print("\nWhat would you like to extract?")
        print("1. Emails\n2. Phone numbers\n3. URLs\n4. Custom pattern\n5. View Summary\n6. Exit")
        choice = input("👉 Enter choice (1–6): ")

        if choice == "1":
            result = extractor.extract_emails()
            summary["Emails"] = len(result)
            print("\n📧 Emails found:", result or "None")

        elif choice == "2":
            result = extractor.extract_phones()
            summary["Phones"] = len(result)
            print("\n📞 Phone numbers found:", result or "None")

        elif choice == "3":
            result = extractor.extract_urls()
            summary["URLs"] = len(result)
            print("\n🌐 URLs found:", result or "None")

        elif choice == "4":
            pattern = input("Enter your custom regex pattern: ")
            result = extractor.extract_custom(pattern)
            summary["Custom Matches"] = len(result)
            print("\n🎯 Custom matches found:", result or "None")

        elif choice == "5":
            print("\n📊 Extraction Summary:")
            for k, v in summary.items():
                print(f" - {k}: {v} found")
            save_choice = input("💾 Save this report to log? (y/n): ").lower()
            if save_choice == "y":
                save_log(summary)
                print("✅ Report saved to 'extractor_log.txt'")

        elif choice == "6":
            print("👋 Thank you for using Regex Extractor Pro!")
            save_log(summary)
            break
        else:
            print("❌ Invalid choice, please try again.")

if __name__ == "__main__":
    main()