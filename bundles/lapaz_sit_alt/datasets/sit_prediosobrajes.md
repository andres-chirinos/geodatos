---
type: "Dataset"
title: "prediosobrajes"
description: "Capa vectorial sit:prediosobrajes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_prediosobrajes/metadata.json"
    title: "Metadatos de sit:prediosobrajes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_prediosobrajes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "prediosobrajes"
    alt_label:
      - "sit:prediosobrajes"
      - "geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 303126
      sha256: "3ecd16b42debe7a9ab289f5076a8192aa11cab8472dc6a1fd758d5307d17fc1a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1642502
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88877
      sha256: "d813949d249cff4869104978c1ed138a5d39aece175d458cea26e717bf78bb58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_prediosobrajes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_prediosobrajes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_prediosobrajes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.115394, -16.531018, -68.099726, -16.519101]
---

# prediosobrajes

Capa vectorial sit:prediosobrajes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:prediosobrajes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1319
- **Extensión WGS84:** `[-68.115394, -16.531018, -68.099726, -16.519101]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_prediosobrajes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_prediosobrajes`).
[^metadata]: Metadatos de sit:prediosobrajes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_prediosobrajes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_prediosobrajes/datapackage.json`).
