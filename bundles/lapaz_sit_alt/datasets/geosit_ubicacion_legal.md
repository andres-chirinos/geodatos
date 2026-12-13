---
type: "Dataset"
title: "ubicacion_legal"
description: "Capa vectorial geosit:ubicacion_legal de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_ubicacion_legal/metadata.json"
    title: "Metadatos de geosit:ubicacion_legal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_ubicacion_legal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ubicacion_legal"
    alt_label:
      - "geosit:ubicacion_legal"
      - "geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 526429
      sha256: "38e266384a5de3a6399798c3b9ce1246b8edcbf845210d2a06a027ed1945b596"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4726264
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 183843
      sha256: "948968a7fa383710d0f550052ef2895c16ba53a0d099374b8c6c4f19e5894db9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_ubicacion_legal/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_ubicacion_legal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_ubicacion_legal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170848, -16.602881, -68.011534, -16.407588]
---

# ubicacion_legal

Capa vectorial geosit:ubicacion_legal de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geosit:ubicacion_legal`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10618
- **Extensión WGS84:** `[-68.170848, -16.602881, -68.011534, -16.407588]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_ubicacion_legal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_ubicacion_legal`).
[^metadata]: Metadatos de geosit:ubicacion_legal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_ubicacion_legal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_ubicacion_legal/datapackage.json`).
