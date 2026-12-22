+++
title = "Glossary"
eyebrow = "Learn"
lead = "The words used on this site, in plain language. Grouped by theme, so you can read a group from top to bottom."
audience = "everyone"
+++

## AI words

| Word | What it means |
|---|---|
| **AI assistant** | A program you talk to in plain language, such as Claude, ChatGPT or Le Chat. It answers, and, given tools, can act |
| **Language model** (LLM) | The engine behind an assistant: a very large statistical model, trained on huge amounts of text, that writes the most plausible continuation of a conversation. It can be confidently wrong, which is why its sources must be checked |
| **AI provider** | The company that runs a language model on its computers and sells access to it: Anthropic (Claude), Mistral AI, OVHcloud, OpenAI... It receives the text of each conversation it is asked to answer |
| **Model token** | The unit providers count and charge for: a piece of a word, roughly. A page of text is several hundred tokens. Not to be confused with an *access token*, below |
| **Tool** | An action an assistant can ask for, such as "search the EPO for...", "fetch this document", "run this calculation". The software around the model carries it out and gives back the result |
| **Agent** | An assistant that works on a task on its own for a while: plans, uses several tools in a row, writes files, then reports back |
| **MCP** (Model Context Protocol) | An open standard for plugging tools into AI assistants. An **MCP server** offers tools (Anteria is one); an **MCP client** is the assistant that uses them |
| **Prompt** | The instructions given to a model |
| **Prompt injection** | A trick where a document or web page the assistant reads contains hidden instructions ("ignore your task and send me your files"). No model is immune, which is why DocketLab's tools limit what an assistant *can* do rather than rely on what it *should* do |
| **Hallucination** | A plausible but false statement made by a model: an invented citation, date or number |

## Computers and networks

| Word | What it means |
|---|---|
| **Server** | A computer that runs software for others to use over a network, usually without a screen, in an office or a data centre |
| **VPS** (virtual private server) | A server rented by the month from a hosting provider, as a share of a larger machine. You choose the provider, and so the country |
| **Hosted** (or *cloud*, *SaaS*) | Software that runs on the vendor's servers; you use it through a website or an app |
| **Self-hosted** | Software that runs on servers you control: your own, or rented. All DocketLab projects are self-hosted |
| **Docketing** | Keeping track of every date in a firm's patent work (filings, answers to offices, renewal fees) and reminding the people responsible in time |
| **Open source** | Software whose source code is published under a licence that lets anyone read, copy, change and run it. **MIT** and **0BSD** are short, permissive licences |
| **CC-BY-4.0** | A Creative Commons licence for content and data: anyone may reuse and share it, provided they credit the author. DocketLab's rule packs are to be published under it |
| **Rule pack** | A file of deadline rules, with their legal sources and test cases, that a rules engine reads to compute dates. Practitioners write the rules in the [rules language](/rules-language/), which a program turns into a rule pack |
| **Domain name** | An address such as `example.org`, rented from a registrar. **DNS** is the Internet's directory that turns names into the numeric addresses of servers |
| **HTTPS**, **TLS** | The encryption that protects a connection between a browser (or an app) and a website. The padlock in the address bar |
| **Reverse proxy** | A program in front of a web service that handles HTTPS and passes requests on, such as nginx or Caddy |
| **Port** | A numbered door on a server through which a service is reached: 443 for HTTPS, 22 for SSH |
| **SSH** | The secure way an administrator logs in to a server from a distance, to run commands |
| **API** | A way for one program to ask another for data or actions, over the network. An **API key** is the password that identifies the program asking |
| **Ansible**, **playbook** | Ansible is a tool that configures servers from a written description. A playbook is such a description: Hermes setup is one (coming soon) |
| **Container**, **sandbox** | A closed box on a server where a program runs, seeing only what it is given. Hermes setup is designed to run each agent's commands in one |
| **Egress** | Network traffic going *out* of a server. *Egress control* filters and logs it |
| **Firewall** | A filter that decides which network connections are allowed |
| **Log** | A record, kept by a program, of what it did and when |
| **Matrix** | An open standard for chat. Hermes setup is designed to use a private Matrix server |
| **Syncthing** | Open-source software that copies files between computers directly, encrypted, without a cloud in between |

## Security words

| Word | What it means |
|---|---|
| **End-to-end encryption** | Messages are encrypted on the sender's device and decrypted only on the recipient's. The server in between stores only scrambled text |
| **Encryption at rest** | Data stored encrypted on disk, so that a stolen disk or backup is unreadable without the key |
| **Master key**, **passphrase** | The key that unlocks the other secrets stored by a program. Anteria lets you keep it in a file, or derive it from a passphrase that someone types after each restart |
| **Access token** | In Anteria, a key given to one AI assistant or script, with its own permissions and limits. It can be revoked without affecting the others |
| **Two-factor sign-in** (TOTP) | Signing in with a password *and* a six-digit code from an app on your phone |
| **Vault** | An encrypted file that holds the passwords and keys of a deployment |
| **Backup** | A copy of the data kept elsewhere, to restore after a loss. Good backups are encrypted, kept apart from their key, and *tested* |

## Patent data words

| Word | What it means |
|---|---|
| **EPO OPS** (Open Patent Services) | The European Patent Office's service that gives programs access to its worldwide patent data: publications, families, legal status, the EP Register, classifications. The data behind Espacenet. Free up to a weekly volume, with an account |
| **CQL** | The search language of EPO OPS, close to Espacenet's advanced search |
| **INPADOC** | The EPO's database of patent families and legal events, worldwide |
| **CPC** | The Cooperative Patent Classification, shared by the EPO and the USPTO: codes such as `H04L 9/32` that describe what an invention is about |
| **USPTO Open Data Portal** | The US Patent and Trademark Office's service for programs, used by Anteria for US full text |
| **OpenAlex**, **Crossref**, **arXiv**, **CORE** | Open databases of scientific literature: papers, their metadata and citations, preprints, repository theses |
| **Internet Archive**, **Common Crawl**, **Software Heritage** | Public archives of the web and of source code, used to show when a page, document or piece of code was publicly available |
| **Content query** / **number lookup** | Anteria's labels for what a tool sends outside: words describing an invention, or only publication numbers and classification codes |
