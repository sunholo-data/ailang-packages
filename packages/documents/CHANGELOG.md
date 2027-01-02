# Changelog

## Unreleased

DOCX images with percentage or absolute widths now keep their image path and size when the description contains parentheses.

## 0.2.2

DOCX reads now show the previous table row as context for empty comment ranges that end in the next row. The comment stays labeled unanchored. Existing DOCX cache entries are refreshed on the next read.

## 0.2.1

DOCX output now honors whole percentage image widths from 1% to 100% of the template column. A width alone preserves the image aspect ratio.

## 0.2.0

`written` makes docx, pptx, xlsx, odt, ods and odp files from Markdown, with pictures, in one of six looks or that of your own template. `edited` changes words in a docx and
leaves the rest as it is. `offered` now tells the model about both. A document that is there already is never replaced unless the Markdown says so.

## 0.1.0

First release: `read` gives PDF, Office, OpenDocument, RTF and e-book files as Markdown, and reads scans and pictures of text. `offered`, `answer`
and `refusal` fit it to the tools of a harness.
