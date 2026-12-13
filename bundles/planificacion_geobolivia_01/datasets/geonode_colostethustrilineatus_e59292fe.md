---
type: "Dataset"
title: "Colostethustrilineatus"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colostethustrilineatus_e59292fe/metadata.json"
    title: "Metadatos de geonode:colostethustrilineatus_e59292fe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colostethustrilineatus_e59292fe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Colostethustrilineatus"
    alt_label:
      - "geonode:colostethustrilineatus_e59292fe"
      - "geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 619974
      sha256: "6860ce5590fe2bb85d07d7c5740874d11c0e2dbabf9078b64724444e0a606a4b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16433941
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 967134
      sha256: "85d299accccdac66524446d3f4fc699ee213a24d8d45b832d4b76d12fa017446"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colostethustrilineatus_e59292fe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colostethustrilineatus_e59292fe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colostethustrilineatus_e59292fe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.699995, -18.458331, -62.658327, -2.441664]
---

# Colostethustrilineatus

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:colostethustrilineatus_e59292fe`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22696
- **Extensión WGS84:** `[-78.699995, -18.458331, -62.658327, -2.441664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colostethustrilineatus_e59292fe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colostethustrilineatus_e59292fe`).
[^metadata]: Metadatos de geonode:colostethustrilineatus_e59292fe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colostethustrilineatus_e59292fe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colostethustrilineatus_e59292fe/datapackage.json`).
