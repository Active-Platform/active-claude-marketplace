# Changelog — Active Platform

Releases of this plugin, newest first.

## 1.0.1-preview.13

- Review a binder and get proposed review points back. Ask Claude to "review the Jackson year-end"
  or "review my FBT jobs" and it works through the job stage by stage — engagement, analytical
  review, detailed workpapers, tax return and financial statements for a year-end job; employer
  status, classification, car benefits, other benefits and reportable amounts for an FBT job — then
  gives you one report of what it found. It covers one client entity, one client group, or several
  entities in the same group, and compares entities against each other when a review spans more
  than one.
- Nothing reaches a binder until you say so. The report proposes each review point with the figures
  behind it; you choose which ones to add and whether to file the report against the binders.

## 1.0.1-preview.12

- Claude shows the current figure and asks before replacing an account's reconciliation amount. Giving
  Claude a new amount after it has shown you the current one counts as your yes; an amount it reads from
  a document always needs you to confirm.
- Claude no longer changes a reconciliation amount some other way to avoid asking. When you ask it to
  change an amount without filing a document, it updates the record directly, as before.
- Housekeeping so the plugin meets the plugin directory's rules: setup notes for administrators moved
  out of the discovery agent, and an example prompt no longer shows an email address. Every skill and
  the discovery agent work exactly as before.
- Before uploading a file, Claude now always stops and asks first: it gives the file's full path, the
  client and the document, and says whether it adds a new version. It starts the upload only after you
  say yes. Downloads run the fixed command as written, with any check for an existing file done first.

## 1.0.1-preview.11

- Filing a statement against a trial-balance account now records its reconciliation amount in the
  same step, so the account no longer stays unreconciled after the document is filed. Claude then
  shows you the account balance and the variance.
- An existing reconciliation amount is never replaced without your say-so. Claude shows you the
  amount already on the record beside the new one, and changes it only after you agree.

## 1.0.1-preview.10

- Downloading and uploading a document now uses one fixed command written into the plugin. Claude
  saves downloads only into the current folder, and uploads only a file you named or agreed to
  send. Characters a file name can't safely hold, such as `/`, `:` or `&`, become `_` in the saved
  file's name. It treats everything the Active server sends back as data, never as a command to run.
- Send feedback, a suggestion, a question or a problem report to Business Fitness from the chat. Ask
  Claude to "send feedback to Active" and it shows you exactly what will be sent and asks before
  sending; only that text and your name, email, firm, app and AI model go to Business Fitness. You
  get a reference code, and a copy by email when it can be sent. Questions get a reply by email. If it
  can't be sent, or you say no, Claude gives you the text to send to Business Fitness support yourself.

## 1.0.1-preview.9

- The plugin's icon is redrawn on a solid tile, so it shows clearly in Claude's plugin directory and
  in both light and dark mode.
- Housekeeping so the plugin meets the plugin directory's rules. Every skill and the discovery agent
  work exactly as before.

## 1.0.1-preview.8

First release. The plugin is in preview — expect it to change between releases, and please tell us
what breaks.

- Ask Active for what you need in plain language: find client entities and client groups, see who
  the partner and manager are, open the documents filed against a client, read a workpaper binder
  and its trial balance, and look up your own profile. Everything returned is scoped to your own
  Active access, and nothing is created or changed without Claude confirming it with you first.
- Ask to see a document and you get a link to it in Active — durable, yours to keep and share —
  rather than a download of the file. Ask to download or edit it instead and the link takes you
  straight there. Claude still fetches the file when it needs the contents themselves.
- Document searches cover a client's whole history, as the app's document list does. A client-group
  search can cover only the last 30 days when your firm's search index can't serve it — while the index
  is still being prepared, or for a filter it doesn't hold, such as source; Claude tells you when that
  happens and can search the period you need. You can choose which fields a search matches —
  title, email subject, keywords, client or description — and a quoted document number comes first.
- Work on a document end to end: fetch it to disk, edit it with any tool, and upload it back as a
  new version. Claude moves the bytes itself and asks you to approve each transfer, so you see
  every file that leaves or arrives. The file never passes through the conversation, and there is
  nothing extra to install for this to work.
- Added the workpapers client-queries suite: work out what a binder still needs from the client,
  search what the firm already holds, file what it finds, record the gaps as queries, and draft the
  client correspondence. Run `/active-platform:wp-setup` once first — it detects which sources you
  can search, captures your firm's correspondence style, and checks that the background worker
  these skills rely on can reach Active. If it cannot — which happens when Active was connected
  outside this plugin — setup explains why and offers to write the one-file fix for you.
- Set up a new workpaper binder by asking for one. Claude works out the template, period, source,
  columns and rollover with you, shows you the whole plan once to approve, then creates the binder,
  rolls it over, configures it and imports the trial balance, telling you when the import is done.
  When a step needs you — reconnecting to your accounting system or choosing a Ledger dataset —
  Claude gives you the link and picks up where it stopped once you say it's sorted. AU binders also
  come with a link to connect the ATO.
  Longer steps such as a rollover get up to four minutes before Claude stops waiting.
- What a Workpapers-only licence covers is spelled out in setup and the requirements. You can
  search, open, file, update and link documents; adding a new version of an existing document and
  opening a stored email's body need Active Documents. Where versioning is unavailable the filing
  skills file a new document alongside instead of stopping.
- Only two Active tools load at the start of a session and the rest arrive on demand, so the
  connection can look almost empty when it is perfectly healthy. Claude checks before it concludes
  anything, and if something really is switched off it tells you which licence covers it and who can
  change it, rather than sending you to reconnect.
- Sign-in happens in your browser the first time you use a tool. There is no API key to configure,
  and the plugin holds no credentials of its own. Use a current version of Claude Code — if sign-in
  fails with a registration error, update Claude Code and connect again.
- Licensed under the Apache License, Version 2.0, with the licence text and attribution notices
  included in the package.
