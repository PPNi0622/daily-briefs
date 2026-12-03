import type { UIStrings } from "../types";

export default {
  nav: {
    home: "首页",
    posts: "简报",
    tags: "标签",
    about: "关于",
    archives: "归档",
    search: "搜索",
  },
  post: {
    publishedAt: "发布于",
    updatedAt: "更新于",
    sharePostIntro: "分享这篇文章：",
    sharePostOn: "分享到{{platform}}",
    sharePostViaEmail: "通过邮件分享",
    tagLabel: "标签",
    backToTop: "回到顶部",
    tableOfContents: "目录",
    goBack: "返回",
    editPage: "编辑此页",
    previousPost: "上一篇",
    nextPost: "下一篇",
  },
  pagination: {
    prev: "上一页",
    next: "下一页",
    page: "页",
  },
  home: {
    socialLinks: "社交链接",
    featured: "精选",
    recentPosts: "最近简报",
    allPosts: "全部简报",
  },
  footer: {
    copyright: "Copyright",
    allRightsReserved: "每日情报汇总",
  },
  pages: {
    tagTitle: "标签",
    tagDesc: "所有带有该标签的简报",

    tagsTitle: "标签",
    tagsDesc: "简报中使用过的全部标签。",

    postsTitle: "简报",
    postsDesc: "全部已发布的简报。",

    archivesTitle: "归档",
    archivesDesc: "按日期浏览全部简报。",

    searchTitle: "搜索",
    searchDesc: "搜索简报……",
  },
  a11y: {
    skipToContent: "跳到正文",
    skipTableOfContents: "跳过目录",
    openMenu: "打开菜单",
    closeMenu: "关闭菜单",
    toggleTheme: "切换主题",
    searchPlaceholder: "搜索简报……",
    noResults: "没有找到结果",
    goToPreviousPage: "上一页",
    goToNextPage: "下一页",
  },
  notFound: {
    title: "404 未找到",
    message: "页面不存在",
    goHome: "返回首页",
  },
} satisfies UIStrings;
