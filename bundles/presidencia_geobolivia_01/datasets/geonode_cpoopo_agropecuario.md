---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Agropecuarios_ Bolivia 2018"
description: "El mapa muestra la georreferenciación e información relevante de los Programas Agropecuarios del Plan Director de la Cuenca del Lago Poopó, 193 proyectos relacionados a los rubros: Agrícola, Pecuario, Saneamiento y Viales. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agropecuario/metadata.json"
    title: "Metadatos de geonode:cpoopo_agropecuario en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agropecuario/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Agropecuarios_ Bolivia 2018"
    alt_label:
      - "geonode:cpoopo_agropecuario"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28165
      sha256: "8e2d3b08d3dad4bacc0f0c82873d4ac9dd876ae1d474e9e9ba530cf4aaa42eb5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 126828
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44214
      sha256: "6481b2dfd6d29b5ef84313738aecaef8dae37762d2205ef5cf9d0fe733bef651"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agropecuario/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agropecuario/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agropecuario/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.028023, -19.52964, -66.647186, -17.240028]
---

# Plan Director Cuenca Lago Poopó - Agropecuarios_ Bolivia 2018

El mapa muestra la georreferenciación e información relevante de los Programas Agropecuarios del Plan Director de la Cuenca del Lago Poopó, 193 proyectos relacionados a los rubros: Agrícola, Pecuario, Saneamiento y Viales. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_agropecuario`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 193
- **Extensión WGS84:** `[-68.028023, -19.52964, -66.647186, -17.240028]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agropecuario/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agropecuario`).
[^metadata]: Metadatos de geonode:cpoopo_agropecuario en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agropecuario/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agropecuario/datapackage.json`).
