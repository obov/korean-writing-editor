import { defineConfig } from "@obov/mext"

// plugin 전용 프로젝트 (commands/ 없음): skills/korean-writing-editor 하나를 ChatGPT · Claude plugin 으로 묶는다.
// 개발 자료(evals/ · docs/)는 저장소 맨 위에 있어 묶음에 들어가지 않는다.
const repo = "https://github.com/obov/korean-writing-editor"

export default defineConfig({
  // Claude 디렉터리는 인증(Verified) 조직이 아니면 스크립트 파일을 받지 않는다. 스크립트는 선택 도구라 plugin 묶음에서 빼고 저장소에만 둔다
  skills: { exclude: ["korean-writing-editor/scripts/"] },
  plugin: {
    name: "korean-writing-editor",
    version: "1.0.3",
    description: "한국어 글을 쓰고, 진단하고, 고치고, 평가하는 스킬. 사실과 의미를 지키며 필요한 곳만 원인에 맞게 고친다.",
    author: { name: "obov", url: "https://github.com/obov" },
    license: "MIT",
    homepage: repo,
    repository: repo,
    readme: "./PLUGIN_README.md",
    licenseFile: "./LICENSE",
    keywords: ["korean", "writing", "editing", "한국어", "글쓰기", "교정"],
    extensions: {
      "com.openai": {
        interface: {
          displayName: "Korean Writing Editor",
          shortDescription: "한국어 글 작성·진단·편집·평가",
          longDescription:
            "한국어 글을 쓰고, 진단하고, 고치고, 평가합니다. 사실과 의미를 지키면서 주어·서술어 호응, 번역투, 의미 중복, 과잉 설명, 정보 나열, 인위적 해석, 글 구성 문제를 원인에 맞는 범위만 고치고, 이미 자연스러운 문장은 그대로 둡니다.",
          developerName: "obov",
          category: "Productivity",
          capabilities: ["Write", "Diagnose", "Edit", "Evaluate"],
          defaultPrompt: ["이 문단 자연스럽게 다듬어줘", "이 글 고치지 말고 어색한 곳만 진단해줘", "이 원고 발행해도 될지 평가해줘"],
          websiteURL: repo,
          supportURL: `${repo}/issues`,
          privacyPolicyURL: `${repo}/blob/main/PRIVACY.md`,
          brandColor: "#1F3A5F",
          logo: "./assets/icon.png",
          composerIcon: "./assets/icon.png",
        },
      },
      "com.anthropic": {
        displayName: "Korean Writing Editor",
        icon: "./assets/icon.png",
        documentationUrl: `${repo}#readme`,
        supportUrl: `${repo}/issues`,
        privacyPolicyUrl: `${repo}/blob/main/PRIVACY.md`,
        marketplace: { name: "korean-writing-plugins", description: "한국어 글쓰기·편집 plugin" },
      },
    },
  },
})
