---
type: "Dataset"
title: "Areas de Interes arqueologico muy alta sencibilidad"
description: "Capa vectorial sit:arqueo_muyaltasensibilidad de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueo_muyaltasensibilidad/metadata.json"
    title: "Metadatos de sit:arqueo_muyaltasensibilidad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueo_muyaltasensibilidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas de Interes arqueologico muy alta sencibilidad"
    alt_label:
      - "sit:arqueo_muyaltasensibilidad"
      - "geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 78380
      sha256: "1a2c272c2ffaa0d93574787487b131da867369b7343761fe0adce8ff52dd21b5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 275459
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57088
      sha256: "b54d45dd19b4d7c586b32c48762c3713bcb1ddfeb32df665bf62fb9302c67889"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueo_muyaltasensibilidad/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueo_muyaltasensibilidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueo_muyaltasensibilidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152945, -16.569989, -68.024704, -16.450817]
---

# Areas de Interes arqueologico muy alta sencibilidad

Capa vectorial sit:arqueo_muyaltasensibilidad de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:arqueo_muyaltasensibilidad`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 101
- **Extensión WGS84:** `[-68.152945, -16.569989, -68.024704, -16.450817]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueo_muyaltasensibilidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_arqueo_muyaltasensibilidad`).
[^metadata]: Metadatos de sit:arqueo_muyaltasensibilidad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueo_muyaltasensibilidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueo_muyaltasensibilidad/datapackage.json`).
