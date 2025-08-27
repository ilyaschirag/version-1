Perfect idea 👍 Practicing with real-world Git questions is the best way to prepare for interviews or assessments.
Here’s a list of practical Git questions + tasks you can try directly in a test repo on your machine:
________________________________________
🔹 Beginner-Level Practice
1.	Create a new Git repository locally and make your first commit.
2.	Create a new branch called feature-login and switch to it.
3.	Make changes in feature-login, commit them, and then merge them into main.
4.	Undo the last commit but keep the changes in the working directory.
5.	Stage only one file from multiple modified files, then commit.
6.	Show the difference between your working directory and the last commit.
________________________________________
🔹 Intermediate-Level Practice
7.	Push a branch named feature-dashboard to the remote repo.
8.	Set up tracking so that your local branch develop tracks origin/develop.
9.	Delete a local branch that is already merged into main.
10.	Delete a remote branch named hotfix.
11.	Resolve a merge conflict between two branches (main and feature-UI).
12.	Rebase feature-login branch on top of main branch.
13.	Clone a remote repository and list all available branches.
14.	Use git stash to save uncommitted work, then apply it back.
15.	Amend the last commit to change the commit message.
________________________________________
🔹 Advanced-Level Practice
16.	Create a lightweight tag and push it to the remote.
17.	Create an annotated tag and push it to the remote.
18.	Squash the last 3 commits into 1 commit.
19.	Revert a commit (not delete) that introduced a bug.
20.	Use git cherry-pick to apply a commit from feature-A into feature-B.
21.	Find the commit where a specific line of code was last changed (git blame).
22.	View the commit history of a specific file only.
23.	Create a pre-commit hook that prevents committing .log files.
24.	Configure a .gitignore file to ignore .env and node_modules/.
25.	Reset a branch to match exactly the state of origin/main.
________________________________________
🔹 Extra Challenge (Real-World Scenarios)
26.	You accidentally pushed sensitive info (passwords) in a commit. How do you remove it from history?
27.	Your teammate force-pushed changes to main. How do you sync your local branch safely?
28.	You want to contribute to an open-source repo. Fork it, clone it, create a branch, make changes, and push a Pull Request.
29.	Your feature branch is 10 commits ahead and 5 commits behind main. How do you update it properly before merging?
30.	Create a release branch from main, then merge hotfixes into both release and main (simulating Git Flow).
________________________________________
👉 Would you like me to turn these into a structured “Git Hands-On Assignment Sheet” (like step-by-step tasks with expected answers/commands) so you can practice like a real exam?
Perfect 👍 You want to go deeper into Git practice. I’ll give you a bigger pool of questions, mixing basic → intermediate → advanced → real-world scenario based. These will really sharpen your Git knowledge for interviews/tests.
________________________________________
🔹 More Practical Git Questions
✅ Basic Git
1.	What is the difference between git init and git clone? Try both in practice.
2.	How do you check the status of your working directory?
3.	How do you see the commit history with one line per commit?
4.	How do you show the last 2 commits?
5.	How do you see the difference between the staging area and the last commit?
________________________________________
✅ Branching & Merging
6.	Create a branch bugfix from main. Make 2 commits in it. Then merge it into main.
7.	What happens if you merge a branch with conflicts? Resolve them practically.
8.	What is the difference between git merge and git rebase? Try both with the same branches.
9.	How do you abort a merge in progress?
10.	Create a new branch feature-auth, push it to remote, and make it track origin/feature-auth.
________________________________________
✅ Remote Operations
11.	How do you add a remote repository to an existing local project?
12.	How do you rename a remote from origin to upstream?
13.	How do you fetch changes from remote without merging?
14.	How do you pull changes but rebase instead of merge?
15.	What’s the difference between git remote -v and git branch -r?
________________________________________
✅ Undoing & Cleaning
16.	How do you discard uncommitted changes in a file?
17.	How do you undo the last commit but keep changes staged?
18.	How do you reset a branch to match exactly origin/main?
19.	How do you remove untracked files from the working directory?
20.	What is the difference between git reset --soft, --mixed, and --hard? Try each.
________________________________________
✅ Stash & Tags
21.	How do you stash changes? Then apply them back.
22.	How do you create a stash with a custom message?
23.	How do you apply a stash and drop it at the same time?
24.	How do you create a lightweight tag? Push it.
25.	How do you create an annotated tag with message and author details?
________________________________________
✅ Logs & History
26.	How do you search commit messages containing the word “fix”?
27.	How do you find which commit introduced a specific line in a file?
28.	How do you see the commit graph visually in terminal?
29.	How do you list commits by a specific author?
30.	How do you show commits that modified a particular file?
________________________________________
✅ Collaboration
31.	Your teammate pushed changes to main. How do you sync your local branch?
32.	How do you fork a repo, make changes, and create a Pull Request?
33.	How do you fetch changes from another developer’s fork?
34.	How do you squash your 5 commits into 1 before pushing to remote?
35.	How do you sign your commits with GPG or SSH key?
________________________________________
✅ Advanced & Real-World
36.	You accidentally committed a password in .env. How do you remove it from history?
37.	How do you see which files were changed in the last commit?
38.	How do you cherry-pick a commit from one branch into another?
39.	How do you create a pre-commit hook that prevents committing .log files?
40.	How do you set up a .gitignore file and test it?
41.	Your branch is 7 commits ahead and 3 commits behind origin/main. How do you sync before merge?
42.	You made changes on main directly but wanted them on feature. How do you fix that?
43.	What is the difference between git revert and git reset? Try both.
44.	How do you bisect commits to find which commit introduced a bug?
45.	How do you configure global username & email vs per-repo username & email?
________________________________________
✅ CI/CD & Deployment Style
46.	How do you configure a post-receive hook to deploy code to a server?
47.	How do you reject pushes to main branch from server-side hooks?
48.	How do you enforce conventional commit messages with commit-msg hook?
49.	How do you set up GitHub Actions (or GitLab CI) to run tests on every push?
50.	How do you use git worktree to work on multiple branches simultaneously?
________________________________________
👉 That’s 50+ practice questions (added to the earlier 30 = 80 questions total for you).
Would you like me to create a full “answer sheet” with commands (like a mock exam solution key) so you can directly compare your answers while practicing?
 
