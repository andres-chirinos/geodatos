---
type: "Dataset"
title: "Plantas de generación eléctrica Bolivia_ 2023"
description: "INFORMACIÓN GEOGRÁFICA PUNTUAL DE LA UBICACIÓN DE LAS PLANTAS GENERADORAS DEL SISTEMA INTERCONECTADO NACIONAL Y LOS SISTEMAS AISLADOS, PROYECCIÓN GEOGRAFICA, BOLIVIA. GENERACIÓN DE ENERGIA ELÉCTRICA SISTEMA INTERCONECTADO NACIONAL Y SISTEMAS AISLADOS, GEOGRÁFICA, BOLIVIA INFORMACIÓN ORIGINAL MANEJA…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/metadata.json"
    title: "Metadatos de geonode:plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de generación eléctrica Bolivia_ 2023"
    alt_label:
      - "geonode:plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04"
      - "geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17743
      sha256: "8d2eef71b77a04f83e19d8c5623dda2ba89ab8b2687e8224da557c4f8f1bc8a7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66278
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26216
      sha256: "afa495199d38037c7f01117950fd2a949a092b4979d2ae5e94ddb7648ddd5cdc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.770856, -22.726243, -57.748415, -10.536779]
---

# Plantas de generación eléctrica Bolivia_ 2023

INFORMACIÓN GEOGRÁFICA PUNTUAL DE LA UBICACIÓN DE LAS PLANTAS GENERADORAS DEL SISTEMA INTERCONECTADO NACIONAL Y LOS SISTEMAS AISLADOS, PROYECCIÓN GEOGRAFICA, BOLIVIA. GENERACIÓN DE ENERGIA ELÉCTRICA SISTEMA INTERCONECTADO NACIONAL Y SISTEMAS AISLADOS, GEOGRÁFICA, BOLIVIA INFORMACIÓN ORIGINAL MANEJADA EN BASES DE DATOS GEOGRÁFICAS DE ESRI, EN ADMINISTRADOR DE BASE DE DATOS POSTGRESQL

## Ficha técnica

- **Capa original:** `geonode:plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 113
- **Extensión WGS84:** `[-68.770856, -22.726243, -57.748415, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04`).
[^metadata]: Metadatos de geonode:plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_f4ad200b76d2958a75357ce6a7a27d04/datapackage.json`).
