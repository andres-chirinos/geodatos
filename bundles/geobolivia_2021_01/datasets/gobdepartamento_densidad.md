---
type: "Dataset"
title: "La Paz, Altiplano - Densidad poblacional"
description: "Zonificacion Agroecologica y Socioeconomica de la Cuenca del Altiplano del Departamento de La Paz"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobDepartamento.densidad"
    title: "Ítem archivado en Archive.org (GobDepartamento.densidad)"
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
      es: "La Paz, Altiplano - Densidad poblacional"
    alt_label:
      - "GobDepartamento:densidad"
      - "GobDepartamento.densidad"
  distributions:
    - ref: "https://archive.org/download/GobDepartamento.densidad/GobDepartamento:densidad.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 273644
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# La Paz, Altiplano - Densidad poblacional

Zonificacion Agroecologica y Socioeconomica de la Cuenca del Altiplano del Departamento de La Paz

## Ficha técnica

- **Capa original:** `GobDepartamento:densidad`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobDepartamento.densidad`](https://archive.org/details/GobDepartamento.densidad)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobDepartamento.densidad) (`https://archive.org/details/GobDepartamento.densidad`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
