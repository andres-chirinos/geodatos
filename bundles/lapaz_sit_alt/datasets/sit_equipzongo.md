---
type: "Dataset"
title: "Equipamiento Zongo"
description: "Capa vectorial sit:equipZongo de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_equipzongo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_equipzongo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipzongo/metadata.json"
    title: "Metadatos de sit:equipZongo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipzongo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Equipamiento Zongo"
    alt_label:
      - "sit:equipZongo"
      - "geodatosbolivia_lapaz_sit_alt_sit_equipzongo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_equipzongo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7761
      sha256: "55b9103c93bd60ee5eddef4dfe6fdcfb8a53c591ae0d0f34b250ab4326ac903b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_equipzongo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27661
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_equipzongo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19512
      sha256: "629f1a9e414fd857d26a8d58a3aeaad21bc9a49ce5c1a8f01749af68779a3cb6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipzongo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipzongo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipzongo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.143568, -16.286421, -67.656494, -15.667501]
---

# Equipamiento Zongo

Capa vectorial sit:equipZongo de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:equipZongo`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_equipzongo`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_equipzongo)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 78
- **Extensión WGS84:** `[-68.143568, -16.286421, -67.656494, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipzongo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_equipzongo) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_equipzongo`).
[^metadata]: Metadatos de sit:equipZongo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipzongo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipzongo/datapackage.json`).
