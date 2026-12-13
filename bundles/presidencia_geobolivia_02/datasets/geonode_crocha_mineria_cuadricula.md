---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Concesiones Mineras (Cuadrícula)_ Bolivia 2017"
description: "El mapa muestra la localización de la 126 Cuadrículas mineras que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, la cuadricula minera constituye la unidad de medida de la concesión minera, en reemplazo de la pertenencia minera, una cuadrícula equivale 25 hectáreas. Información…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_cuadricula/metadata.json"
    title: "Metadatos de geonode:crocha_mineria_cuadricula en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_cuadricula/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Concesiones Mineras (Cuadrícula)_ Bolivia 2017"
    alt_label:
      - "geonode:crocha_mineria_cuadricula"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27117
      sha256: "7e83b68d052022f0b1579275f33b55297dca6bb7b0a21f77e897b53d4a0dbef0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 82190
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31655
      sha256: "09e2a278f9d353cf75161e6a842ff43296c6e006d6693b7b1c44187dd26f7489"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_cuadricula/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_cuadricula/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_cuadricula/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.502404, -17.741592, -65.670391, -17.294671]
---

# Plan Director Cuenca Río Rocha - Concesiones Mineras (Cuadrícula)_ Bolivia 2017

El mapa muestra la localización de la 126 Cuadrículas mineras que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, la cuadricula minera constituye la unidad de medida de la concesión minera, en reemplazo de la pertenencia minera, una cuadrícula equivale 25 hectáreas. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_mineria_cuadricula`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 126
- **Extensión WGS84:** `[-66.502404, -17.741592, -65.670391, -17.294671]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_cuadricula/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_mineria_cuadricula`).
[^metadata]: Metadatos de geonode:crocha_mineria_cuadricula en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_cuadricula/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_mineria_cuadricula/datapackage.json`).
