import type { MetadataRoute } from "next";

import { buildRobots } from "@/lib/buildRobots/buildRobots";
import { siteUrl } from "@/lib/siteUrl/siteUrl";

export default function robots(): MetadataRoute.Robots {
  return buildRobots(siteUrl());
}
