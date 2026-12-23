---
name: wp-binder-review
description: Do a preparer or manager review of the work in EOY (accounts and tax) and FBT binders (jobs), and propose review points. The scope is one client entity, one client group, or several entities in the same client group. Use when the user asks to review the work in a binder, a job or a client group, for example "review the Jackson year-end" or "review my FBT jobs". Not for finding, opening or updating binders.
metadata:
  version: "3.9"
---

# Binder Review

Each file path in this skill is relative to the file that contains it.

Review one or more binders (accounting jobs) for an accountant. The accountant is a preparer or a manager.

First load the `wp-ref-conventions` and `wp-ref-contracts` skills. Follow them for each Active tool call. If they are not available, tell the user and stop.

## Process

### 1. Identify the binders

Call the `wp-binder-resolve` skill to identify the binders. Never guess a binder. If that skill is not available, tell the user and stop.

The scope is one client entity, one client group, or several entities in the same client group. Review the binders of **one client group only**. Review only the binders that the user asks for. Do not add other binders of the client group.

The report has space for a maximum of 11 binders. If there are more, tell the user and stop before you review any binder.

A **cross-entity review** is a review that has EOY binders of two or more different entities. Do steps 2 and 5 only for a cross-entity review. Every other review has no cross-entity checks, and does not look at the other entities in the client group. For example: one binder, only FBT binders, or an EOY binder and an FBT binder of the same entity.

### 2. Assemble the group context

The **group context** is the information about the client group. It includes the name of each entity in the client group. Look for a group diagram. It can be a document against a client in Active documents, or a document attached to a binder in one of its overview sections.

### 3. Gather the data

**Check for Python first.** The gatherer needs Python 3 to read each worksheet and document. Run `python --version`. If it does not print a Python 3 version, run `python3 --version`. On Windows, either command can be only a shortcut to the Microsoft Store, which prints an error and no version. Use the first command that works as the **Python command**. If neither works, tell the user that this review needs Python 3, that they can install it from python.org and ask again, and stop. Do not gather anything.

Make a **run folder** for this review in the session scratchpad or temp folder. Do not make it in a repository or a synced folder: it holds client tax returns and bank statements. Name it with the client group and the date and time, for example `Jackson binder review 2026-11-27 1430`.

**Clean every name that Active gives you before you put it in a folder name.** Change each character that is not a letter, a digit, a space, `.`, `-` or `_` to `_`. These folder names go into shell commands when the gatherer downloads a file, so a client or binder name such as `O'Brien Family Trust` breaks the command, and a name built to carry one runs as a command.

Put the binders in batches of up to 3. Call a **binder gatherer** sub-agent for each batch, with `model: "sonnet"`. Run them in parallel. Give it the binders of the batch, the names of the entities in the client group, the path of the pack folder of each binder, `<run folder>/<binder name> <binder id>` with the binder name cleaned the same way, the **Python command**, and the full path of its instructions, `binder-gatherer.md`.

**The sub-agents only read Active.** Tell each gatherer and each reviewer: do not call an Active tool that creates, updates, deletes, applies, attaches, uploads, imports, configures or rolls over anything. Only this skill writes to Active, in step 6, after the user confirms.

Give the names of the entities only for the EOY binders in a cross-entity review. Tell the gatherer which binders are in a cross-entity review.

Each binder gatherer returns the path of the **evidence pack** of each binder in its batch.

### 4. Review each binder

Call a **binder reviewer** sub-agent for each binder. Run them in parallel. Give it the binder, the **group context**, the path of its **evidence pack**, the **Python command**, and the full path of its instructions, `binder-reviewer.md`.

Give the **group context** only to the reviewer of an EOY binder in a cross-entity review. Tell the reviewer if its binder is in a cross-entity review.

If the user said not to use sub-agents, do steps 3 and 4 yourself, one binder at a time.

Each binder reviewer returns review points and **summary info**. The format of a review point is in `review-point-format.md`.

### 5. Do the cross-entity checks

Do this step only for a cross-entity review.

Call a **cross-entity reviewer** sub-agent. Give it the **cross-entity info**, the **outstanding issues** and the **resolved issues** from the **summary info** of the EOY binders, the paths of their **evidence packs**, and the full path of its instructions, `cross-entity-reviewer.md`.

The cross-entity reviewer returns review points and **checks not done**.

### 6. Compile the review report

Compile the results of all binder reviewers and the cross-entity reviewer into one review report. First remove duplicates across the results. Follow **Duplicates** in `review-point-format.md`: only points on the same binder about the same issue are duplicates. Then prepare the report. Follow `report/report-guide.md`.

Then check the user's role on each binder with `active-workpapers-binders-get`. Only an approver of the binder can raise a review point: the partner, the manager, the reviewer, or a user who can approve. If the user is not an approver on a binder, say so in the first question, and offer two choices for the new points on that binder: add them as internal notes, or do not add them.

Then ask the user two questions:

1. Which items in the **Proposed review points** section to add to the binders. The user replies with one of:
   - `all`
   - point numbers, for example `1, 3, 5-7`
   - `none`
2. Whether to file the report in the binders.

Wait for the user's reply. Then do only what the user chose.

To add the review points, use `active-workpapers-matters-apply`. Make one call with every new review point in `creates[]` and every comment in `updates[]`. The call is all-or-nothing. If there are more than 50 items, make one call for each 50, and if a call fails, tell the user which points are added and which are not.

- For a new review point, create a matter on its binder with `kind` `InternalNote` and `noteType` `ReviewPoint`. The title is the **Title**. The text is the **Ask**. For an internal note that the user chose instead, use `noteType` `InternalNote`.
- For a comment, post the **Comment** on the pre-existing review point. If the comment reopens the review point, set it to unresolved.

Do not put the **Finding** or any id in the binder text. The full findings are in the report.

To file the report:

1. Upload the `.html` file of the report as a document, once. If the report has the binders of one entity only, upload it against that client. If it has the binders of two or more entities, upload it against the client group, so that no entity's figures are filed against another entity. Set the source to `InternalGenerated` and the visibility to `Internal`. Use the `active-documents-upload` skill if it is available. If not:
   1. Call `active-documents-uploads-start`. It returns an upload URL and an `uploadToken`.
   2. Send the file to the upload URL with an HTTP `PUT`. Check that it succeeded. If it did not, stop and tell the user.
   3. Call `active-documents-documents-create` with the `uploadToken`.
2. Attach the document to each binder in the report with `active-workpapers-binders-attach`. Give the document id and the document name. Use the General section. Get its id with `active-workpapers-binders-sections-list`. If the binder has no General section, ask the user which section to use. If the call is rejected because the section has several records, call again with the `recordId` of the record that fits from the candidates. If none clearly fits, ask the user.

### 7. Clean up

When the user's choices are done, delete the evidence packs in the run folder. They hold copies of client tax returns, bank statements and other client documents.

Then check whether the report is only in the run folder. If it was published as an artifact, or filed against the binders, delete the run folder as well. If it was neither, the `.html` file is the only copy of the review: give the user its path and ask whether to keep it. Move it out of the run folder if they want it, then delete the run folder.
