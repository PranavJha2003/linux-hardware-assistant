# Linux Hardware AI Assistant

A locally running conversational AI assistant that answers questions about Linux computer hardware using Python, Ollama, and Qwen 2.5 3B.

The application collects real hardware information from the Linux operating system, uses an LLM to identify the appropriate hardware inspection tool, and presents the retrieved information in natural language.

## Features

- **CPU Detection:** Processor model, architecture, physical cores, logical CPUs, threads and maximum frequency.
- **RAM Monitoring:** Total memory, used memory, free memory, available memory and swap statistics.
- **Storage Detection:** Disk devices, capacity, model, transport and storage type.
- **GPU Detection:** Graphics controllers identified through PCI information.
- **Natural Language Interaction:** Ask hardware questions conversationally.
- **Local LLM:** Uses Qwen 2.5 3B through Ollama.
- **Controlled Tool Execution:** Only predefined and registered Python tools can be executed.
- **Error Handling:** Handles unavailable utilities, timeouts and invalid LLM responses.
- **Conversation Context:** Maintains conversation history during the application session.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Ollama | Local LLM runtime |
| Qwen 2.5 3B | Natural-language understanding and response generation |
| Linux utilities | Hardware information collection |
| JSON | Structured hardware data |
| pytest | Automated testing |
| Git | Version control |

## Project Architecture

```text
linux-hardware-assistant/
│
├── assistant/
│   ├── llm.py
│   ├── prompts.py
│   ├── router.py
│   └── response.py
│
├── config/
│   └── settings.py
│
├── core/
│   ├── executor.py
│   ├── permissions.py
│   └── registry.py
│
├── parsers/
│   ├── cpu_parser.py
│   ├── gpu_parser.py
│   ├── memory_parser.py
│   └── storage_parser.py
│
├── tools/
│   ├── cpu.py
│   ├── gpu.py
│   ├── memory.py
│   ├── storage.py
│   └── system_info.py
│
├── tests/
│   ├── test_cpu.py
│   ├── test_executor.py
│   ├── test_gpu.py
│   ├── test_memory.py
│   ├── test_router.py
│   ├── test_storage.py
│   └── test_tool_failures.py
│
├── main.py
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## How It Works

1. The user enters a natural-language hardware question.
2. The router sends the question and system instructions to the local Qwen model.
3. The LLM returns a JSON response identifying the required predefined tool.
4. The permissions module validates the requested tool.
5. The executor runs the authorized Python function.
6. The hardware tool collects information from Linux.
7. The parser converts the collected information into structured data.
8. The response module generates a human-readable answer.
9. The application displays the answer to the user.

### Architecture Flow

```text
             User Question
                   |
                   v
                main.py
                   |
                   v
              LLM Router
                   |
                   v
             Ollama / Qwen
                   |
                   v
             Tool Selection
                   |
                   v
          Permission Validation
                   |
                   v
              Tool Executor
                   |
          +--------+--------+
          |        |        |
         CPU      RAM     Storage     GPU
          |        |        |          |
          +--------+--------+----------+
                   |
                   v
             Structured JSON
                   |
                   v
             Response Module
                   |
                   v
          Human-readable Answer
```

## Requirements

- Linux operating system.
- Python with pip and virtual environment support.
- Ollama.
- Qwen 2.5 3B model.
- Linux hardware utilities:
  - `lscpu`
  - `lsblk`
  - `lspci`
- Git.

The project was developed and tested on Ubuntu 22.04.

## Installation

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd linux-hardware-assistant
```

### 2. Install system utilities

On Ubuntu:

```bash
sudo apt update
sudo apt install util-linux pciutils
```

### 3. Create a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### 6. Download the local model

```bash
ollama pull qwen2.5:3b
```

Verify the model:

```bash
ollama list
```

### 7. Start the application

```bash
python main.py
```

## Example Questions

The assistant supports questions such as:

**CPU**
- Which processor does my laptop have?
- How many physical cores does my CPU have?
- What is my processor's maximum frequency?

**RAM**
- How much RAM is installed?
- How much RAM is currently available?
- How much swap memory is configured?

**Storage**
- Which SSD do I have?
- What is the capacity of my storage device?
- Is my storage device an SSD or HDD?

**GPU**
- Which graphics controller is installed?
- What GPU information is available?

**General Knowledge**
- What is the difference between RAM and ROM?
- What is the difference between CPU and GPU?

## Configuration

The application configuration is maintained in:

```text
config/settings.py
```

Default configuration:

- Ollama API: `http://127.0.0.1:11434/api/chat`
- Model: `qwen2.5:3b`
- Request timeout: 120 seconds.

The API URL and model name can also be overridden using environment variables:

```bash
export OLLAMA_API_URL=http://127.0.0.1:11434/api/chat
export OLLAMA_MODEL=qwen2.5:3b
```

## Running Tests

Run the complete automated test suite:

```bash
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest tests/ -v
```

The plugin-autoload setting can be useful in environments with unrelated installed pytest plugins.

### Test Coverage

The project currently contains 30 automated tests covering:

- CPU information parsing.
- Memory information parsing.
- Storage information parsing.
- GPU information parsing.
- Tool authorization.
- Tool execution.
- Invalid LLM responses.
- Unauthorized tool requests.
- Missing hardware utilities.
- Hardware inspection timeouts.
- Missing system information files.

**Latest test result: 30 passed.**

## Security and Reliability

The application incorporates the following safeguards:

- Predefined tool registry.
- Application-level tool allow-list.
- Validation of LLM-generated tool selections.
- Fixed subprocess argument lists.
- `shell=False` for subprocess execution.
- Subprocess timeouts.
- Error handling for unavailable hardware utilities.
- Structured JSON responses.
- Validation of malformed LLM output.

The LLM does not directly execute arbitrary terminal commands.

**Security limitation:** The application-level allow-list is not a complete operating-system sandbox. The Python process still operates with the privileges of the user running it.

## Limitations

- Hardware detection currently targets Linux.
- GPU identification depends on available PCI information and may not always provide an exact commercial model name.
- LLM responses depend on the locally installed model.
- Conversation history is maintained only during the running session.
- The application does not currently provide a graphical user interface.
- Hardware information is collected locally when the corresponding tool is invoked.

## Future Improvements

- Add support for more Linux distributions.
- Improve GPU model identification.
- Add battery and temperature monitoring.
- Introduce a graphical interface.
- Add more hardware diagnostic tools.
- Expand automated test coverage.
- Improve conversational memory and context handling.

## License

This project is available for educational and development purposes.
