git init
git add .
git commit -m "Deploy Betnator Bot"
gh repo create betnator-cloud --public --source=. --push
