---
type: "Dataset"
title: "Rutas Pumakatari"
description: "Capa vectorial sit:rutaspumakatari de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari/metadata.json"
    title: "Metadatos de sit:rutaspumakatari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas Pumakatari"
    alt_label:
      - "sit:rutaspumakatari"
      - "geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 64322
      sha256: "951b6766ef642b12289adfac5c11e9c60c23504bd4f59f66d1ef123b33219e6f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 161554
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44061
      sha256: "1ab2f382ef0b395b8354a24113b89ae61e35346706fee74e27ca39a9ae9445bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.154395, -16.546828, -68.03666, -16.442655]
---

# Rutas Pumakatari

Capa vectorial sit:rutaspumakatari de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:rutaspumakatari`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.154395, -16.546828, -68.03666, -16.442655]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari`).
[^metadata]: Metadatos de sit:rutaspumakatari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari/datapackage.json`).
