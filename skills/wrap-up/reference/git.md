# Git for wrap-up

Commands for steps 7 and the health check. Run them in the business folder.

## Leftover locks
Git writes lock files while it works. If a session stopped mid-command, a lock can remain and the next command fails with "File exists".
1. List them: `find .git -name '*.lock'`
2. If any exist, ask the owner whether another AI is working in the folder. Only one commit at a time.
3. If the owner says no, remove each lock one path at a time, then run `git status --short` to confirm git answers.

## The commit
```
git status --porcelain
git add -A
git commit -m "Wrap up YYYY-MM-DD: <one line>"
```
- One branch, no remote. Do not add a remote without the owner's decision: a remote is a new service holding the business's files.
- End the message with any attribution lines your AI tool asks for.
- Before the first commit in a folder, check for recordings, customer uploads and anything shaped like a credential. Report what you find and leave it out.

A starting .gitignore, one pattern per line:
```
.DS_Store
*.m4a  *.mp3  *.wav  *.aac  *.mp4  *.mov  *.webm
recordings/  uploads/  intake/
.env  .env.*  *.pem  *.key  *.p12  *secret*  *credential*  *password*
*.zip
```

## Health check after the commit
```
git status --porcelain      # must print nothing
find .git -name '*.lock'    # must find nothing
```

## History is permanent
A committed file survives its deletion. If something that should not be there was committed, stop and tell the owner. Do not try to rewrite history yourself.
