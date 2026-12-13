---
type: "Dataset"
title: "ubiprediopatrimonio"
description: "Capa vectorial ubi:ubiprediopatrimonio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopatrimonio/metadata.json"
    title: "Metadatos de ubi:ubiprediopatrimonio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopatrimonio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ubiprediopatrimonio"
    alt_label:
      - "ubi:ubiprediopatrimonio"
      - "geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 125498
      sha256: "4b9caaeaa393f5f815d81773189e6728fdf0a18b01f7b84d6e3503ec56e338a0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1166939
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52372
      sha256: "c185eb9b27eaf6117db7e538b48958e64389a8fd5b46ab46d0ba3f4a809a6434"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopatrimonio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopatrimonio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopatrimonio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16986, -16.593715, -67.668764, -15.642859]
---

# ubiprediopatrimonio

Capa vectorial ubi:ubiprediopatrimonio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:ubiprediopatrimonio`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1542
- **Extensión WGS84:** `[-68.16986, -16.593715, -67.668764, -15.642859]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopatrimonio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopatrimonio`).
[^metadata]: Metadatos de ubi:ubiprediopatrimonio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopatrimonio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopatrimonio/datapackage.json`).
