---
type: "Dataset"
title: "Avena berza"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_berza_8dd39411/metadata.json"
    title: "Metadatos de geonode:avena_berza_8dd39411 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_berza_8dd39411/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Avena berza"
    alt_label:
      - "geonode:avena_berza_8dd39411"
      - "geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 548044
      sha256: "24514360ca6361a97304d69027922fbc80a2add19b0eac9c2c119071c5a082e3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1104455
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 74533
      sha256: "37765c0f9111fc728c61b59360684892472d43d8efdd0675823dc10a43db409d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_berza_8dd39411/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_berza_8dd39411/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_berza_8dd39411/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.93173, -18.999685, -64.277697, -15.673388]
---

# Avena berza

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:avena_berza_8dd39411`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.93173, -18.999685, -64.277697, -15.673388]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_berza_8dd39411/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_avena_berza_8dd39411`).
[^metadata]: Metadatos de geonode:avena_berza_8dd39411 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_berza_8dd39411/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avena_berza_8dd39411/datapackage.json`).
