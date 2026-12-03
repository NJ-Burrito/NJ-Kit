# The HTML preview of Bugs

Nothing reaches Jira before the owner has seen it on this page and decided on each item.

**Use the generator when there is one:** `nj-jira/scripts/uat_preview.py` (notes, preview and Bug drafts from one data file) or the project's own review page. Rebuild the page from the data; never edit the HTML by hand.

## The page, top to bottom

1. **Banner:** the service's name and the state, draft or filed.
2. **Big number tiles that filter:** ❌ needs a Bug · 🆕 new · ⏳ not tested · ✅ fixed.
3. **Next step:** one line starting with 👉.
4. **Items, red first:** ❌, 🆕, ⏳, 🚫, then ✅. Each card carries:
   - its number, severity in words, and 📍 the screen
   - the defect in one large line
   - ✅ المطلوب beside ❌ الموجود
   - the screenshot (opens large) or the recording (plays in place)
   - 📄 the source note, word for word
   - the Jira text, folded, with a copy button
5. **A decision on every item:** ✅ اعتماد · ❌ رفض · ✏️ تعديل, with a note field that reject and edit require.
6. **Export** of the decisions. Only approved items are filed.

One tab per service. A ticket someone marked «not a bug» comes first, in a thick red frame, with their name, the date and their comment.

## Look

- Right to left, Arabic labels, dark. Background `#12161c`, cards `#1b212a`, text `#f4f6f8`, secondary `#ccd3dc`.
- State colours, text on its ground: red `#ffb0a6` on `#431a15`, green `#9de8ba` on `#12331f`, amber `#ffd98a` on `#3d2c09`.
- Body 18 px, table and small text 16 px, headings 20 px, big numbers 26 px. Nothing under 16 px, contrast at least 7:1.
- One self-contained file: images inside it, nothing loaded from the network.

When it is built, put a copy on the Desktop and open it.