Detailed answers to all 75 Git questions
Below are detailed, exam-ready answers for each of the 75 Git questions you asked. Each item contains the concept/command, what it does, examples, common pitfalls and best-practice notes. Read through, and practice the commands in a dummy repo.
________________________________________
1. What is Git, and why is it used?
Answer:
Git is a distributed version control system (DVCS) for tracking changes to files (usually source code). It allows multiple developers to collaborate, keep a history of changes, revert mistakes, create branches for features/experiments, and merge concurrent work. Key reasons to use Git:
•	Local full history: every clone is a full repository.
•	Cheap branching: branches are lightweight and encourage isolated work.
•	Efficient storage: content-addressable object store.
•	Powerful workflows: merge, rebase, cherry-pick, hooks, etc.
•	Collaboration: used with hosting services (GitHub/GitLab/Bitbucket) to share, review, CI/CD.
________________________________________
2. Difference between Git and GitHub/GitLab/Bitbucket
Answer:
•	Git: the VCS tool you run locally — commands like commit, branch, rebase.
•	GitHub/GitLab/Bitbucket: hosting platforms that store remote Git repos and add collaboration features (pull/merge requests, issue trackers, CI/CD, web UI). You use Git commands locally; the platforms provide remotes and extras.
________________________________________
3. What is a Version Control System (VCS)?
Answer:
A VCS records changes to files over time so you can recall specific versions later. It enables collaboration (multiple people editing the same project), history inspection, branching and merging, and safe experimentation.
________________________________________
4. What are the different types of VCS?
Answer:
•	Centralized VCS (e.g., SVN, CVS): single central server; clients check out from it.
•	Distributed VCS (e.g., Git, Mercurial): each developer has a full copy (history + commits). Git is distributed.
________________________________________
5. Explain the Git workflow (working directory, staging area, local repo, remote repo)
Answer:
•	Working directory: your current files you edit.
•	Staging area (Index): temporary area where you place files for the next commit (git add).
•	Local repo: .git directory that stores commits (history). Committing writes staged changes into the local repo.
•	Remote repo: shared repository on a server; you push local commits to share and pull to receive others’ commits.
Flow: edit → git add (stage) → git commit (local snapshot) → git push (share remotely).
________________________________________
6. What is .gitignore?
Answer:
A file containing patterns that tell Git which files/folders to ignore (not track). Typical uses: OS files, build artifacts, dependency caches, credentials. Example:
node_modules/
*.log
.env
dist/
Important: .gitignore prevents new tracking but does not untrack files already committed (use git rm --cached to stop tracking a file already committed).
________________________________________
7. What is .gitkeep and why is it used?
Answer:
Git does not track empty directories. A .gitkeep file is a common convention: add an empty file named .gitkeep inside a directory so Git tracks the directory. .gitkeep has no special meaning to Git — it's just a tracked placeholder.
________________________________________
8. What is the difference between local and remote repositories?
Answer:
•	Local repo: stored on your machine (contains .git and your working tree).
•	Remote repo: hosted on a server (GitHub/GitLab), referenced via URLs and remote names (e.g., origin). You push to and pull from remotes to sync changes.
________________________________________
9. Explain the Git three-tree architecture (Working Directory, Index, HEAD)
Answer:
•	Working Directory: current files you can edit.
•	Index (Staging area): snapshot of content that will be committed next.
•	HEAD: reference to the current commit (usually the tip of the current branch). When you commit, Git creates a new commit object pointing to the tree built from the index and updates HEAD to that commit.
________________________________________
10. What is the staging area in Git?
Answer:
The staging area (index) holds the snapshot of changes that will be included in the next commit. Commands:
•	git add file → stage file.
•	git status → shows staged vs. unstaged changes.
Staging allows building a commit selectively from multiple working files.
________________________________________
11. Command to initialize a new Git repository
Answer:
git init
Creates a new .git directory and initializes an empty repository. If you want a bare repo (for server), use git init --bare.
________________________________________
12. Command to clone a remote repository
Answer:
git clone <url>
Example:
git clone https://github.com/user/repo.git
Clone copies the remote repo, sets origin remote, and checks out the default branch.
________________________________________
13. Command to check the status of your repo
Answer:
git status
Shows untracked files, changes not staged, changes staged for commit, current branch, and if your branch is ahead/behind remote.
________________________________________
14. Command to add all files to staging
Answer:
git add .
or
git add -A
git add . stages new/modified/untracked files in the current directory. Be careful: it can add files you didn’t intend to. Use git add -p to stage hunks interactively.
________________________________________
15. Command to commit with a message
Answer:
git commit -m "Your commit message"
For more detailed messages:
git commit -v
To amend last commit:
git commit --amend -m "New message"
Amending rewrites history (use cautiously on pushed commits).
________________________________________
16. Command to see commit history in a simple one-line format
Answer:
git log --oneline
More useful:
git log --oneline --graph --decorate --all
This shows a compact, visual commit graph with branch names and tags.
________________________________________
17. Command to show differences between working directory and last commit
Answer:
•	Unstaged differences (working tree vs HEAD):
git diff
•	Differences staged for commit (index vs HEAD):
git diff --staged
•	Differences between two commits:
git diff commitA commitB
________________________________________
18. Command to configure Git username and email
Answer:
Global config (applies to all repos):
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
Per-repo config (run inside repo):
git config user.name "Your Name"
git config user.email "you@example.com"
________________________________________
19. Command to remove a file from staging but keep it in the working directory
Answer:
Older:
git reset HEAD <file>
New (recommended):
git restore --staged <file>
If you want to stop tracking and keep local file:
git rm --cached <file>
Then add to .gitignore if needed.
________________________________________
20. Command to undo the last commit but keep changes
Answer:
git reset --soft HEAD~1
This moves HEAD back one commit but leaves index and working tree intact (staged). If you want changes unstaged:
git reset --mixed HEAD~1   # default: unstage changes
Warning: If the commit was pushed, avoid reset on shared branches.
________________________________________
21. What is a branch in Git?
Answer:
A branch is a movable pointer (ref) to a commit. It represents an independent line of development. Branches allow isolated work (features/bugfixes) and easy merging.
________________________________________
22. How to create a new branch?
Answer:
git branch feature-name
This creates the branch but does not switch to it.
________________________________________
23. How to switch to another branch?
Answer:
Older:
git checkout branch-name
Newer (clearer):
git switch branch-name
If you have uncommitted changes that conflict, Git will prevent switching unless you stash or commit.
________________________________________
24. How to create and switch to a new branch in one command?
Answer:
git checkout -b feature-name
Or with modern command:
git switch -c feature-name
________________________________________
25. Command to list all branches
Answer:
•	Local branches:
git branch
•	Remote branches:
git branch -r
•	All branches:
git branch -a
________________________________________
26. Command to delete a branch (local and remote)
Answer:
•	Delete local branch (safe only if merged):
git branch -d feature-name
•	Force delete local branch:
git branch -D feature-name
•	Delete remote branch:
git push origin --delete feature-name
or
git push origin :feature-name
________________________________________
27. What is merging in Git?
Answer:
Merging integrates changes from one branch into another. Example: git checkout main && git merge feature merges feature into main. If histories diverged, Git creates a merge commit combining parents.
________________________________________
28. What is a fast-forward merge?
Answer:
When the branch to merge is a descendant of the target branch, Git can simply move the target branch pointer forward (no merge commit). Example:
A---B---C (main)
         \
          D---E (feature)
