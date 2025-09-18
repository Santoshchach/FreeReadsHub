# Free Library

## Overview

Free Library is a Flask web application that provides free access to books by integrating with the Open Library API. The application offers a clean, professional interface where users can search for books, browse by categories, and access detailed book information. All books are completely free to read and download through Open Library's services.

The application emphasizes accessibility and user experience with a responsive design built on Bootstrap 5, comprehensive search functionality, and organized category browsing. It serves as a gateway to Open Library's vast collection of public domain and freely available books.

## Recent Changes

**September 18, 2025**: Complete Free Library Flask application implemented
- Created professional Flask web application with modern UI design
- Integrated Open Library API for comprehensive book data access
- Implemented search functionality by title, author, and subject
- Added book categories and detailed book pages
- Configured responsive Bootstrap 5 design with custom styling
- Set up Flask workflow for Replit hosting

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Flask for server-side rendering
- **CSS Framework**: Bootstrap 5 for responsive design and UI components
- **JavaScript**: Vanilla JavaScript for client-side interactions (search functionality, lazy loading, toast notifications)
- **Static Assets**: Organized in standard Flask structure with separate CSS and JS files

### Backend Architecture
- **Web Framework**: Flask with minimal configuration for simplicity
- **API Integration**: RESTful integration with Open Library API for book data
- **Session Management**: Flask session handling with configurable secret key
- **Error Handling**: Custom error pages and graceful API failure handling

### Data Flow
- **Book Search**: Direct API calls to Open Library search endpoint with query parameters
- **Book Details**: Fetched from Open Library work and edition endpoints
- **Cover Images**: Served directly from Open Library's cover API
- **No Local Storage**: All data is fetched in real-time from external APIs

### Route Structure
- **Home Route** (`/`): Landing page with search interface and featured content
- **Search Route** (`/search`): Book search results with pagination
- **Categories Route** (`/categories`): Browse books by genre/subject
- **Category Books Route** (`/category/<category>`): Books within specific category
- **Book Details Route** (`/book/<book_id>`): Detailed book information page

### Design Patterns
- **Template Inheritance**: Base template with block structure for consistent layout
- **Separation of Concerns**: Clear distinction between presentation, business logic, and data access
- **Error Handling**: Centralized error page template for consistent user experience
- **Responsive Design**: Mobile-first approach with Bootstrap grid system

## External Dependencies

### Core Framework
- **Flask**: Python web framework for routing and template rendering
- **Requests**: HTTP library for API communication with Open Library

### Frontend Libraries
- **Bootstrap 5**: CSS framework via CDN for responsive design and components
- **Bootstrap Icons**: Icon library via CDN for UI elements

### External APIs
- **Open Library API**: Primary data source for book information
  - Search endpoint: `https://openlibrary.org/search.json`
  - Work/Edition endpoints: `https://openlibrary.org/works/` and `/books/`
  - Cover images: `https://covers.openlibrary.org/b/`

### Environment Configuration
- **SESSION_SECRET**: Environment variable for Flask session security
- **Deployment**: Configured for Replit hosting with fallback configurations