git fetch origin gh-pages
$idx = "F:/repo/aksiweb/.git/deploy-index3"
Remove-Item $idx -ErrorAction SilentlyContinue
$env:GIT_INDEX_FILE = $idx
git --work-tree="F:/repo/aksiweb/_site" add -A
$tree = git write-tree
Remove-Item Env:GIT_INDEX_FILE
$parent = git rev-parse origin/gh-pages
$commit = git commit-tree $tree -p $parent -m "Deploy Casto Calypso privacy policy"
git update-ref refs/heads/gh-pages $commit
git push origin gh-pages
Write-Output ("commit " + $commit)
