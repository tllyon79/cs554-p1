## Application Core

The core of the program lies within `server`. We use the application factory model to only create the Flask object when 
it is needed for something, exposing `wsgi` as direct access to it for purposes such as Gunicorn. The application factory
provides us with a common entrypoint across any script that may decide to serve this application, as well as the ability to 
provide greater separation 

## Application Routing

Our application only features one major route: `/convert?lbs=<number>`. This only supports GET requests, and will convert
the provided number (including decimal, excluding negatives) from pounds to kilograms.

## Automatic Requirements

Upon first import of `server`, it will test to see whether the program's required modules are installed, and attempt to 
install them if they are not. While it is possible this fails, this simplifies the setup for the program immensely. 
