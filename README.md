# yaml-merge

Intelligently merge multiple YAML files with conflict resolution strategies and deep merging for configuration management

## Features

- Deep merge YAML structures recursively with configurable depth
- Multiple conflict resolution strategies: first-wins, last-wins, error-on-conflict, and custom functions
- Array handling options: concatenate, replace, or merge by index
- Preserve YAML comments and formatting using ruamel.yaml
- Support for YAML anchors and references in merged output
- CLI accepts multiple input files and outputs to stdout or file
- Programmatic Python API for use in scripts and applications
- Validate merged output against optional JSON schema
- Handle missing files gracefully with warnings
- Detailed error messages showing conflict locations in YAML path notation
- Dry-run mode to preview merge without writing output
- Support for stdin input and stdout output for pipeline usage

## How to Use

Use this project when you need to:

- Quickly solve problems related to yaml-merge
- Integrate python functionality into your workflow
- Learn how python handles common patterns with click

## Installation

```bash
# Clone the repository
git clone https://github.com/KurtWeston/yaml-merge.git
cd yaml-merge

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

## Built With

- python using click

## Dependencies

- `click>=8.0.0`
- `ruamel.yaml>=0.17.0`
- `pytest>=7.0.0`
- `pytest-cov>=4.0.0`

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
