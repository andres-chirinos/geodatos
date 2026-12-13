---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Presas"
description: "El mapa muestra la georreferenciación e información relevante de las 10 presas ubicadas en el área de intervención de la Cuenca del Lago Poopó. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_presas/metadata.json"
    title: "Metadatos de geonode:cpoopo_presas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_presas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Presas"
    alt_label:
      - "geonode:cpoopo_presas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5322
      sha256: "c2e8f5116dd68983af80058283356732face7ce319a711c17f89070751e560ae"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5260
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20466
      sha256: "29e834670eee9d965bd428f5d6389e7a37b9658e80e4830505044cb9a6c7988f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_presas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_presas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_presas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.9608, -19.4198, -66.6897, -17.2647]
---

# Plan Director Cuenca Lago Poopó - Presas

El mapa muestra la georreferenciación e información relevante de las 10 presas ubicadas en el área de intervención de la Cuenca del Lago Poopó. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_presas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-67.9608, -19.4198, -66.6897, -17.2647]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_presas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_presas`).
[^metadata]: Metadatos de geonode:cpoopo_presas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_presas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_presas/datapackage.json`).
