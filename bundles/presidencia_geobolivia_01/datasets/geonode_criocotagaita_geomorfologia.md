---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Geomorfologia_ Bolivia"
description: "El mapa muestra la información relevante de la geomorfología de la superficie terrestre en el marco del Plan Director de la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_geomorfologia/metadata.json"
    title: "Metadatos de geonode:criocotagaita_geomorfologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_geomorfologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Geomorfologia_ Bolivia"
    alt_label:
      - "geonode:criocotagaita_geomorfologia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 303791
      sha256: "1e343a6380a980a486ccbd7c69029d75591a5ecd5cbcd6f10606b0ebe5326116"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 694302
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 147158
      sha256: "bee2155ed26409b306c5182d61df310978209a1599fdf500b96fc2bb46d5bccd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_geomorfologia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_geomorfologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_geomorfologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.369667, -21.375014, -65.416008, -20.295408]
---

# Plan Director Cuenca Río Cotagaita - Geomorfologia_ Bolivia

El mapa muestra la información relevante de la geomorfología de la superficie terrestre en el marco del Plan Director de la Cuenca del Río Cotagaita. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criocotagaita_geomorfologia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-66.369667, -21.375014, -65.416008, -20.295408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_geomorfologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criocotagaita_geomorfologia`).
[^metadata]: Metadatos de geonode:criocotagaita_geomorfologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_geomorfologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criocotagaita_geomorfologia/datapackage.json`).
