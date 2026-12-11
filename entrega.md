Entrega del examen DevSecOps

Alumno: Rubén Soto Ramos
Curso: 2.º ASIR
Fecha: 11/12/2026

1. Repositorio y copia en Drive

Repositorio GitHub

Workflow CI/CD

Copia en Drive: pendiente de subir.

2. Última ejecución correcta

Pipeline con las cinco etapas en verde

3. Imagen publicada en GHCR

GitHub Container Registry

Imagen: ghcr.io/rubensoto07/examen-devsecops

Etiqueta SHA: 001872602103774a8483a98efc24a1fbb2dd2023

Etiqueta adicional: latest

4. Prueba de despliegue automático

Se ha actualizado la aplicación de la versión 1.0.0 a la versión 2.0.0 mediante GitHub Actions, sin realizar un despliegue manual.

Aplicación en producción

Health Check

Ejecución del despliegue automático

Captura antes

Captura después

5. Prueba de bloqueo del pipeline

Se ha provocado un fallo intencionado en pytest, impidiendo la ejecución de build, scan y deploy. Posteriormente, se ha corregido el error y las cinco etapas han vuelto a finalizar correctamente.

Pipeline fallido

Pipeline corregido

Captura del fallo

Captura de la recuperación
