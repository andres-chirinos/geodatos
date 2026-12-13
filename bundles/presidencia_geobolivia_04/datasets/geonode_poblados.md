---
type: "Dataset"
title: "Mapa de Poblados Sudamérica COSIPLAN_ 2015"
description: "Puntos que representan áreas donde viven las personas, como por ejemplo villas, pueblos,localidades, parajes, etc. No incluye lo consignado en CSP_AL020_N."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poblados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poblados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblados/metadata.json"
    title: "Metadatos de geonode:poblados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Poblados Sudamérica COSIPLAN_ 2015"
    alt_label:
      - "geonode:poblados"
      - "geodatosbolivia_presidencia_geobolivia_geonode_poblados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poblados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6210061
      sha256: "1e27d11b6a6383595b0f55af241ddfeb625a34cced803fcc675bcf75f6eb1a12"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poblados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46315285
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poblados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2097732
      sha256: "f6ff0ff1bd43a32c9cb4e41d36c53eb30efa08b5f20a39d504c7a8ad77b65cb2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblados/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblados/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-90.96162, -54.637686, -32.435186, 13.383497]
---

# Mapa de Poblados Sudamérica COSIPLAN_ 2015

Puntos que representan áreas donde viven las personas, como por ejemplo villas, pueblos,localidades, parajes, etc. No incluye lo consignado en CSP_AL020_N.

## Ficha técnica

- **Capa original:** `geonode:poblados`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_poblados`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poblados)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 119907
- **Extensión WGS84:** `[-90.96162, -54.637686, -32.435186, 13.383497]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poblados) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poblados`).
[^metadata]: Metadatos de geonode:poblados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poblados/datapackage.json`).
