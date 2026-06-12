from src.recommender import get_recommendations, get_skill_insights
from src.utils import export_recommendations

DATASET_PATH = "data/raw_skills.csv"
TOP_N = 3


def display_banner():
    print("=" * 70)
    print("  Tech Stack Recommender — Advanced Edition | DecodeLabs Project 3")
    print("=" * 70)
    print("   Features: TF-IDF + Cosine Similarity | Skill Gap Analysis | Learning Paths")
    print("-" * 70)


def get_user_input():
    print("\nEnter at least 3 skills you know (comma-separated).")
    print("Examples: Python, SQL, Docker, AWS, Machine_Learning\n")
    raw = input("Your skills: ")
    skills = [s.strip().lower() for s in raw.split(",") if s.strip()]

    if len(skills) < 3:
        print("\n⚠  Please enter at least 3 skills for accurate matching.")
        return get_user_input()

    return skills


def draw_progress_bar(percentage):
    """Draw an ASCII progress bar."""
    filled = int(percentage / 5)
    bar = "█" * filled + "░" * (20 - filled)
    return f"[{bar}] {percentage:.1f}%"


def format_skill(skill):
    """Format skill for display (replace underscores with spaces, capitalize)."""
    return skill.replace("_", " ").title()


def wrap_text(text, width=60, indent=20):
    """Wrap text to fit within terminal width with indentation."""
    words = text.split(", ")
    lines = []
    current_line = []
    current_length = indent
    
    for word in words:
        if current_length + len(word) + 2 > width:
            if current_line:
                lines.append(", ".join(current_line))
                current_line = [word]
                current_length = indent + len(word)
            else:
                lines.append(word)
        else:
            current_line.append(word)
            current_length += len(word) + 2
    
    if current_line:
        lines.append(", ".join(current_line))
    
    return ("\n" + " " * indent).join(lines)


def display_results(recommendations, user_skills):
    if not recommendations:
        return

    print(f"\nBased on your skills: {', '.join([format_skill(s) for s in user_skills])}")
    print(f"\nTop {len(recommendations)} Recommended Career Paths:\n")
    print("-" * 70)

    for rank, rec in enumerate(recommendations, start=1):
        score_percent = round(rec['score'] * 100, 2)
        confidence = rec['confidence']
        matched = [format_skill(s) for s in rec['matched_skills']] if rec['matched_skills'] else ["No direct match"]
        gap = rec['gap_analysis']
        
        print(f"  #{rank}  {rec['job_role']}")
        print(f"       Match Score   : {score_percent}%")
        print(f"       Confidence    : {draw_progress_bar(confidence)}")
        
        # Display matched skills with wrapping
        matched_str = ', '.join(matched)
        if len(matched_str) > 50:
            print(f"       Skills Matched: {wrap_text(matched_str)}")
        else:
            print(f"       Skills Matched: {matched_str} ({len(matched)} match{'es' if len(matched) != 1 else ''})")
        
        # Show skill gap with wrapping
        if gap['missing']:
            missing_preview_list = [format_skill(s) for s in gap['missing'][:5]]
            missing_preview = ', '.join(missing_preview_list)
            if len(gap['missing']) > 5:
                missing_preview += f" (+{len(gap['missing']) - 5} more)"
            if len(missing_preview) > 50:
                print(f"       Gap to Fill   : {wrap_text(missing_preview)}")
            else:
                print(f"       Gap to Fill   : {missing_preview}")
            print(f"       Completeness  : {100 - gap['gap_percentage']:.1f}%")
        
        # Show learning path
        learning = rec['learning_path']
        if learning['immediate_skills']:
            learn_next = ', '.join([format_skill(s) for s in learning['immediate_skills'][:2]])
            print(f"       Learn Next    : {learn_next}")
        
        print()

    print("-" * 70)


