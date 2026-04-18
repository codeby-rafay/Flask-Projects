# TODO-App

A simple yet functional TODO application built with Flask and SQLAlchemy. This web application allows users to create, read, update, and delete todo items with a clean and intuitive user interface.

## Features

- **Create Todos**: Add new todo items with title and description
- **Update Todos**: Edit existing todos to modify their details
- **Delete Todos**: Remove completed or unwanted todos
- **View All Todos**: Display all todos on the main page with their creation dates
- **Persistent Storage**: Data is stored in SQLite database
- **Responsive UI**: Clean HTML templates with CSS styling
- **User-Friendly**: Simple navigation with dedicated About Us page

## Tech Stack

- **Backend**: Flask 3.1.2
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML, CSS, Jinja2 templating
- **Server**: Gunicorn (for production deployment)
- **Python Version**: 3.13+

### Dependencies

- Flask==3.1.2
- Flask-SQLAlchemy==3.1.1
- SQLAlchemy==2.0.46
- Click==8.3.1
- Werkzeug==3.1.5
- Jinja2==3.1.6
- Gunicorn==25.0.1
- And other utility packages (see requirements.txt)

## Installation

### Prerequisites

- Python 3.13 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory**

   ```bash
   cd TODO-App
   ```

2. **Create and activate a virtual environment**

   On Windows:

   ```bash
   python -m venv env
   env\Scripts\activate
   ```

   On macOS/Linux:

   ```bash
   python3 -m venv env
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

1. **Start the Flask development server**

   ```bash
   python app.py
   ```

   The application will be available at `http://localhost:8000`

2. **Access the web interface**
   - Open your browser and navigate to `http://localhost:8000`
   - You'll see the main todo list page

### Application Features

- **Home Page** (`/`): View all todos and add new ones
- **Add Todo**: Fill in the title and description, then click submit
- **Update Todo** (`/update/<sno>`): Click on a todo to edit its title and description
- **Delete Todo** (`/delete/<sno>`): Delete a todo item
- **About Us** (`/about_us`): View the About Us page

## Project Structure

```
TODO-App/
├── app.py                 # Main Flask application
├── requirements.txt       # Project dependencies
├── README.md             # This file
├── todo.db               # SQLite database (created at runtime)
├── templates/            # HTML templates
│   ├── base.html        # Base template
│   ├── index.html       # Home page (main todo list)
│   ├── update.html      # Update todo page
│   └── about_us.html    # About Us page
└── static/              # Static files
    ├── css/
    │   └── style.css    # Styling
    ├── js/
    │   └── test.js      # JavaScript utilities
    └── Rafay.txt        # Text file
```

## Database Schema

### Todo Model

| Column         | Type        | Properties                           |
| -------------- | ----------- | ------------------------------------ |
| `sno`          | Integer     | Primary Key, Auto-increment          |
| `title`        | String(200) | Required, Not Null                   |
| `desc`         | String(500) | Required, Not Null                   |
| `date_created` | DateTime    | Timestamp, Default: Current UTC time |

## API Routes

| Route           | Method | Description                    |
| --------------- | ------ | ------------------------------ |
| `/`             | GET    | Display all todos              |
| `/`             | POST   | Create a new todo              |
| `/show`         | GET    | Product page (demo)            |
| `/update/<sno>` | GET    | Display update form for a todo |
| `/update/<sno>` | POST   | Update an existing todo        |
| `/delete/<sno>` | GET    | Delete a todo                  |
| `/about_us`     | GET    | Display About Us page          |

## Development

### Running in Debug Mode

The application runs in debug mode by default when using `python app.py`. This enables:

- Automatic reloading when code changes
- Detailed error pages
- Interactive debugger

### Database Operations

The SQLite database (`todo.db`) is automatically created on first run. The database file stores all your todo items persistently.

## Deployment

### Using Gunicorn

For production deployment, use Gunicorn:

```bash
gunicorn --bind 0.0.0.0:8000 app:app
```

See the `Procfile` for deployment configuration details.

## Future Enhancements

- Add user authentication
- Implement todo categories/tags
- Add due dates and priority levels
- Implement todo search functionality
- Add data export features
- Improve UI/UX with modern CSS framework
- Add unit tests

## Contributing

Contributions are welcome! Feel free to:

- Report issues
- Submit pull requests
- Suggest improvements

## License

This project is open source and available under the MIT License.

## Author

Rafay Ali

---

**Purpose**: This is a learning project demonstrating basic Flask, SQLAlchemy, and web development concepts. For production use, consider adding authentication, validation, and additional security measures.

**Happy Coding!**
