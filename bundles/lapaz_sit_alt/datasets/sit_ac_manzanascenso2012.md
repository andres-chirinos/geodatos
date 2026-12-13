---
type: "Dataset"
title: "Manzanas Censo 2012"
description: "Capa vectorial sit:ac_manzanascenso2012 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2012/metadata.json"
    title: "Metadatos de sit:ac_manzanascenso2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manzanas Censo 2012"
    alt_label:
      - "sit:ac_manzanascenso2012"
      - "geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6041563
      sha256: "9e1443c5259154c7765fd5c4c376b06f7c9cb15a20f70597281b937396d28d6e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16594127
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1878460
      sha256: "024c7ee43c7b956356a3efef316a5a4028ff77babef1d6fc4b42cf6c3e174bf0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2012/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170959, -16.591717, -68.026638, -16.428333]
---

# Manzanas Censo 2012

Capa vectorial sit:ac_manzanascenso2012 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ac_manzanascenso2012`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 11244
- **Extensión WGS84:** `[-68.170959, -16.591717, -68.026638, -16.428333]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2012`).
[^metadata]: Metadatos de sit:ac_manzanascenso2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2012/datapackage.json`).