def display_skill_insights(user_skills):
    """Display advanced skill insights."""
    print("\n" + "=" * 70)
    print("  ADVANCED SKILL INSIGHTS")
    print("=" * 70)
    
    insights = get_skill_insights(user_skills, DATASET_PATH)
    
    print(f"\n Your Skill Profile Analysis:")
    print(f"   • Current skills are used in {insights['skill_frequency']} different roles")
    
    if insights['related_skills']:
        print(f"\n Complementary Skills to Learn (Most Recommended):")
        for i, skill in enumerate(insights['related_skills'][:5], 1):
            print(f"   {i}. {format_skill(skill)}")
    
    if insights['roles_with_your_skills']:
        print(f"\n Roles Already Aligned With Your Skills:")
        for i, role_info in enumerate(insights['roles_with_your_skills'][:3], 1):
            print(f"   {i}. {role_info['role']} ({role_info['matched_count']} matching skills)")
    
    print("\n" + "-" * 70)


def show_detailed_gap_analysis(recommendations):
    """Show detailed skill gap analysis for all recommendations."""
    print("\n" + "=" * 70)
    print("  DETAILED SKILL GAP ANALYSIS")
    print("=" * 70)
    
    for i, rec in enumerate(recommendations, 1):
        gap = rec['gap_analysis']
        matched_display = ', '.join([format_skill(s) for s in gap['matched']]) if gap['matched'] else 'None yet'
        missing_display = ', '.join([format_skill(s) for s in gap['missing']])
        
        print(f"\n{i}. {rec['job_role']}")
        
        # Wrap if too long
        if len(matched_display) > 60:
            print(f"   ✓ Skills You Have:")
            print(f"      {wrap_text(matched_display, width=60, indent=6)}")
        else:
            print(f"   ✓ Skills You Have: {matched_display}")
        
        if len(missing_display) > 60:
            print(f"   ✗ Skills to Acquire:")
            print(f"      {wrap_text(missing_display, width=60, indent=6)}")
        else:
            print(f"   ✗ Skills to Acquire: {missing_display}")
        
        print(f"   → Completion: {100 - gap['gap_percentage']:.1f}%")
    
    print("\n" + "-" * 70)


def show_learning_paths(recommendations):
    """Show detailed learning paths."""
    print("\n" + "=" * 70)
    print("  PERSONALIZED LEARNING PATHS")
    print("=" * 70)
    
    for i, rec in enumerate(recommendations, 1):
        path = rec['learning_path']
        print(f"\n Path to {rec['job_role']}:")
        
        print(f"   Step 1 - Learn These Skills First (Quick Wins):")
        for skill in path['immediate_skills']:
            print(f"      • {format_skill(skill)}")
        
        if path['intermediate_roles']:
            print(f"\n   Step 2 - Consider These Intermediate Roles (Stepping Stones):")
            for role_info in path['intermediate_roles']:
                print(f"      • {role_info['role']}")
        
        print(f"\n   Progress: {path['total_gap']} skills to master")
    
    print("\n" + "-" * 70)


def interactive_menu(recommendations, user_skills):
    """Interactive menu for core options."""
    while True:
        print("\n" + "=" * 70)
        print("  WHAT WOULD YOU LIKE TO DO?")
        print("=" * 70)
        print("  1. View detailed skill gap analysis")
        print("  2. Start a new search")
        print("  3. Exit")
        print("-" * 70)
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            show_detailed_gap_analysis(recommendations)
        elif choice == '2':
            return 'new_search'
        elif choice == '3':
            print("\nThank you for using Tech Stack Recommender! Good luck on your journey! 🚀")
            return 'exit'
        else:
            print("\n⚠ Invalid choice. Please enter 1-3.")


def main():
    display_banner()
    
    while True:
        user_skills = get_user_input()
        recommendations = get_recommendations(user_skills, DATASET_PATH, TOP_N)
        
        if recommendations:
            display_results(recommendations, user_skills)
            
            result = interactive_menu(recommendations, user_skills)
            if result == 'exit':
                break
        else:
            print("\nNo recommendations found. Please try different skills.\n")


if __name__ == "__main__":
    main()
