---
type: "Dataset"
title: "Publicidad Urbana Corporativa"
description: "Elementos de publicidad Urbana Corporativa"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_publicidadurbana/metadata.json"
    title: "Metadatos de sit:publicidadurbana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_publicidadurbana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Publicidad Urbana Corporativa"
    alt_label:
      - "sit:publicidadurbana"
      - "geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23565
      sha256: "90b8bcadded57e6cc5384e27268b6c5f114b10aed4713e702f66d969429c1eb7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 203449
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25389
      sha256: "03e3e010a462dc1e0a3e44bb84c99934ee9ea6310b4c348af142e248b9d9d5f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_publicidadurbana/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_publicidadurbana/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_publicidadurbana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.146042, -16.547015, -68.071374, -16.474474]
---

# Publicidad Urbana Corporativa

Elementos de publicidad Urbana Corporativa

## Ficha técnica

- **Capa original:** `sit:publicidadurbana`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 305
- **Extensión WGS84:** `[-68.146042, -16.547015, -68.071374, -16.474474]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_publicidadurbana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_publicidadurbana`).
[^metadata]: Metadatos de sit:publicidadurbana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_publicidadurbana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_publicidadurbana/datapackage.json`).
