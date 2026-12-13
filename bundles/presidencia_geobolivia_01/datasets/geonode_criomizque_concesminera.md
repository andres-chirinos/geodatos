---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Concesiones Mineras_ Bolivia"
description: "El mapa muestra las áreas de Concesión Minera en la zona Plan Director de la Cuenca del Río Mizque, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_concesminera/metadata.json"
    title: "Metadatos de geonode:criomizque_concesminera en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_concesminera/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Concesiones Mineras_ Bolivia"
    alt_label:
      - "geonode:criomizque_concesminera"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16708
      sha256: "2095c236c431ac02289f34afbca4687d505843e1f6582b8494c5d0859fef592f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 52093
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28480
      sha256: "a8d1e03d62ca20f0fe59466c3500c58c30e5d16d50383e19caf005c6004473f5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_concesminera/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_concesminera/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_concesminera/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.61644, -18.289802, -64.322833, -17.79632]
---

# Plan Director Cuenca Río Mizque - Concesiones Mineras_ Bolivia

El mapa muestra las áreas de Concesión Minera en la zona Plan Director de la Cuenca del Río Mizque, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_concesminera`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-65.61644, -18.289802, -64.322833, -17.79632]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_concesminera/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_concesminera`).
[^metadata]: Metadatos de geonode:criomizque_concesminera en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_concesminera/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_concesminera/datapackage.json`).
