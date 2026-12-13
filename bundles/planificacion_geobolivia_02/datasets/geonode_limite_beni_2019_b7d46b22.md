---
type: "Dataset"
title: "Límite Administrativo Departamento Beni (2019)"
description: "Se muestra el límite del departamento del Beni que fue utilizado en el desarrollo el Plan del Uso del Suelo (PLUS), este límite tiene carácter referencial, información obtenida del Viceministerio de Tierras a noviembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_beni_2019_b7d46b22/metadata.json"
    title: "Metadatos de geonode:limite_beni_2019_b7d46b22 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_beni_2019_b7d46b22/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite Administrativo Departamento Beni (2019)"
    alt_label:
      - "geonode:limite_beni_2019_b7d46b22"
      - "geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 330638
      sha256: "8c8e2df64d52e1b9a238f7def6212f7c94d32fe76df966a015abc8019571d069"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 637317
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61585
      sha256: "f6eb7cb4ede953ea23d761d80d9891fb5e8c71750328f0b45b4a36543f48ec80"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_beni_2019_b7d46b22/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_beni_2019_b7d46b22/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_beni_2019_b7d46b22/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.563893, -17.166834, -61.515785, -10.380618]
---

# Límite Administrativo Departamento Beni (2019)

Se muestra el límite del departamento del Beni que fue utilizado en el desarrollo el Plan del Uso del Suelo (PLUS), este límite tiene carácter referencial, información obtenida del Viceministerio de Tierras a noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:limite_beni_2019_b7d46b22`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.563893, -17.166834, -61.515785, -10.380618]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_beni_2019_b7d46b22/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limite_beni_2019_b7d46b22`).
[^metadata]: Metadatos de geonode:limite_beni_2019_b7d46b22 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_beni_2019_b7d46b22/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limite_beni_2019_b7d46b22/datapackage.json`).
