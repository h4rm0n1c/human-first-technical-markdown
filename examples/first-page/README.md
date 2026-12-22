# prune

Prune is a robust and flexible solution for backup lifecycle management. It facilitates automated retention of recent backup artifacts and streamlines storage utilisation.

## Usage

`python3 prune.py <folder>`

The utility retains the 5 most recent backups, determined by filename, and removes the remainder. The retention count is configurable, and any backup format is supported. An error is returned where the folder is invalid.
