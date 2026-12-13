---
type: "Dataset"
title: "Mapa del Lago Titicaca, 2002"
description: "Este mapa representa al Lago Titicaca que constituye parte de la frontera entre Perú y Bolivia a una altura de 3810 metros sobre el nivel del mar, se encuentra ubicada entre las Cordilleras Andinas. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuagua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuagua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuagua/metadata.json"
    title: "Metadatos de geonode:cuagua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuagua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del Lago Titicaca, 2002"
    alt_label:
      - "geonode:cuagua"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cuagua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuagua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39599
      sha256: "098f59cdce74da96d9fe4b25cc3149d65c9b54ce5f4629fc7a4f636ccef3c820"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuagua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70928
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuagua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38545
      sha256: "b5cb692bf6a08af987dcac1ef120f8d782e53aa8e8cb4752bbb3085d9cf2de20"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuagua/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuagua/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuagua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.023028, -16.79591, -68.560869, -15.218616]
---

# Mapa del Lago Titicaca, 2002

Este mapa representa al Lago Titicaca que constituye parte de la frontera entre Perú y Bolivia a una altura de 3810 metros sobre el nivel del mar, se encuentra ubicada entre las Cordilleras Andinas. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:cuagua`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cuagua`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuagua)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-70.023028, -16.79591, -68.560869, -15.218616]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuagua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuagua) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuagua`).
[^metadata]: Metadatos de geonode:cuagua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuagua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuagua/datapackage.json`).
