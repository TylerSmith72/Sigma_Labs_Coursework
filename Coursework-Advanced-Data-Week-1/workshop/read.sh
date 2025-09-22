# Checks and retrieves a local git repo for any changes on Github
# If there are outstanding files in the local git repo that need to be committed, commit them with a custom message entered by the user, then push the files to github
# If no outstanding files, do nothing

check_and_commit () {
    status_text=$(git status)
    echo $status_text
}

check_and_commit