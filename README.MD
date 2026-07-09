# JSXScript Automation

A web-based automation tool built with Flask to automate Adobe After Effects rendering using JSXScript (ExtendScript).

## Features

- Select After Effects template
- Customize text
- Customize text color
- Automatically render video using Adobe After Effects
- Download rendered video

## Technologies

- Python
- Flask
- HTML / CSS / JavaScript
- Adobe After Effects
- JSXScript (ExtendScript)

## Installation

1. Clone this repository.
2. Install the required packages.
3. Update the `AFTERFX_PATH` variable in `app.py` to match your Adobe After Effects installation path.
4. Place your `.aep` template files inside the `assets` folder.
5. Run the application.

```bash
python app.py
```

## After Effects Template Requirements

To ensure the automation script works correctly, every `.aep` template must follow these requirements:

- The composition to be rendered **must be the first item** in the After Effects Project panel (`app.project.item(1)`).
- The composition must contain the following text layers:
  - `Text Layer`
  - `Text Layer 2`
  - `Text Layer 3`
  - `Text Layer 4`
- A layer named **Control Layer** must exist.
- The **Control Layer** must contain a **Color Control** effect.
- Save all `.aep` template files inside the `assets` folder.

## License

This project is intended for educational purposes.