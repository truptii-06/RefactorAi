# data/miner.py
import git
import re
import os
import shutil

def mine_refactoring_commits(repo_url, output_dir, limit=100):
    """Mines refactoring commits from a single repo."""
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)

    print(f"Cloning {repo_url}...")
    repo = git.Repo.clone_from(repo_url, output_dir)
    
    refactor_commits = []
    count = 0
    for commit in repo.iter_commits():
        if count >= limit:
            break
            
        # Look for commit messages indicating refactoring
        if re.search(r"refactor|cleanup|rename|simplify", commit.message, re.I):
            try:
                # Get the parent commit to compare before/after state
                parent_commit = commit.parents[0]
                
                # Iterate through file changes in the commit
                for diff in parent_commit.diff(commit):
                    if diff.change_type == 'M' and diff.a_path.endswith('.py'):
                        before_code = diff.a_blob.data_stream.read().decode('utf-8', 'ignore')
                        after_code = diff.b_blob.data_stream.read().decode('utf-8', 'ignore')
                        
                        # Store the before/after pair
                        refactor_commits.append({
                            "before": before_code,
                            "after": after_code,
                            "commit_id": commit.hexsha
                        })
                        count += 1
                        print(f"Found refactoring commit: {commit.hexsha}")
            except Exception as e:
                print(f"Could not process commit {commit.hexsha}: {e}")
                continue
                
    shutil.rmtree(output_dir)
    return refactor_commits

if __name__ == "__main__":
    # Example usage:
    # You would do this for many repositories to get a large dataset
    refactorings = mine_refactoring_commits(
        "https://github.com/requests/requests.git", 
        "temp_repo", 
        limit=50
    )
    # Save the data to a JSON file
    with open("data/refactoring_data.json", "w") as f:
        json.dump(refactorings, f, indent=4)
    print(f"Data mining complete. Found {len(refactorings)} refactorings.")