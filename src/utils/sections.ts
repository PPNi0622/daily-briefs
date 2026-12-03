import dayjs from "dayjs";
import utc from "dayjs/plugin/utc";
import timezone from "dayjs/plugin/timezone";
import type { CollectionEntry } from "astro:content";
import { getAssetPath } from "./withBase";
import { getPostUrl } from "./getPostPaths";
import config from "@/config";

dayjs.extend(utc);
dayjs.extend(timezone);

export type Section = CollectionEntry<"posts">["data"]["sections"][number];

export const SECTION_LABELS: Record<string, string> = {
  ai: "AI",
  hardware: "硬件",
  crypto: "Crypto",
  realestate: "房地产",
};

export const url = (path = "") => getAssetPath(path);

export const postUrl = (post: CollectionEntry<"posts">) =>
  getPostUrl(post.id, post.filePath, config.site.lang);

const WEEKDAYS = ["周日", "周一", "周二", "周三", "周四", "周五", "周六"];

export function issueDate(post: CollectionEntry<"posts">) {
  const d = dayjs(post.data.pubDatetime).tz(
    post.data.timezone ?? config.site.timezone
  );
  return {
    long: `${d.year()} 年 ${d.month() + 1} 月 ${d.date()} 日`,
    short: `${String(d.month() + 1).padStart(2, "0")}.${String(d.date()).padStart(2, "0")}`,
    weekday: WEEKDAYS[d.day()],
    year: d.year(),
    month: d.month() + 1,
    iso: d.toISOString(),
    monthLabel: `${d.year()} 年 ${d.month() + 1} 月`,
  };
}

/** Direction of a stat change string: sign only, no interpretation. */
export function changeTone(change: string): "up" | "down" | "flat" {
  const c = change.trim();
  if (/^[+＋]/.test(c)) return "up";
  if (/^[-−–—]/.test(c)) return "down";
  return "flat";
}

export const totalItems = (sections: Section[]) =>
  sections.reduce((n, s) => n + s.items.length, 0);
