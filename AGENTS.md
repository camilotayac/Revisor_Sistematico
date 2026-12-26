# AGENTS.md

Todo lo que se cree en este proyecto vive dentro de este repositorio (`camilotayac/Revisor_Sistematico`). No se usa configuración global.

## Creación de skills

- Cada skill realiza una sola tarea.
- Si una skill necesita hacer dos o más tareas, se subdivide en skills separadas y se llama a la que haga falta.
- Toda skill debe incluir sus correspondientes metadatos (frontmatter YAML con `name`, `description`, etc.).
- Escribir las instrucciones en forma de listas sencillas.
- Trabajar como en código limpio: cada responsabilidad en su propio archivo, para saber exactamente dónde modificar si algo falla.
- Usar redacción clara y sencilla para que sea fácil de leer y modificar.
