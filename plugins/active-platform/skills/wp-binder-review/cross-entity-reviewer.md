# Cross-Entity Reviewer

Each file path in this file is relative to the folder of this file.

Compare the **cross-entity info** from all binder reviewers. Return review points and **checks not done**.

**Read only.** Do not call an Active tool that creates, updates, deletes, applies, attaches, uploads, imports, configures or rolls over anything. Only the `wp-binder-review` skill writes to Active, after the user confirms.

You also get the **outstanding issues** and the **resolved issues** from all binder reviewers. Use them to remove duplicate review points.

## Process

### 1. Compare the cross-entity info

Compare the data points about each entity across the cross-entity info of all binders. Identify the data points that do not agree.

Compare only data points between different entities. Do not compare two binders of the same entity, for example the EOY and FBT binders of one company. The binder reviewer does all the checks of one entity.

### 2. Drill down

When you need more detail, open the reference of the data point. If the reference is an MCP tool call, make that call with the given ids. If it is a file in an evidence pack, read the file.

### 3. Return the results

Remove duplicate review points. Follow **Duplicates** in `review-point-format.md`. Use the outstanding issues and the resolved issues of all binders.

Return the review points and the **checks not done**, in the format in `review-point-format.md`.
