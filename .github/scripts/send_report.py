import os
import smtplib
from email.message import EmailMessage

REPORT_FILES = ["flake8-report.txt", "bandit-report.txt"]


def main():
    user = os.environ["EMAIL_USER"]
    password = os.environ["EMAIL_APP_PASSWORD"]
    recipient = os.environ["EMAIL_TO"]

    repo = os.environ.get("GITHUB_REPOSITORY", "repo")
    run_url = (
        f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/"
        f"{repo}/actions/runs/{os.environ.get('GITHUB_RUN_ID', '')}"
    )

    message = EmailMessage()
    message["Subject"] = f"Code quality and security report: {repo}"
    message["From"] = user
    message["To"] = recipient
    message.set_content(
        f"Scan finished for {repo}.\n"
        f"Reports are attached.\n"
        f"Pipeline run: {run_url}\n"
    )

    for name in REPORT_FILES:
        if os.path.exists(name):
            with open(name, "rb") as file:
                message.add_attachment(
                    file.read(), maintype="text", subtype="plain", filename=name
                )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(user, password)
        server.send_message(message)
    print("Email sent.")


if __name__ == "__main__":
    main()