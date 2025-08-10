# main.py

from app.ingestion.log_ingestion import ingest_logs
from app.embedding.log_embedding import embed_logs
from app.analyzer.log_analyzer import analyze_logs
from app.repo_scanner.repo_scanner import scan_repositories
from app.recommender.fix_recommender import recommend_fixes
from app.codeflow.code_flow_mapper import generate_code_flow
from app.dashboard.ui_launcher import launch_dashboard

def main():
    print("\n🚀 Starting AI Log Analysis and Fix Recommendation App\n")

    # Step 1: Ingest Logs
    log_files = ["sample_logs/app1_log.txt", "sample_logs/app2_log.txt"]
    parsed_logs = ingest_logs(log_files)

    # Step 2: Embed Logs
    embeddings = embed_logs(parsed_logs)

    # Step 3: Analyze Logs
    analysis_results = analyze_logs(parsed_logs)

    # Step 4: Scan Code Repositories
    repo_paths = [
        "sample_repos/ui_repo",
        "sample_repos/controller_repo",
        "sample_repos/service_repo"
    ]
    scanned_issues = scan_repositories(analysis_results, repo_paths)

    # Step 5: Recommend Fixes
    recommendations = recommend_fixes(scanned_issues, embeddings)

    # Step 6: Generate Code Flow Maps
    generate_code_flow(parsed_logs, repo_paths)

    # Step 7: Launch the UI Dashboard
    launch_dashboard(parsed_logs, analysis_results, recommendations)

    print("\n✅ Pipeline Complete. Dashboard launched.\n")

if __name__ == "__main__":
    main()