If main has not moved since branch creation, merging feature into main becomes fast-forward: main → E.
To force a merge commit even if fast-forward is possible:
git merge --no-ff feature
________________________________________
29. What is a three-way merge?
Answer:
When both branches have new commits since they diverged, Git performs a three-way merge: it uses the common ancestor, HEAD and the other branch to create a new merge commit that reconciles differences.
________________________________________
30. Difference between git merge and git rebase
Answer:
•	Merge: integrates branches by creating a merge commit; history shows branching. Safe for shared history.
•	Rebase: rewrites commits of one branch onto another, producing a linear history. Example:
git checkout feature
git rebase main
Rebase reapplies your commits onto main tip; it rewrites commit hashes. Do not rebase public commits (collaboration hazard) unless team coordinates. Use git pull --rebase to pull changes and replay local commits for a cleaner history.
________________________________________
31. What happens when you merge and conflicts occur? How to resolve them?
Answer:
•	Git marks conflicted files with conflict markers:
<<<<<<< HEAD
your changes
=======
incoming changes
>>>>>>> branch-name
•	Resolve manually: open file, edit to final desired content, remove markers.
•	Then:
git add <file>
git commit    # completes the merge
If using rebase, after resolving:
git rebase --continue
Tools: git mergetool or IDE conflict resolvers. Use git status to view unresolved files.
________________________________________
32. What is a detached HEAD?
Answer:
HEAD normally points to a branch name. Detached HEAD means HEAD points directly to a commit (e.g., you git checkout <commit-hash> or a tag). Committing in detached HEAD creates commits not pointed to by any branch and they may become orphaned. To keep them, create a branch:
git checkout -b keep-work
________________________________________
33. Command to add a remote repository
Answer:
git remote add origin https://github.com/username/repo.git
origin is the remote name (convention). You can add multiple remotes (e.g., upstream for original repo when forking).
________________________________________
34. Command to see all remote repos linked to your project
Answer:
git remote -v
Shows fetch/push URLs. git remote show origin gives more detail (branches, tracking).
________________________________________
35. Command to push local commits to the remote repository
Answer:
git push origin main
To set upstream the first time:
git push -u origin main
After that git push (without args) will push the current branch to upstream.
________________________________________
36. Command to pull changes from a remote repository
Answer:
git pull origin main
This does fetch + merge by default. To fetch only:
git fetch origin
To fetch and rebase:
git pull --rebase origin main
________________________________________
37. Difference between git fetch and git pull
Answer:
•	git fetch downloads objects and refs from remote but does not modify working tree; you can inspect and then merge manually.
•	git pull = git fetch + git merge (or --rebase); it immediately integrates remote changes into your current branch.
Use fetch when you want to review incoming changes first.
________________________________________
38. Difference between origin and upstream
Answer:
•	origin: default name for the repository you cloned from (commonly your fork or main remote).
•	upstream: conventionally used to refer to the original repository you forked from. Example workflow for collaborators/forkers:
git remote add upstream https://github.com/original/repo.git
git fetch upstream
git merge upstream/main
________________________________________
39. How to rename a remote?
Answer:
git remote rename oldname newname
Example:
git remote rename origin upstream
Verify with git remote -v.
________________________________________
40. How to remove a remote repo?
Answer:
git remote remove origin
(or git remote rm origin).
________________________________________
41. What is git stash?
Answer:
git stash temporarily saves (shelves) uncommitted changes in a stack-like list so you can switch branches or pull without committing unfinished work. It stores tracked file changes by default; with options you can include untracked/ignored files.
________________________________________
42. Command to stash changes
Answer (modern recommended):
git stash push -m "WIP message"
Old shorthand:
git stash
Include untracked files:
git stash push -u
________________________________________
43. Command to list all stashes
Answer:
git stash list
Shows entries like stash@{0}: WIP on main: <message>. Use git stash show -p stash@{0} to see patch.
________________________________________
44. Command to apply the most recent stash but keep it in stash list
Answer:
git stash apply
You can apply a specific stash: git stash apply stash@{2}. apply does not remove stash entry.
________________________________________
45. Command to apply and remove stash from list
Answer:
git stash pop
pop applies the most recent stash and removes it (stash@{0}). It can fail with conflicts and leave the stash if apply fails.
________________________________________
46. Command to drop a specific stash
Answer:
git stash drop stash@{0}
Removes the specified stash.
________________________________________
47. Command to clear all stashes
Answer:
git stash clear
Removes all stash entries (irreversible).
________________________________________
48. When would you use git stash in real-world scenarios?
Answer:
•	You’re mid-change, and need to switch to another branch quickly (e.g., to fix a bug).
•	You want to pull/checkout without committing a WIP.
•	Temporarily store incomplete work while experimenting.
After finishing the quick job, you git stash pop to restore changes.
________________________________________
49. Difference between git checkout -- file and git reset HEAD file
Answer:
•	git checkout -- file (deprecated in new syntax) or git restore file discards working-directory changes and resets the file to HEAD version (it affects working tree).
•	git reset HEAD file (or git restore --staged file) removes the file from the staging area (unstages) but keeps working directory changes intact. So:
o	To unstage but keep your edits: git restore --staged file
o	To discard edits: git restore file
________________________________________
50. What is the difference between git reset and git revert?
Answer:
•	git reset: moves branch pointer (HEAD) to another commit and optionally updates index/working tree. It rewrites history (dangerous for pushed commits). Modes: --soft, --mixed (default), --hard.
•	git revert: creates a new commit that undoes the changes introduced by a specified commit. Safe for public branches since it does not rewrite history. Example:
git revert <commit-hash>
________________________________________
51. Difference between git reset --soft, --mixed, and --hard
Answer:
Assume git reset <mode> <commit> moves HEAD to <commit>:
•	--soft: move HEAD; keep index and working tree as-is (changes remain staged). Use to uncommit but keep staged changes.
•	--mixed (default): move HEAD; keep working tree changes but unstage them (index updated to match HEAD).
•	--hard: move HEAD and update index and working tree to match the specified commit — discard any uncommitted changes. Dangerous: data loss unless recovered via reflog.
________________________________________
52. Command to undo the last commit but keep changes
Answer:
git reset --soft HEAD~1
This moves branch back one commit and leaves your changes staged.
If you want changes unstaged:
git reset --mixed HEAD~1
________________________________________
53. Command to permanently remove the last commit
Answer:
Local (dangerous):
git reset --hard HEAD~1
If already pushed and you still force history rewrite (coordination required):
git push --force-with-lease origin main
Prefer git revert if the commit is shared.
________________________________________
54. How do you undo changes to a tracked file?
Answer:
•	To discard working-directory changes and restore file from HEAD:
git restore <file>
(older: git checkout -- <file>)
•	To unstage changes but keep edits:
git restore --staged <file>
•	To remove file from git but keep it locally:
git rm --cached <file>
________________________________________
55. What happens when you run git revert HEAD?
Answer:
Git creates a new commit that inverses the changes introduced by HEAD (the most recent commit). The original commit stays in history; revert adds a new commit that undoes it. This is safe for shared branches; no history rewriting.
________________________________________
56. What is a Git tag?
Answer:
A tag is a named pointer to a specific commit, commonly used to mark releases (v1.0). Tags are not moved after creation (unlike branches which move as commits are added).
________________________________________
57. Difference between lightweight and annotated tags
Answer:
•	Lightweight tag: simple pointer to a commit (no metadata). Created with git tag v1.0.
•	Annotated tag: an object containing tagger name, date, message and optionally GPG signature. Created with:
git tag -a v1.0 -m "release v1.0"
Annotated tags are recommended for releases since they store metadata.
________________________________________
58. Command to create a tag
Answer:
•	Lightweight:
git tag v1.0
•	Annotated:
git tag -a v1.0 -m "v1.0 release"
________________________________________
59. Command to push a tag to remote
Answer:
Push a single tag:
git push origin v1.0
Push all tags:
git push origin --tags
________________________________________
60. Command to list all tags
Answer:
git tag
For details:
git show v1.0
________________________________________
61. Command to delete a tag (local and remote)
Answer:
•	Delete local tag:
git tag -d v1.0
•	Delete remote tag:
git push origin --delete v1.0
(or git push origin :refs/tags/v1.0)
________________________________________
62. How do multiple developers work on the same project with Git?
Answer:
Typical workflow:
1.	Clone the remote repo.
2.	Create a branch for your work (feature/fix).
3.	Make small commits with meaningful messages.
4.	Pull (fetch+rebase or merge) regularly to stay up-to-date.
5.	Push branch to remote.
6.	Open a Pull Request / Merge Request on hosting platform for review.
7.	Address comments, rebase/squash if required, then merge according to project policy.
Use protected branches and CI to keep main stable. Communicate before force-pushing.
________________________________________
63. What is a merge conflict? How do you resolve it?
Answer:
A merge conflict occurs when Git cannot automatically reconcile differences in the same part of a file from two branches. Resolve by:
•	Opening the file, locating markers (<<<<<<<, =======, >>>>>>>).
•	Edit to produce correct combined content and remove markers.
•	Stage resolved files: git add <file>.
•	Finish merge: git commit (if merge) or git rebase --continue (if rebase).
Helpful commands: git status, git diff, git mergetool.
________________________________________
64. What is a pull request (PR) and is it part of Git?
Answer:
A Pull Request (PR) is a feature of hosting services (GitHub/GitLab/Bitbucket) — not a Git command. A PR is a request to merge one branch into another, accompanied by code review, comments, and CI checks. It’s a collaboration and review mechanism built on top of Git.
________________________________________
65. What are best practices for collaborating using Git?
Answer:
•	Use small, focused commits.
•	Write clear commit messages (summary + optional body).
•	Use feature branches, avoid committing directly to main.
•	Pull (or fetch+rebase) often to reduce conflicts.
•	Use PRs and code review.
•	Protect main with branch protections.
•	Avoid force-pushing to shared branches; if necessary, coordinate.
•	Use CI, tests, and pre-commit hooks.
•	Keep secrets out of repo (.gitignore, secret management).
________________________________________
66. What is the difference between forking and cloning a repository?
Answer:
•	Fork: create a copy of someone else’s repo on hosting platform into your own account (server-side). Useful for contributing to open-source.
•	Clone: make a local copy of a repo (client-side). You can clone from any remote (including your fork). Typical flow: fork upstream → clone your fork → add upstream remote → make changes → push to your fork → create PR to upstream.
________________________________________
67. What is cherry-picking in Git?
Answer:
Using git cherry-pick <commit-hash> applies the changes from a specific commit onto your current branch by creating a new commit. Useful to port hotfixes or pick single commits without merging whole branch. Use -x to add a reference to the original commit in the message:
git cherry-pick -x <hash>
________________________________________
68. Command to cherry-pick a commit
Answer:
git cherry-pick <commit-hash>
If conflicts arise, resolve them and run:
git cherry-pick --continue
To abort:
git cherry-pick --abort
________________________________________
69. What is an interactive rebase?
Answer:
git rebase -i <base> opens an editor where you can reorder, squash, fixup, edit, or drop commits. Common uses: clean up commit history before merging/squashing. Example to edit last 3 commits:
git rebase -i HEAD~3
Editor shows lines like pick <hash> <message>. Change pick to squash/fixup/edit as required. After actions, finish with git rebase --continue. Do not rebase commits already pushed to public branches unless coordinated.
________________________________________
70. What is a bare repository in Git?
Answer:
A bare repository stores Git data but has no working directory. It’s used for server remotes (central repositories) because no local edits happen there. Create with:
git init --bare repo.git
A bare repo has the repository contents at top-level (equivalent to .git content).
________________________________________
71. What is GitHub flow / GitFlow workflow?
Answer:
•	GitHub Flow: simple, used by many modern teams. Workflow: short-lived feature branches + PRs, merge to main frequently, main always deployable.
•	GitFlow: a more structured workflow using branches: develop, main (or master), feature branches, release branches, hotfix branches. More complex, often used when releases need strict control.
________________________________________
72. Difference between git log, git reflog, and git show
Answer:
•	git log: shows commit history for branches (commits reachable via refs).
•	git reflog: shows local reference changes (HEAD moves, resets, checkouts) — includes commits not reachable by any branch (useful for recovery). Reflog is local only.
•	git show <commit>: shows metadata and patch for a specific commit (commit message, author, date, diff).
________________________________________
73. What is SHA in Git?
Answer:
SHA (Secure Hash Algorithm) is the hexadecimal hash used to identify objects (commits, trees, blobs) in Git (historically SHA-1; Git supports SHA-256 migration). A commit hash uniquely identifies a commit. Example: e1a6b2c3f.... Objects are referenced by their SHA.
________________________________________
74. How does Git store data internally?
Answer:
Git stores content as objects inside .git/objects (blobs, trees, commits, tags).
•	Blob: file contents.
•	Tree: directory listing that maps names to blob/tree objects.
•	Commit: references a tree, metadata (author, date, message) and parent commit(s).
•	Tag: annotated tag object pointing to a commit.
Objects are content-addressed and compressed. Git also uses packfiles for efficient storage and refs to point to commits. This structure enables fast operations and integrity (via hashes).
________________________________________
75. What is a commit hash?
Answer:
A commit hash is the SHA identifier (e.g., a1b2c3...) that uniquely identifies a commit object. It is derived from commit contents (tree, parent, message, author, timestamp), so altering commit metadata/content changes the hash.
________________________________________
Quick practical tips & extra commands (short list to memorize)
•	Config:
•	git config --global user.name "Name"
•	git config --global user.email "email"
•	git config --global core.editor "vim"
•	View history compact:
•	git log --oneline --graph --decorate --all
•	Discard local changes to a file:
•	git restore file.txt
•	Unstage a file:
•	git restore --staged file.txt
•	Revert commit safely:
•	git revert <commit>
•	Recover lost commit:
•	git reflog
•	git checkout -b recover <reflog-hash>
•	Force push safely:
•	git push --force-with-lease
(Better than --force, because it checks remote hasn't changed unexpectedly.)
________________________________________
If you want, I can now:
•	convert this into a printable one-page cheat sheet,
•	generate a 30–40 question mock test (with answers/explanations) for timed practice, or
•	provide hands-on exercises with expected outcomes so you can run them in a local repo.
Which should I do next?

