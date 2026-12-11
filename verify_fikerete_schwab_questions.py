# -*- coding: utf-8 -*-
"""
Strict Verification Audit for Fikerete Semma's Charles Schwab DBA Questions (Q01-Q30)
against technicalprompt.md rules.
"""

import re
from fikerete_schwab_questions_part1 import QUESTIONS_PART1
from fikerete_schwab_questions_part2 import QUESTIONS_PART2

ALL_QUESTIONS = QUESTIONS_PART1 + QUESTIONS_PART2

def run_audit():
    print("=" * 80)
    print("VERIFYING FIKERETE SEMMA (CHARLES SCHWAB) 30-QUESTION TECHNICAL PREP SUITE")
    print("=" * 80)

    assert len(ALL_QUESTIONS) == 30, f"Expected 30 questions, found {len(ALL_QUESTIONS)}"
    print(f"Total Questions Loaded: {len(ALL_QUESTIONS)} / 30\n")

    failed_words = []
    failed_bullets = []
    failed_bold = []
    word_counts = []

    for q in ALL_QUESTIONS:
        ans = q["answer"].strip()
        words = ans.split()
        wc = len(words)
        word_counts.append(wc)

        # Check word count >= 300
        if wc < 300:
            failed_words.append((q["id"], wc, q["title"]))

        # Check zero bullet points or numbered lists
        lines = ans.splitlines()
        has_bullet = False
        for line in lines:
            stripped = line.strip()
            if re.match(r"^[-*+]\s+", stripped) or re.match(r"^\d+\.\s+", stripped):
                has_bullet = True
                break
        if has_bullet:
            failed_bullets.append(q["id"])

        # Check bold emphasis exists
        if "**" not in ans:
            failed_bold.append(q["id"])

        status = "PASS" if wc >= 300 and not has_bullet and "**" in ans else "FAIL"
        print(f"  [{status}] {q['id']} ({wc} words) - {q['title'][:55]}")

    print("\n" + "=" * 80)
    print("AUDIT SUMMARY:")
    print("=" * 80)
    print(f"  Min Word Count:  {min(word_counts)} words")
    print(f"  Max Word Count:  {max(word_counts)} words")
    print(f"  Avg Word Count:  {sum(word_counts)/len(word_counts):.1f} words")
    print(f"  Under 300 Words: {len(failed_words)} -> {failed_words}")
    print(f"  Bullet Errors:   {len(failed_bullets)} -> {failed_bullets}")
    print(f"  Missing Bold:    {len(failed_bold)} -> {failed_bold}")

    if not failed_words and not failed_bullets and not failed_bold:
        print("\n  RESULT: ALL 30 QUESTIONS PASSED ALL AUDIT CHECKS WITH ZERO ERRORS!")
    else:
        print("\n  RESULT: AUDIT FAILED. Please fix flagged questions above.")
        exit(1)

if __name__ == "__main__":
    run_audit()
