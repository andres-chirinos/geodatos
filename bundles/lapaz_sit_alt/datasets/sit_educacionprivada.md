---
type: "Dataset"
title: "educacion privada"
description: "Capa vectorial sit:educacionprivada de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacionprivada"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_educacionprivada)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionprivada/metadata.json"
    title: "Metadatos de sit:educacionprivada en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionprivada/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "educacion privada"
    alt_label:
      - "sit:educacionprivada"
      - "geodatosbolivia_lapaz_sit_alt_sit_educacionprivada"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacionprivada/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13769
      sha256: "d55cfbd32c377e75b48ff41e5a87e579ccdb43706ac0cc376048553568a933bd"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacionprivada/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49693
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacionprivada/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25319
      sha256: "acbb1782110475ebe005c1549a8b712b563ee85c0cc34f244e04e5cdc8e59b96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionprivada/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionprivada/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionprivada/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153326, -16.564334, -68.045692, -16.47426]
---

# educacion privada

Capa vectorial sit:educacionprivada de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:educacionprivada`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_educacionprivada`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacionprivada)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 105
- **Extensión WGS84:** `[-68.153326, -16.564334, -68.045692, -16.47426]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionprivada/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_educacionprivada) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacionprivada`).
[^metadata]: Metadatos de sit:educacionprivada en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionprivada/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacionprivada/datapackage.json`).
