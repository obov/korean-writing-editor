import { defineConfig } from "@obov/mext"

// plugin 전용 프로젝트 (commands/ 없음): skills/korean-writing-editor 하나를 ChatGPT · Claude plugin 으로 묶는다.
// 개발 자료(evals/ · docs/)는 저장소 맨 위에 있어 묶음에 들어가지 않는다.
export default defineConfig({
  plugin: {
    name: "korean-writing-editor",
    version: "1.0.1",
    description: "한국어 글을 쓰고, 진단하고, 고치고, 평가하는 스킬. 사실과 의미를 지키며 필요한 곳만 원인에 맞게 고친다.",
    author: { name: "obov" },
    license: "MIT",
    homepage: "https://github.com/obov/korean-writing-editor",
    repository: "https://github.com/obov/korean-writing-editor",
    keywords: ["korean", "writing", "editing", "한국어", "글쓰기", "교정"],
    extensions: {
      "com.openai": { interface: { displayName: "Korean Writing Editor" } },
      "com.anthropic": { displayName: "Korean Writing Editor", marketplace: { name: "korean-writing-plugins" } },
    },
  },
})
