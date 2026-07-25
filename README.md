# FastAPI Learning

A learning repository for mastering FastAPI framework concepts and best practices.

## Overview

This repository contains resources, examples, and projects related to learning and understanding FastAPI, a modern Python web framework for building APIs with type hints and automatic documentation.

## Features

- Core FastAPI concepts and tutorials
- API endpoint examples
- Request/response handling
- Database integration examples
- Authentication and authorization
- Error handling and validation
- API documentation and testing

## Getting Started

### Prerequisites

- Python 3.7+
- pip (Python package installer)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/nilesh5566/FastAPI-Learning.git
cd FastAPI-Learning
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install fastapi uvicorn
```

## Usage

Run the FastAPI application:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Structure

```
FastAPI-Learning/
├── main.py              # Main application entry point
├── requirements.txt     # Project dependencies
├── README.md           # This file
└── ...
```

## Learning Resources

- [Official FastAPI Documentation](https://fastapi.tiangolo.com/)
- [FastAPI GitHub Repository](https://github.com/tiangolo/fastapi)
- [Starlette Documentation](https://www.starlette.io/)

## Contributing

Contributions are welcome! Feel free to:
- Add new examples
- Improve existing code
- Report issues
- Submit pull requests

## License

This project is open source and available under the MIT License.

## Author

nilesh5566

## Contact

For questions or suggestions, feel free to open an issue on the repository.

---

Happy learning with FastAPI! 🚀
