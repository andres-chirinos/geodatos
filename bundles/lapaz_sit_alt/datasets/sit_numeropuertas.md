---
type: "Dataset"
title: "Numero Puertas"
description: "Direcciones o números de puertas, obtenido a partir de registros catastrales, números de inmueble, otras fuentes."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_numeropuertas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_numeropuertas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_numeropuertas/metadata.json"
    title: "Metadatos de sit:numeropuertas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_numeropuertas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Numero Puertas"
    alt_label:
      - "sit:numeropuertas"
      - "geodatosbolivia_lapaz_sit_alt_sit_numeropuertas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_numeropuertas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4579996
      sha256: "dfa848679d4a626dca5d73ae5449d30c6098db9b3928cb4f7b54bfcf420ab691"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_numeropuertas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35033117
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_numeropuertas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1770518
      sha256: "9abebc9538026e9d39fe5846c2ef8070cdf2eef3b61e7bcab91a5e69f88ff703"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_numeropuertas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_numeropuertas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_numeropuertas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17087, -16.54059, -68.035518, -16.431594]
---

# Numero Puertas

Direcciones o números de puertas, obtenido a partir de registros catastrales, números de inmueble, otras fuentes.

## Ficha técnica

- **Capa original:** `sit:numeropuertas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_numeropuertas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_numeropuertas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.17087, -16.54059, -68.035518, -16.431594]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_numeropuertas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_numeropuertas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_numeropuertas`).
[^metadata]: Metadatos de sit:numeropuertas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_numeropuertas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_numeropuertas/datapackage.json`).
