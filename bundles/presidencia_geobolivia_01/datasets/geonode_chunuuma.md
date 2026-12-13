---
type: "Dataset"
title: "Área Protegida Municipal a la Reserva de Agua y Bosque Montanos - Chuñuuma - Comunidad Miraflores - GAM Coroico"
description: "Información Geográfica del Área Protegida Municipal a la Reserva de Agua y Bosque Montanos - Chuñuuma - Comunidad Miraflores - GAM Coroico creado mediante la Ley Municipal Nº 151/2021 de fecha 26 de marzo de 2021."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chunuuma"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_chunuuma)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chunuuma/metadata.json"
    title: "Metadatos de geonode:chunuuma en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chunuuma/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal a la Reserva de Agua y Bosque Montanos - Chuñuuma - Comunidad Miraflores - GAM Coroico"
    alt_label:
      - "geonode:chunuuma"
      - "geodatosbolivia_presidencia_geobolivia_geonode_chunuuma"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chunuuma/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4167
      sha256: "eb787858bd3063ada82b74811c275c8d3bbdd8835bf1bf3c639b48fb0d9475c0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chunuuma/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3227
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chunuuma/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20787
      sha256: "622fa113af27b03e9da49aae87bb8d6d261610365f43669d2ca0f0859fcabc71"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chunuuma/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chunuuma/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chunuuma/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.685376, -16.201896, -67.569867, -16.077139]
---

# Área Protegida Municipal a la Reserva de Agua y Bosque Montanos - Chuñuuma - Comunidad Miraflores - GAM Coroico

Información Geográfica del Área Protegida Municipal a la Reserva de Agua y Bosque Montanos - Chuñuuma - Comunidad Miraflores - GAM Coroico creado mediante la Ley Municipal Nº 151/2021 de fecha 26 de marzo de 2021.

## Ficha técnica

- **Capa original:** `geonode:chunuuma`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_chunuuma`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chunuuma)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.685376, -16.201896, -67.569867, -16.077139]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chunuuma/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_chunuuma) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chunuuma`).
[^metadata]: Metadatos de geonode:chunuuma en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chunuuma/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chunuuma/datapackage.json`).
