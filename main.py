import requests

def fetch_repo_info(repo_url):
    try:
        parts = repo_url.strip().split("/")
        owner = parts[-2]
        repo = parts[-1]

        api = f"https://api.github.com/repos/{owner}/{repo}"
        response = requests.get(api)

        if response.status_code != 200:
            print("Invalid repository link")
            return None

        return response.json()

    except:
        print("Error processing URL")
        return None


def generate_score(repo):
    score = 40

    if repo["stargazers_count"] > 30:
        score += 20
    if repo["forks_count"] > 10:
        score += 15
    if repo["open_issues_count"] < 15:
        score += 15
    if repo["watchers_count"] > 20:
        score += 10

    return min(score, 100)


def display_report(repo):
    score = generate_score(repo)

    print("\n===== Repository Audit Report =====")
    print("Name:", repo["name"])
    print("Owner:", repo["owner"]["login"])
    print("Stars:", repo["stargazers_count"])
    print("Forks:", repo["forks_count"])
    print("Open Issues:", repo["open_issues_count"])
    print("Watchers:", repo["watchers_count"])
    print("Score:", score, "/100")


if __name__ == "__main__":
    link = input("Enter GitHub Repository URL: ")
    repo_data = fetch_repo_info(link)

    if repo_data:
        display_report(repo_data)
