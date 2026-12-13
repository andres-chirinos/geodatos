---
type: "Dataset"
title: "Transmisión eléctrica del SIN (05/05/2021)"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20210505_51762817/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20210505_51762817 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20210505_51762817/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Transmisión eléctrica del SIN (05/05/2021)"
    alt_label:
      - "geonode:transmision_sin_20210505_51762817"
      - "geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 348738
      sha256: "88540ea86b362b9cdc2d6dc7e40af5d4d5795d0ea02346ab47d05bc297396901"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 879012
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101075
      sha256: "ccb806b57f23559928469d32bbae17d6d6ff08fc81d40a2627f5a33c317a1b71"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20210505_51762817/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20210505_51762817/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20210505_51762817/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.518619, -13.74719]
---

# Transmisión eléctrica del SIN (05/05/2021)

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20210505_51762817`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 267
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.518619, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20210505_51762817/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20210505_51762817`).
[^metadata]: Metadatos de geonode:transmision_sin_20210505_51762817 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20210505_51762817/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20210505_51762817/datapackage.json`).
