---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Centro de Salud, Bolivia"
description: "El mapa muestra la localización de los 146 centros de salud que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, los tipos son: Centro de Salud (88), Centro con Camas (18), Puesto de Salud (24), Hospital de 2do. nivel (11), Hospital de 3er. nivel (3), Instituto Especializado (2)…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centrosalud/metadata.json"
    title: "Metadatos de geonode:crocha_centrosalud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centrosalud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Centro de Salud, Bolivia"
    alt_label:
      - "geonode:crocha_centrosalud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12014
      sha256: "c6ca18c9c7c614895c1bc22c86c3c9923aceff643c7572da8b69c283e1ad65dd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44481
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28265
      sha256: "2e024f2ae3a09e6f484dcbcdd5f38c31748d104f269333e8959e8cd6a7ba6cc4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centrosalud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centrosalud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centrosalud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.467227, -17.808, -65.626634, -17.297]
---

# Plan Director Cuenca Río Rocha - Centro de Salud, Bolivia

El mapa muestra la localización de los 146 centros de salud que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, los tipos son: Centro de Salud (88), Centro con Camas (18), Puesto de Salud (24), Hospital de 2do. nivel (11), Hospital de 3er. nivel (3), Instituto Especializado (2). Dato del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2016, a escala 1:250.000.

## Ficha técnica

- **Capa original:** `geonode:crocha_centrosalud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 146
- **Extensión WGS84:** `[-66.467227, -17.808, -65.626634, -17.297]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centrosalud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_centrosalud`).
[^metadata]: Metadatos de geonode:crocha_centrosalud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centrosalud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_centrosalud/datapackage.json`).
