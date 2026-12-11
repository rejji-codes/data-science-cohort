print("Hello World")
# git init - initialize git
#git status
#git add .
# git commit -m "message"
#git remote -v
# git remote add origin "repo url"
#git branch -M main
#git push -u origin main
#git pull origin main --allow-unrelated-histories - IF I INITIALIZED WITH A README FILE FROM BEGINNING
# press esc then ":wq" if stuck in vim

## For when you have already initialized git and want to push changes
#git add .
#git commit -m "Describe your changes"
#git push

# git commit -m "message"
# git 
#commit - takes screenshot of changes 
#push - take file to github
# variables - naned storage location
#variables must start with a letter and multiple words must be connected with an underscore or nospace or camelcase
#data types - string, float, boolean (bool), integer
print("Good " + input("Is it morning, afternoon or evening ?") +" " + input("Enter your name: ") + "!")
name = "Jack"
Age = "20"
Occupation = "Doctor"
print(f"{name} is {Age} years old and he is a {Occupation}.") #solves the issue of hard-coding
print("Hi"*3)