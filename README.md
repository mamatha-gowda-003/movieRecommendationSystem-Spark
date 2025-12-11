# Movie Recommendation System

A web-based movie recommendation application built with Python Flask that provides personalized movie suggestions based on user ratings.

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Flask](https://img.shields.io/badge/flask-%23000.svg?style=for-the-badge&logo=flask&logoColor=white)
![HTML5](https://img.shields.io/badge/html5-%23E34F26.svg?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/css3-%231572B6.svg?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/javascript-%23323330.svg?style=for-the-badge&logo=javascript&logoColor=%23F7DF1E)

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Data Format](#data-format)
- [How It Works](#how-it-works)
- [Contributing](#contributing)
- [License](#license)

## Features

- 🎬 Personalized movie recommendations based on user ratings
- ⭐ View previous ratings for each user
- 🔄 Dynamic data loading from CSV files with manual reload option
- 🌐 Responsive web interface with modern UI design
- 📱 User-friendly interface for selecting users and number of recommendations
- 🔧 RESTful API endpoints for integration

## Project Structure

```
Movie/
└── backend/
    ├── data/
    │   ├── frontend/
    │   │   ├── index.html
    │   │   ├── script.js
    │   │   └── style.css
    │   ├── movies.csv
    │   └── ratings.csv
    ├── app.py
    └── model.py
```

## Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

## Installation

1. Clone the repository or download the project files:
   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:
   ```bash
   cd Movie
   ```

3. Install Flask:
   ```bash
   pip install flask
   ```

## Usage

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Run the Flask application:
   ```bash
   python app.py
   ```

3. Open your web browser and go to:
   ```
   http://127.0.0.1:5000
   ```

4. Use the web interface to:
   - Select a User ID from the dropdown (1-4)
   - Choose the number of recommendations (1-5)
   - Click "Get Recommendations" to see movie suggestions
   - View previous ratings in the "Your Previous Ratings" section

## API Endpoints

| Endpoint | Method | Description | Request Body | Response |
|---------|--------|-------------|--------------|----------|
| `/` | GET | Serve the main web interface | - | HTML page |
| `/recommend` | POST | Get movie recommendations for a user | `{"user_id": int, "num": int}` | `{"recommendations": [string]}` |
| `/user-ratings/<user_id>` | GET | Get ratings for a specific user | - | `{"ratings": [{"movie": string, "rating": float}]}` |
| `/reload-data` | POST | Reload data from CSV files | - | `{"message": string}` |

## Data Format

### movies.csv
Contains movie information:
```csv
movieId,title
10,Titanic
11,Avatar
...
```

### ratings.csv
Contains user ratings:
```csv
userId,movieId,rating
1,10,4
1,11,5
...
```

## How It Works

1. **Data Loading**: The system reads movie and rating data from CSV files when needed.

2. **Recommendation Algorithm**: 
   - Calculates average ratings for each movie based on all user ratings
   - Sorts movies by average rating in descending order
   - Returns the top N movies as recommendations

3. **Dynamic Updates**: 
   - Data is reloaded on each request to ensure freshness
   - Manual reload option available via the "Reload Data" button

## Contributing

1. Fork the repository
2. Create a feature branch:
   ```bash
   git checkout -b feature-name
   ```
3. Commit your changes:
   ```bash
   git commit -am 'Add new feature'
   ```
4. Push to the branch:
   ```bash
   git push origin feature-name
   ```
5. Create a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

Built with ❤️ using Python Flask
