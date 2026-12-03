# 每日情报汇总

用 [Astro](https://astro.build/) 和 [AstroPaper](https://github.com/satnaing/astro-paper) 汇总 AI、硬件、Crypto、房地产四份每日简报。

网站：https://ppni0622.github.io/daily-briefs/

## 本地构建

```bash
python3 gen.py
pnpm install
pnpm run build
```

`gen.py` 会读取 `/workspace/digest-email/out/` 里的 JSON，生成 `src/content/posts/`。

## 每天更新并发布

```bash
./publish.sh
```

或继续运行原来的 `/workspace/news-site/publish.sh`（会转到这里）。有改动的简报会提交并推到 `main`，由 GitHub Actions 构建后部署到 GitHub Pages。
