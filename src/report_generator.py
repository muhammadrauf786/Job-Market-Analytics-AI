import pandas as pd
import argparse
from src.job_scraper import JobScraper
from src.skill_extractor import SkillExtractor

def main():
    parser = argparse.ArgumentParser(description="Job Market Analytics AI")
    parser.add_argument("--keyword", type=str, default="Software Engineer", help="Job title to search")
    parser.add_argument("--pages", type=int, default=2, help="Pages to scrape")
    args = parser.parse_args()

    print(f"Starting Job Market Scraper for '{args.keyword}'...")
    scraper = JobScraper(args.keyword, args.pages)
    jobs = scraper.scrape()
    
    if not jobs:
        print("No jobs scraped.")
        return

    print(f"Scraped {len(jobs)} jobs. Extracting skills with AI...")
    extractor = SkillExtractor()
    
    batch_size = 10
    all_skills = []
    
    for i in range(0, len(jobs), batch_size):
        batch = jobs[i:i+batch_size]
        extracted = extractor.extract_skills_batch(batch)
        for skill_list in extracted:
            all_skills.extend(skill_list)

    if not all_skills:
        print("No skills extracted.")
        return
        
    print("Generating frequency report...")
    all_skills = [s.strip().lower() for s in all_skills]
    
    df = pd.DataFrame(all_skills, columns=["Skill"])
    freq_df = df["Skill"].value_counts().reset_index()
    freq_df.columns = ["Skill", "Frequency"]
    
    output_file = f"{args.keyword.replace(' ', '_')}_skills_report.csv"
    freq_df.to_csv(output_file, index=False)
    
    print("\n--- Top 10 Requested Skills ---")
    print(freq_df.head(10).to_string(index=False))
    print(f"\nSaved full report to {output_file}")

if __name__ == "__main__":
    main()
