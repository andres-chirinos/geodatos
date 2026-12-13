---
type: "Dataset"
title: "Producción de Papa en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 2 áreas, el área principal se ubica en el Altiplano Central y la segunda área se ubica en el Altiplano Norte…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/metadata.json"
    title: "Metadatos de geonode:papa_c4ad7a7b19f4cb085a1ce79bb275897f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Papa en el Departamento de La Paz"
    alt_label:
      - "geonode:papa_c4ad7a7b19f4cb085a1ce79bb275897f"
      - "geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1522350
      sha256: "ca1ad81f8dc139001301102990fa4f30ef05a773832866d48ad91da3fa61a00f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3643266
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 205024
      sha256: "b80f1beee97705b660eacde80751884b885e010c6bd433614fcb270a8c2a9c66"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -11.849681]
---

# Producción de Papa en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 2 áreas, el área principal se ubica en el Altiplano Central y la segunda área se ubica en el Altiplano Norte, municipios ubicados al centro y sur de la zona, aunque en menor porcentaje.

## Ficha técnica

- **Capa original:** `geonode:papa_c4ad7a7b19f4cb085a1ce79bb275897f`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 81
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f`).
[^metadata]: Metadatos de geonode:papa_c4ad7a7b19f4cb085a1ce79bb275897f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_papa_c4ad7a7b19f4cb085a1ce79bb275897f/datapackage.json`).
