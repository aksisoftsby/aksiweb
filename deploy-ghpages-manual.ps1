git fetch origin gh-pages
$idx = ".git/deploy-index2"
Remove-Item $idx -ErrorAction SilentlyContinue
$env:GIT_INDEX_FILE = $idx
git --work-tree="_site" add -A
$tree = git write-tree
Remove-Item Env:GIT_INDEX_FILE
$parent = git rev-parse origin/gh-pages
$commit = git commit-tree $tree -p $parent -m "Deploy build statis 2026-12-07 Casto privacy"
git update-ref refs/heads/gh-pages $commit
Write-Output ("new gh-pages commit: " + $commit)
git push origin gh-pages
