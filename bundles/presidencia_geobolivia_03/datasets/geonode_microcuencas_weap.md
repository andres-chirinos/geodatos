---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Microcuencas WEAP"
description: "Este mapa muestra la delimitación de las microcuencas de la zona de estudio, en total 97 microcuencas delimitadas. El proceso de delimitación se realizó utilizando el modelo Sistema de Evaluación y Planificación del Agua – WEAP. La ultima edición de esta capa de microcuencas fue el 2022. Este dato…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_microcuencas_weap/metadata.json"
    title: "Metadatos de geonode:microcuencas_weap en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_microcuencas_weap/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Microcuencas WEAP"
    alt_label:
      - "geonode:microcuencas_weap"
      - "geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 70199
      sha256: "052fcb88f56e3a40c78bec59e2a50a6a6b400c82c4ce58a9bb8cb5abed2e2628"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 646530
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 74517
      sha256: "bd7998fbd1e7a7f3ad69a8fe2eb7b1545e486a85f74636d9ca5694cacdfcff9b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_microcuencas_weap/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_microcuencas_weap/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_microcuencas_weap/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.191667, -16.835, -67.6625, -16.264167]
---

# PDC Cuenca Alta del río La Paz - Microcuencas WEAP

Este mapa muestra la delimitación de las microcuencas de la zona de estudio, en total 97 microcuencas delimitadas. El proceso de delimitación se realizó utilizando el modelo Sistema de Evaluación y Planificación del Agua – WEAP. La ultima edición de esta capa de microcuencas fue el 2022. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:microcuencas_weap`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 97
- **Extensión WGS84:** `[-68.191667, -16.835, -67.6625, -16.264167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_microcuencas_weap/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_microcuencas_weap`).
[^metadata]: Metadatos de geonode:microcuencas_weap en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_microcuencas_weap/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_microcuencas_weap/datapackage.json`).
