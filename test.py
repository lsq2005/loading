def BMI(weight, height):
    bmi = weight / (height * height)
    if bmi < 18.5:
        return "过轻"
    elif 18.5 <= bmi < 25:
        return "正常"
    elif 25 <= bmi < 30:
        return "超重"
    else:
        return "肥胖"

user_weight = float(input("请输入体重（kg）:"))
user_height = float(input("请输入身高（m）:"))
print(f"你的BMI分类为: {BMI(user_weight, user_height)}")