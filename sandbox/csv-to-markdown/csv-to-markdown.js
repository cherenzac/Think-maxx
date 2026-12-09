#!/usr/bin/env node
// csv-to-markdown.js
// Tiny CLI: turn a CSV file into a Markdown table.
// Usage: node csv-to-markdown.js <file.csv>
// Node.js built-ins only. No dependencies.

const fs = require('fs');

function parseCsv(text) {
  const rows = [];
  let row = [];
  let field = '';
  let inQuotes = false;

  for (let i = 0; i < text.length; i++) {
    const ch = text[i];

    if (inQuotes) {
      if (ch === '"') {
        // Escaped quote ("") inside a quoted field.
        if (text[i + 1] === '"') {
          field += '"';
          i++;
        } else {
          inQuotes = false;
        }
      } else {
        field += ch;
      }
    } else if (ch === '"') {
      // Quote at the start of a field opens a quoted field;
      // a quote mid-field is kept literally.
      if (field === '') {
        inQuotes = true;
      } else {
        field += ch;
      }
    } else if (ch === ',') {
      row.push(field);
      field = '';
    } else if (ch === '\r') {
      // Ignore CR; LF (or EOF) ends the row.
    } else if (ch === '\n') {
      row.push(field);
      field = '';
      rows.push(row);
      row = [];
    } else {
      field += ch;
    }
  }

  // Last row, if the file does not end with a newline.
  if (field !== '' || row.length > 0) {
    row.push(field);
    rows.push(row);
  }

  // Drop rows that are entirely empty (e.g. trailing blank lines).
  return rows.filter((r) => r.some((cell) => cell.trim() !== ''));
}

function escapeCell(cell) {
  return cell.trim().replace(/\r\n|\r|\n/g, ' ').replace(/\|/g, '\\|');
}

function main() {
  const file = process.argv[2];

  if (!file) {
    console.error('Usage: node csv-to-markdown.js <file.csv>');
    process.exit(1);
  }

  let text;
  try {
    text = fs.readFileSync(file, 'utf8');
  } catch (err) {
    console.error(`Error: cannot read "${file}": ${err.message}`);
    process.exit(1);
  }

  if (text.trim() === '') {
    console.log('No data: the CSV file is empty.');
    return;
  }

  const rows = parseCsv(text);

  if (rows.length === 0) {
    console.log('No data: the CSV file is empty.');
    return;
  }

  const header = rows[0];
  const separator = header.map(() => '---');

  const formatRow = (r) => `| ${r.map(escapeCell).join(' | ')} |`;

  console.log(formatRow(header));
  console.log(formatRow(separator));
  for (const r of rows.slice(1)) {
    const padded = [...r];
    while (padded.length < header.length) {
      padded.push('');
    }
    console.log(formatRow(padded));
  }
}

main();
