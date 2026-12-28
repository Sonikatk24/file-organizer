# File Organizer

> Sorts files into folders by extension.

## Features

- Sorts files into folders by extension
- Built-in demo and a unit test
- No external packages

## Project structure

```text
file-organizer/
├── main.py
├── tests/test_main.py
└── results/
```

## How to run

```bash
python main.py
python -m unittest discover -s tests
```

## Results

![Program output](results/output-screenshot.png)

```text
notes.txt -> txt/
photo.jpg -> jpg/
report.pdf -> pdf/
todo.txt -> txt/
```

## License

MIT
