---
type: "Dataset"
title: "Área de Protección del Pino del Cerro - GAM Uriondo"
description: "Información geográfica del Área de Protección del Pino del Cerro, con base legal Resolución Ministerial Nº 182/91 de fecha 04 de julio de 1991."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaypinodelcerro/metadata.json"
    title: "Metadatos de geonode:mmaypinodelcerro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaypinodelcerro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área de Protección del Pino del Cerro - GAM Uriondo"
    alt_label:
      - "geonode:mmaypinodelcerro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5052
      sha256: "4cf5978ef43f63d7a8516bccd7c37babfa6dfb427520d46661d7688df80e8451"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1019
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18427
      sha256: "656aab343c705d10f5801ae8bc49d61c6a03c2d463d3363e9f7dec781083b88f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaypinodelcerro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaypinodelcerro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaypinodelcerro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.780037, -21.898384, -64.699603, -21.811971]
---

# Área de Protección del Pino del Cerro - GAM Uriondo

Información geográfica del Área de Protección del Pino del Cerro, con base legal Resolución Ministerial Nº 182/91 de fecha 04 de julio de 1991.

## Ficha técnica

- **Capa original:** `geonode:mmaypinodelcerro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.780037, -21.898384, -64.699603, -21.811971]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaypinodelcerro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaypinodelcerro`).
[^metadata]: Metadatos de geonode:mmaypinodelcerro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaypinodelcerro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaypinodelcerro/datapackage.json`).
