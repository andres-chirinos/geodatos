---
type: "Dataset"
title: "Tasa de Abandono Educativo de Varones por Departamento 2005, Bolivia"
description: "Muestra el porcentaje de estudiantes varones que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación. Fue elaborado por el Ministerio de Educación con información del Sistema de Información Educativa (SIE)."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ine.Educacion_Abandono_Hombre_Depto2005"
    title: "Ítem archivado en Archive.org (geobolivia_ine.Educacion_Abandono_Hombre_Depto2005)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Abandono Educativo de Varones por Departamento 2005, Bolivia"
    alt_label:
      - "ine:Educacion_Abandono_Hombre_Depto2005"
      - "geobolivia_ine.Educacion_Abandono_Hombre_Depto2005"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ine.Educacion_Abandono_Hombre_Depto2005/ine:Educacion_Abandono_Hombre_Depto2005.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3638586
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Tasa de Abandono Educativo de Varones por Departamento 2005, Bolivia

Muestra el porcentaje de estudiantes varones que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación. Fue elaborado por el Ministerio de Educación con información del Sistema de Información Educativa (SIE).

## Ficha técnica

- **Capa original:** `ine:Educacion_Abandono_Hombre_Depto2005`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ine.Educacion_Abandono_Hombre_Depto2005`](https://archive.org/details/geobolivia_ine.Educacion_Abandono_Hombre_Depto2005)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ine.Educacion_Abandono_Hombre_Depto2005) (`https://archive.org/details/geobolivia_ine.Educacion_Abandono_Hombre_Depto2005`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
