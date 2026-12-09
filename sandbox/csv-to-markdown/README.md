# csv-to-markdown

A tiny CLI that turns a CSV file into a Markdown table.

No dependencies. Node.js built-ins only.

## Run it

```bash
node csv-to-markdown.js sample.csv
```

## Example

Input (`sample.csv`):

```csv
Name,Role,City
Alice,Product Manager,"San Jose, CA"
Bob,Engineer,Seattle
Carol,Designer,"Austin, TX"
```

Output:

```markdown
| Name | Role | City |
| --- | --- | --- |
| Alice | Product Manager | San Jose, CA |
| Bob | Engineer | Seattle |
| Carol | Designer | Austin, TX |
```

Quoted fields containing commas (like `"San Jose, CA"`) stay in one cell.
Doubled quotes inside a quoted field (`""`) become a single `"`.

## Edge cases

- Empty CSV file: prints `No data: the CSV file is empty.` instead of crashing.
- No file argument: prints usage and exits with code 1.
- Missing file: prints an error and exits with code 1.
