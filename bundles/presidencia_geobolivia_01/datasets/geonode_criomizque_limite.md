---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Límite de la Cuenca, Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Mizque ubicada en los departamentos: Cochabamba y Santa Cruz, con una superficie aproximada de 10.470,89 Km2, a escala 1:250.000. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_limite/metadata.json"
    title: "Metadatos de geonode:criomizque_limite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_limite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Límite de la Cuenca, Bolivia"
    alt_label:
      - "geonode:criomizque_limite"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 355473
      sha256: "8f9ae1ea380354d7ef48ee02d625831a07fd9b572ed31dd500b785625a718f93"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 682936
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52957
      sha256: "166bc7aeb0eb13a8ee771acc80868f819585f64611af5d513c437861266a8564"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_limite/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_limite/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_limite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791863, -18.734165, -64.111134, -17.490287]
---

# Plan Director Cuenca Río Mizque - Límite de la Cuenca, Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Mizque ubicada en los departamentos: Cochabamba y Santa Cruz, con una superficie aproximada de 10.470,89 Km2, a escala 1:250.000. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_limite`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.791863, -18.734165, -64.111134, -17.490287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_limite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_limite`).
[^metadata]: Metadatos de geonode:criomizque_limite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_limite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_limite/datapackage.json`).
