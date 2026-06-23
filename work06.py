# เรียงลำดับ
score = [15,19,63,8,76,88,39] #ต้นฉบับ
score_copy = score.copy() 
score_copy.sort(reverse=True) #เรียงจากมากไปน้อย
print(score_copy)

if 76 in score_copy:
    position = score_copy.index(76)
    print("ตำแหน่งอยู่ที่ index", position) 
    git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/themosloso037/w03_jirasak.git
git push -u origin main