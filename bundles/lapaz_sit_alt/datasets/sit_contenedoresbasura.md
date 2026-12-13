---
type: "Dataset"
title: "Contenedores de Basura"
description: "Contenedores de Basura."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_contenedoresbasura/metadata.json"
    title: "Metadatos de sit:contenedoresbasura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_contenedoresbasura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Contenedores de Basura"
    alt_label:
      - "sit:contenedoresbasura"
      - "geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 120398
      sha256: "f4ae050aab18b408b65c718a46734adb67da8b51a36ca13ba38ecd233e90b0c2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1175854
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87006
      sha256: "72fd539391f5778e69719d3a3c5fa9b72b69a741a2640089b6440cca2051de5d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_contenedoresbasura/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_contenedoresbasura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_contenedoresbasura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169516, -16.603165, -68.023386, -16.44586]
---

# Contenedores de Basura

Contenedores de Basura.

## Ficha técnica

- **Capa original:** `sit:contenedoresbasura`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3168
- **Extensión WGS84:** `[-68.169516, -16.603165, -68.023386, -16.44586]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_contenedoresbasura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_contenedoresbasura`).
[^metadata]: Metadatos de sit:contenedoresbasura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_contenedoresbasura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_contenedoresbasura/datapackage.json`).
