---
type: "Dataset"
title: "Subestaciones del SIN Febrero 2020"
description: "El mapa muestra las Subestaciones del Sistema Interconectado Nacional (SIN) de Bolivia para el 2 de Febrero de 2020, información obtenida del Viceministerio de Electricidad y Energías Alternativas que pertenece al Ministerio de Hidrocarburos y Energías, con datos de la gestión 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_sin_feb_2020/metadata.json"
    title: "Metadatos de geonode:subestaciones_sin_feb_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_sin_feb_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones del SIN Febrero 2020"
    alt_label:
      - "geonode:subestaciones_sin_feb_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15479
      sha256: "d6c60b8c7aac6fdd6410f428d74d594c94e8fc25a4cdb20987ee9fd19d13d346"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55766
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28003
      sha256: "13351dd8e92aa9fd792797bab601034e485008281e4abbd0265fad48de550545"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_sin_feb_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_sin_feb_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_sin_feb_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.641788, -13.747522]
---

# Subestaciones del SIN Febrero 2020

El mapa muestra  las Subestaciones del Sistema Interconectado Nacional (SIN) de Bolivia para el 2 de Febrero de 2020,  información obtenida del Viceministerio de Electricidad y Energías Alternativas que pertenece al Ministerio de Hidrocarburos y Energías, con datos de la gestión 2020.

## Ficha técnica

- **Capa original:** `geonode:subestaciones_sin_feb_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 208
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.641788, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_sin_feb_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_sin_feb_2020`).
[^metadata]: Metadatos de geonode:subestaciones_sin_feb_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_sin_feb_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_sin_feb_2020/datapackage.json`).
