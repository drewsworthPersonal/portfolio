// All page copy lives here. Edit this file to change text, jobs, or projects.

export const profile = {
  name: "Andrew Velazquez",
  first: "Andrew",
  last: "Velazquez",
  initials: "AV",
  title: "Software and AI engineer",
  location: "San Antonio, TX",
  email: "velazquezandrew27@gmail.com",
  github: "https://github.com/drewsworthh",
  githubLabel: "github.com/drewsworthh",
  linkedin: "https://www.linkedin.com/in/drewsworth",
  linkedinLabel: "linkedin.com/in/drewsworth",
  domain: "drewsworth.dev",
  resume: "/Andrew Velazquez resume.pdf",
};

export const greetings = [
  "Hello",
  "Hola",
  "Xin chào",
  "Bonjour",
  "안녕하세요",
  "Ciao",
  "こんにちは",
  "Olá",
  "你好",
  "Hallo",
  "नमस्ते",
  "Hej",
];

export const about =
  "I'm the lead engineer for a 24/7 freight brokerage, where I build the AI and the apps the business runs on. Since June I've shipped an in-house accounting system that took over carrier pay, a document AI pipeline that now runs on our own hardware and beats the cloud model it replaced, and the agent workflows that let a small team merge more than 1,600 pull requests. I also lead the company's developers and IT staff, and I teach people outside engineering to ship code safely with Claude Code.";

export const stats = [
  { value: "1,600+", label: "pull requests merged since June" },
  { value: "89,700", label: "documents read by AI" },
  { value: "0.952", label: "F1 on our own local models" },
  { value: "3,500+", label: "tests on the two apps I lead" },
];

export const jobs = [
  {
    role: "Logistics Software and AI Engineer",
    org: "GH Logistics LLC",
    place: "San Antonio, TX",
    when: "Jun 2026 to present",
    summary: "Lead engineer for a 24/7 freight brokerage. I own the company's apps end to end, lead a tech team of two developers and three IT staff, and send weekly team reports to the president.",
    points: [
      "Built Bravo Accounting, the company's in-house payables and receivables system, live in one day with 1,047 tests. It took over carrier pay from an outside payment service in December, replacing spreadsheets, with sealed bank details, an append-only audit log, and build, approve and release split between three people.",
      "Run Data Dump, an LLM pipeline that reads ops chat, email and documents and writes verified records into the TMS: about 89,700 documents read and 37,500 notes written. Moved it from a cloud model to local models on two Mac Studios, raising intake F1 from 0.90 to 0.952 and cutting model spend to zero, and fine-tune LoRA adapters behind a statistical eval gate.",
      "Built BRAIN, an hourly unattended Claude routine that checks and merges pull requests across five production apps only when every check passes. It helped me merge more than 1,600 pull requests since June, with about 2,450 tests on Data Dump alone.",
      "Top committer on the company TMS (480+ merged PRs): QC gate before payables, claims and fees, a Claude connector for every user at their role level, and first-load code cut from 782 KB to 341 KB.",
      "Built Bastion, our on-site AI stack (local model relay, LiteLLM gateway, Langfuse tracing, pgvector search and an MCP knowledge server), and Watchtower, monitoring with SLOs and feature-use tracking for 9 services.",
      "Co-teach Bravo Builders, a Claude Code plugin and five-week course where operations staff ship changes through draft PRs; the first class has shipped four tools to production.",
      "Built and deployed Supplier Bridge, sealed-bid freight procurement live with 6 external companies, and cut server latency by over 88% by removing a dev server from production and moving blocking queries off request paths.",
    ],
    tags: ["Claude API", "Claude Code", "Local LLMs", "LLM evals", "Python", "TypeScript", "PostgreSQL", "Cloud Run", "Terraform"],
  },
  {
    role: "Software Developer I",
    org: "Ventura Telephone",
    place: "San Antonio, TX",
    when: "Feb 2024 to Feb 2025",
    summary: "Promoted from Software Development Assistant in Sep 2024.",
    points: [
      "Built internal job navigation and payroll web apps for an AT&T contractor using Laravel, PHP, JavaScript, and MySQL.",
      "Added features and REST APIs to business systems, optimized MySQL databases, and modernized legacy code.",
    ],
    tags: ["Laravel", "PHP", "JavaScript", "MySQL"],
  },
];

