---
type: "Dataset"
title: "Transmisión sin 20190416"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20190416_554a4c74/metadata.json"
    title: "Metadatos de geonode:transmision_sin_20190416_554a4c74 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20190416_554a4c74/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Transmisión sin 20190416"
    alt_label:
      - "geonode:transmision_sin_20190416_554a4c74"
      - "geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 326594
      sha256: "0a800ebb1f499dec72e533f856eac0aac24962d6dc193676c53e71380b9da64e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 814333
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 94601
      sha256: "62bf58c4e3f94669114591510f7a813430813c883644a64650a8b67414f56c60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20190416_554a4c74/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20190416_554a4c74/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20190416_554a4c74/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.641788, -13.74719]
---

# Transmisión sin 20190416

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:transmision_sin_20190416_554a4c74`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 256
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.641788, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20190416_554a4c74/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_transmision_sin_20190416_554a4c74`).
[^metadata]: Metadatos de geonode:transmision_sin_20190416_554a4c74 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20190416_554a4c74/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_transmision_sin_20190416_554a4c74/datapackage.json`).
