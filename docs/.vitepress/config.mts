import { defineConfig } from 'vitepress';
import sidebar from './sidebar.generated.json';

export default defineConfig({
  lang: 'zh-CN',
  title: "数据分析实战",
  description: "面向真实数据集的清洗、探索分析、可视化与统计报告",
  base: "/data-analysis-practice/",
  cleanUrls: true,
  lastUpdated: true,
  ignoreDeadLinks: true,
  markdown: {
    math: true,
    lineNumbers: true,
  },
  themeConfig: {
    nav: [
      { text: '首页', link: '/' },
      { text: '开始阅读', link: "/Python基本知识/变量和数据类型" },
      { text: 'GitHub', link: 'https://github.com/ltm84532430-max/data-analysis-practice' },
    ],
    sidebar,
    search: {
      provider: 'local',
    },
    footer: {
      message: "Published with Seamind",
    },
    outline: {
      level: [2, 3],
      label: '本页目录',
    },
    docFooter: {
      prev: '上一篇',
      next: '下一篇',
    },
    lastUpdatedText: '最近更新',
    returnToTopLabel: '回到顶部',
    socialLinks: [
      { icon: 'github', link: 'https://github.com/ltm84532430-max/data-analysis-practice' },
    ],
  },
});
