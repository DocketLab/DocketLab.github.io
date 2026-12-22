+++
title = "DocketLab"
description = "Tools for patent attorneys that the practice owns and runs itself: prior-art research for AI assistants, soon a private team of AI agents on your own servers, and a language for writing patent deadline rules."

[hero]
  status = "Work in progress: early versions, not yet for client work"
  eyebrow = "Self-hosted · For patent practice"
  title = "Tools for patent work, on your terms"
  lead = "DocketLab builds software for patent attorneys and their IT teams. It runs on your own computers or servers, with your own keys, and client files leave only when you decide. No subscription, no vendor in the middle."
  [[hero.ctas]]
    label = "I am a patent attorney"
    url = "/attorneys/"
    icon = "fa-solid fa-scale-balanced"
    variant = "primary"
  [[hero.ctas]]
    label = "I am in the IT team"
    url = "/it/"
    icon = "fa-solid fa-server"
    variant = "outline"

[featuresHead]
  eyebrow = "Our principles"
  title = "Your tools. Your files. Your practice."
  lead = "Confidentiality is the first duty of a patent attorney. Our tools keep everything they can under your control, and show you exactly what leaves it, so that for the rest, such as the AI provider, you can choose a contract you trust."

[[features]]
  icon = "fa-solid fa-toolbox"
  title = "Your tools"
  body = "You install and run the software yourself; there is no DocketLab service to depend on. Anteria and the rules language are open source. Versions are pinned, so nothing changes behind your back."
[[features]]
  icon = "fa-solid fa-folder-closed"
  title = "Your files"
  body = "Client and case data stay on machines you control. Anything sent to an outside service is explicit, kept to a minimum, logged and documented. Secrets stay on the server."
[[features]]
  icon = "fa-solid fa-scale-balanced"
  title = "Your practice"
  body = "Built around patent work: prior art, families, legal status, classification, freedom to operate. Administrators decide who may do what, and every page is written for non-experts too."

[projectsHead]
  title = "Three projects, one purpose"
  lead = "Two to try today, a third coming soon. Their pages explain them in plain language first, then in technical detail."

[[projects]]
  kicker = "Prior-art research"
  title = "Anteria"
  body = "Gives an AI assistant, such as an agent running on your own machine, safe, controlled access to patent and scientific sources, so it can search prior art for you, while your firm keeps the keys and decides who may use what."
  points = [
    "Worldwide patents, families and legal status (EPO), US full text (USPTO), scientific papers, the web and web archives",
    "Accounts, permissions and quotas per person, and a label on every tool saying what it sends outside",
  ]
  statusLabel = "Early version (0.1.0)"
  status = "Early version (0.1.0). Runs on a Windows, macOS or Linux computer, or on a server. MIT licence."
  url = "/anteria/"
  source = "https://github.com/DocketLab/anteria"

[[projects]]
  kicker = "Private AI agents"
  title = "Hermes setup"
  body = "A private team of AI assistants on your own server, which you will talk to like colleagues in an encrypted chat app."
  statusLabel = "Coming soon"
  status = "Coming soon: still being built and tested, not yet published."
  url = "/hermes/"

[[projects]]
  kicker = "Deadline rules"
  title = "Rules language"
  body = "Write patent deadline rules the way the law states them, in short phrases a practitioner can check against the statute, and turn them into rule packs that carry their own test cases."
  points = [
    "Never assumes a legal choice: every end-of-month convention, legal source and open question is written on the rule",
    "Test cases worked out by hand, covering leap days, month ends, holidays and presumed receipt",
    "The engine is the judge: the rules engine runs every test case, so there is no second calculator to disagree with it",
  ]
  statusLabel = "Early version (0.1.0)"
  status = "Early version (0.1.0); no real rules written yet. MIT licence."
  url = "/rules-language/"
  source = "https://github.com/DocketLab/kalends-rules-lang"

[audiencesHead]
  title = "Where to start"
  lead = "The same projects, explained for the person who decides and for the person who installs."

[[audiences]]
  icon = "fa-solid fa-scale-balanced"
  title = "For patent attorneys"
  body = "What these tools do for your practice, what an AI assistant is and is not, where your clients' information goes, and the questions to ask before you start. No technical background needed."
  url = "/attorneys/"
[[audiences]]
  icon = "fa-solid fa-server"
  title = "For IT teams"
  body = "Architecture, requirements, security model, network flows and deployment of the projects, with links to the full reference documentation."
  url = "/it/"
[[audiences]]
  icon = "fa-solid fa-book"
  title = "Glossary"
  body = "Server, MCP, token, sandbox, egress, end-to-end encryption... The words used on this site, in plain language."
  url = "/glossary/"

[getInvolved]
  eyebrow = "Get involved"
  title = "Built with the profession, for the profession"
  lead = "Ask a question, report a problem, suggest an improvement, share how you use the tools, or contribute code and documentation. Everything happens on GitHub."
  [[getInvolved.ctas]]
    label = "How to contribute"
    url = "/contribute/"
    variant = "primary"
  [[getInvolved.ctas]]
    label = "Join the discussions"
    url = "https://github.com/orgs/DocketLab/discussions"
    variant = "outline"
  [[getInvolved.ctas]]
    label = "DocketLab on GitHub"
    url = "https://github.com/DocketLab"
    variant = "outline"
+++
