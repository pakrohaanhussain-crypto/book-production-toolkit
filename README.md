# Book Production Toolkit

Open source tools for automating book interior formatting and publishing prep for KDP, IngramSpark, Barnes & Noble and Lulu.

Built by a book production head who has produced around 40 client books and published 10 to 15 titles, out of real daily production work.

## Why this exists

Independent authors and small publishing teams usually format books by hand in Word or pay for expensive software. Free, scriptable tools for print ready interiors are rare. This toolkit aims to make the process free, fast and repeatable.

## Current features

- `trim_setup.py`: applies print ready page setup (trim size, margins, gutter) to a Word manuscript for KDP and IngramSpark

## Roadmap

- Manuscript cleanup (double spaces, stray formatting, quote and dash normalization)
- Automatic front matter and table of contents
- Pre upload consistency checks (fonts, margins, headers, page numbers)
- Export to print ready PDF and EPUB
- An agent that runs the full workflow from raw manuscript to upload ready files

## Usage

```bash
pip install python-docx
python trim_setup.py manuscript.docx --trim 6x9 --pages 250
```

## Contributing

Issues and pull requests are welcome, especially from authors and formatters who know platform requirements.

## License

MIT
