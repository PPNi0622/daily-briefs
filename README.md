# 每日情报汇总

用 [Hugo](https://gohugo.io/) 和 [PaperMod](https://github.com/adityatelange/hugo-PaperMod) 汇总 AI、硬件、Crypto、房地产四份每日简报。

网站：https://ppni0622.github.io/daily-briefs/

## 本地构建

```bash
./build.sh
```

会读取 `/workspace/digest-email/out/` 里的 JSON，生成 `content/posts/`，再执行 `hugo --minify`。输出在 `public/`（不入库）。

## 每天更新并发布

```bash
./publish.sh
```

会重新生成当天的 Markdown，把有改动的 `content/posts/*.md` 提交并推到 `main`。GitHub Actions 随后用 Hugo Extended 0.171.0 构建，部署到 GitHub Pages。

推送需要本机已用 GitHub 账号 @PPNi0622 完成 `gh auth login` 和 `gh auth setup-git`。
