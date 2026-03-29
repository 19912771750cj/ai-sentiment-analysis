# AI文本情感分析工具（中学生科创版）
# AI辅助开发 | 零依赖 | 一键运行
def ai_analyze(text):
    # 情感关键词库
    pos_word = ["好", "棒", "喜欢", "开心", "推荐", "完美"]
    neg_word = ["差", "烂", "讨厌", "糟糕", "失望", "难受"]
    score = 0
    for w in pos_word: score += text.count(w)
    for w in neg_word: score -= text.count(w)
    # 判断情感
    if score > 0: return "正面", score
    elif score < 0: return "负面", score
    else: return "中性", score

# 主程序：交互式运行
if __name__ == "__main__":
    print("🚀 AI情感分析工具启动")
    while True:
        txt = input("输入文本（退出=结束）：")
        if txt == "退出":
            print("✅ 程序结束")
            break
        res, s = ai_analyze(txt)
        print(f"🎯 分析结果：{res} | 情感值：{s}\n")