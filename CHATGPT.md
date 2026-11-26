# Set up the Instagram skills

Choose the setup for the place where you make content. To give these workflows to another creator, share this repository. They can use their own brand brief, audience data and connected accounts.

## Install in ChatGPT

1. Open the repository’s [downloads folder](downloads/) and download the individual ZIP for each workflow you want. On a GitHub file page, select **Download raw file**.
2. In the [ChatGPT Skills library](https://chatgpt.com/skills), open **Add skill** (the plus button) and choose **Upload from your computer**. Upload one skill ZIP at a time and follow the prompts.
3. After ChatGPT scans the upload, check its status in **Skills**. Once installed, ask for the skill by name in a chat. To share it with a teammate, open its **•••** menu and choose **Share**.

OpenAI lists managed Skills for eligible Business, Enterprise, Healthcare and Edu workspaces. A workspace administrator can control who may upload, install and share. Use the Project setup below if the upload option is unavailable. [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## Use a ChatGPT Project

Create a private Project for the brand. Download the [single-file Project guide](https://raw.githubusercontent.com/2johnou-create/instagram-content-skills/main/downloads/instagram-project-guide.md) and add it to the Project sources. It contains the four workflows and their reference notes. Add your brand brief separately so it stays in your Project.

Open **••• → Project settings** and paste the following instructions. Project sources and instructions are available to chats in that Project. [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

> Read my brand brief and the Instagram workflow in the project sources that fits my request. Use ig-field-research to find an angle, ig-field-strategy to plan a series, ig-field-production to draft or prepare a post, and ig-field-review to interpret results. Keep private metrics in this Project. Show me the finished asset and exact caption for approval before publishing.

## Use the skills in Codex

Copy the individual folders from `skills/` into `.agents/skills/` at your own project’s repository root. Preserve each folder name and contents so the entry point is, for example, `.agents/skills/ig-field-production/SKILL.md`. Open that project in Codex and select the skill or type `$ig-field-production` in a prompt. Restart Codex if the new skills have yet to appear. Manage installations in Codex and in ChatGPT separately. [Build skills](https://learn.chatgpt.com/docs/build-skills) · [Skill controls](https://learn.chatgpt.com/docs/enterprise/skills)

## Try it

> Use ig-field-production to storyboard a 40-second Reel for people who make iced coffee at home. I can film one glass, an ice tray and a kitchen scale. Show what happens as ice melts, with one visual that works on mute and a caption I can review.

The output should give you an opening shot you can film with that equipment, a sequence timed for 40 seconds, and the proposed caption. You can run this first exercise with just the brief above.
