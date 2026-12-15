import { SubstackClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SubstackClient({ apiKey });

  const publication = await client.publication({ publication: "platformer" });
  console.log("publication", publication);
  const publicationPosts = await client.publicationPosts({ publication: "platformer", limit: 3 });
  console.log("publicationPosts", publicationPosts);
