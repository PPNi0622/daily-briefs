import { defineAstroPaperConfig } from "./src/types/config";

export default defineAstroPaperConfig({
  site: {
    url: "https://ppni0622.github.io",
    title: "每日情报汇总",
    description: "AI、硬件、Crypto、房地产，每天早上更新",
    author: "老大团队",
    ogImage: "default-og.jpg",
    lang: "zh-CN",
    timezone: "America/Los_Angeles",
    dir: "ltr",
  },
  posts: {
    perPage: 10,
    perIndex: 10,
  },
  features: {
    lightAndDarkMode: true,
    dynamicOgImage: true,
    showArchives: true,
    showBackButton: true,
    editPost: {
      enabled: false,
    },
    search: "pagefind",
    toc: true,
  },
  socials: [],
  shareLinks: [],
});
