---
type: "Dataset"
title: "Uso actual San Pedro"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_sanpedro_3b754ae3/metadata.json"
    title: "Metadatos de geonode:uso_actual_sanpedro_3b754ae3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_sanpedro_3b754ae3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uso actual San Pedro"
    alt_label:
      - "geonode:uso_actual_sanpedro_3b754ae3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 551020
      sha256: "ff0b666fe76521116e2a37c19038a4197072558c5be8d09bf8fe96a62f9c0115"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1801896
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 412876
      sha256: "d7b5457e6756dd09913949a094a5b30110bfd94a74e47dc08a3e7841d4785715"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_sanpedro_3b754ae3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_sanpedro_3b754ae3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_sanpedro_3b754ae3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.230275, -16.964613, -63.219496, -16.042761]
---

# Uso actual San Pedro

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:uso_actual_sanpedro_3b754ae3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.230275, -16.964613, -63.219496, -16.042761]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_sanpedro_3b754ae3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uso_actual_sanpedro_3b754ae3`).
[^metadata]: Metadatos de geonode:uso_actual_sanpedro_3b754ae3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_sanpedro_3b754ae3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_actual_sanpedro_3b754ae3/datapackage.json`).
