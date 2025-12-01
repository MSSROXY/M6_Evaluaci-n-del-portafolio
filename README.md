# 👩‍💻 Teoría Django
En las carpetas Ejercio 1 y Ejercicio 2 están la información sobre características fundamentales del framework Django y principales características

# 🛒 Proyecto Django – Gestión de Productos con Autenticación y Permisos

Este proyecto es una aplicación web construida con **Django** para gestionar productos. Incluye visualización, registro (con permisos), autenticación de usuarios, y un panel administrativo. La interfaz utiliza **Bootstrap** y un `base.html` con un navbar reutilizable.

---

## 📌 Características Principales

- Listado de productos (vistas protegidas).  
- Registro de productos mediante formularios de Django.  
- Autenticación: login / logout.  
- Autorización: solo **superusuarios** y usuarios del grupo **Administradores** pueden registrar productos.  
- Panel de administración (`/admin/`) para gestionar usuarios, grupos, permisos y productos.  
- Templates con Bootstrap y un `base.html` compartido (navbar dinámico).

---

## ✅ Pruebas y comprobaciones

Usuario no autenticado → al intentar acceder a productos/ es redirigido a /login/.

Usuario autenticado (no admin) → puede ver productos pero no crear.

Superusuario o miembro del grupo Administradores → puede acceder a /productos/nuevo/ y crear productos.

