---
type: "Dataset"
title: "Transmisión sin 20200212"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20200212_bdb54866/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20200212_bdb54866 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20200212_bdb54866/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Transmisión sin 20200212"
    alt_label:
      - "geonode:transmision_sin_20200212_bdb54866"
      - "geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 332172
      sha256: "9987b4c39a1535212caad6d1b50170a46579e5d45219ceca3ad2db0c4389db46"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 836019
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100522
      sha256: "54b8205240369e8498945f7eb01e564b00b77c197a4dd2a426669ce0cf4ceb30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20200212_bdb54866/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20200212_bdb54866/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20200212_bdb54866/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.641788, -13.74719]
---

# Transmisión sin 20200212

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20200212_bdb54866`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 260
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.641788, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20200212_bdb54866/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20200212_bdb54866`).
[^metadata]: Metadatos de geonode:transmision_sin_20200212_bdb54866 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20200212_bdb54866/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20200212_bdb54866/datapackage.json`).