export const projects = [
  {
    name: "Bravo Accounting",
    kicker: "GH Logistics · production finance",
    blurb: "In-house payables and receivables that took over carrier pay from an outside service. Its own locked database, allowlist sign-in, sealed bank details and an append-only audit log, with build, approve and release split between three people. 1,047 tests in CI.",
    tags: ["Python", "PostgreSQL", "Cloud Run", "Cloud KMS", "React"],
  },
  {
    name: "BRAIN",
    kicker: "GH Logistics · agent operations",
    blurb: "An hourly Claude routine that reviews and merges pull requests across five production apps, only when every check passes and only the exact commit that was checked. It keeps a small team shipping dozens of tested changes a day.",
    tags: ["Claude Code", "GitHub Actions", "CI/CD"],
  },
  {
    name: "Bastion",
    kicker: "GH Logistics · on-site AI",
    blurb: "Our own AI stack on two Mac Studios: a local model relay, a LiteLLM gateway, Langfuse tracing, pgvector knowledge search and an MCP server, each change gated by evals. It replaced paid model calls for document intake.",
    tags: ["Local LLMs", "LiteLLM", "pgvector", "MCP", "Docker"],
  },
  {
    name: "Bravo Builders",
    kicker: "GH Logistics · AI enablement",
    blurb: "A Claude Code plugin and five-week course that lets operations staff build changes themselves. Hooks block deploys, merges and pushes to the main branch, so every session ends in a draft PR. The first class shipped four tools to production.",
    tags: ["Claude Code", "Plugins", "Hooks", "Teaching"],
  },
  {
    name: "QA module",
    kicker: "GH Logistics · production",
    blurb: "Check-call review for the carrier team: 15,000+ calls logged by 21 users, click-to-call and tracking pushes. Cut the worst dashboard freeze from 61 seconds to 0.23 and p95 load from 2.7 to 1.6 seconds.",
    tags: ["React", "Firebase", "Cloud Functions", "REST APIs"],
  },
  {
    name: "Watchtower",
    kicker: "GH Logistics · monitoring",
    blurb: "Monitoring for the team's 9 services: latency, errors, traces, SLOs and which features people actually use, with an MCP endpoint so Claude can check production before a fix.",
    tags: ["React", "TypeScript", "Google Cloud", "MCP"],
  },
  {
    name: "Supplier Bridge",
    kicker: "GH Logistics · production",
    blurb: "Sealed-bid freight procurement I built and deployed on my own, live with 6 external companies. Database rules backed by 200+ tests, SMS and push alerts, and a stress harness for concurrent bidding.",
    tags: ["Firebase", "Twilio", "Vitest"],
  },
  {
    name: "AQUA",
    kicker: "Rowdy Hacks 2026 · 24 hours",
    blurb: "Natural-language-to-SQL assistant. I built the Python NL2SQL engine on Gemini with a self-hosted Ollama fallback, reaching about 80% accuracy at about 5 seconds per answer.",
    tags: ["Python", "Gemini", "RAG", "Ollama"],
    link: "https://aqua-ai.us",
    linkLabel: "aqua-ai.us",
  },
  {
    name: "Open demos",
    kicker: "Independent · sample data",
    blurb: "Four small builds anyone can run: an n8n lead qualifier scored by Claude, a freight document chaser that finds missing PODs, a backhaul matcher that checks hours of service, and an MCP server that lets Claude answer order questions and only writes after a confirmed preview.",
    tags: ["n8n", "MCP", "TypeScript", "Claude API"],
    link: "https://github.com/drewsworthPersonal",
    linkLabel: "GitHub",
  },
  {
    name: "Data Dump",
    feature: true, // full-width card
    kicker: "GH Logistics · production AI",
    blurb: "LLM pipeline that reads ops chat, email and documents, matches each update to a load, and writes verified TMS records: about 89,700 documents read so far. It now runs on our own local models, which beat the cloud model it replaced (F1 0.952 against 0.90) at zero model spend, with LoRA fine-tunes that ship only when a statistical eval says they're better.",
    tags: ["Python", "Local LLMs", "LoRA", "PostgreSQL", "Cloud Run", "Terraform"],
  },
];

export const education = [
  { school: "University of Texas at San Antonio", degree: "B.S., Software Engineering", when: "Expected May 2027" },
  { school: "Northwest Vista College", degree: "A.S., Computer Science", when: "Dec 2024" },
];
